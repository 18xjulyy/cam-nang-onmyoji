import datetime
import hashlib
import json
import mimetypes
import os
import secrets
import sys
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

WEB_ROOT = os.path.dirname(os.path.abspath(__file__))
PUBLIC_DIR = os.path.join(WEB_ROOT, "public")
DATA_DIR = os.path.join(WEB_ROOT, "data")
IMG_CACHE_DIR = os.path.join(DATA_DIR, "img_cache")
SCRIPTS_DIR = os.path.join(WEB_ROOT, "scripts")
TOOL_DIR = r"C:\Users\Admin\Desktop\Onmyoji-MuMu-Tool"

for _sub in ("shishen", "hero", "skill", "suit"):
    os.makedirs(os.path.join(IMG_CACHE_DIR, _sub), exist_ok=True)

sys.path.insert(0, SCRIPTS_DIR)
if os.path.isdir(TOOL_DIR):
    sys.path.insert(0, TOOL_DIR)

_CACHE_LOCK = threading.Lock()


def _get_builders():
    import build_dataset  # noqa: E402
    import build_i18n_database  # noqa: E402

    return build_dataset, build_i18n_database


def compute_live_clock_status():
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    now_vn = now_utc + datetime.timedelta(hours=7)
    now_est = now_utc - datetime.timedelta(hours=5)

    est_mins = now_est.hour * 60 + now_est.minute
    est_wday = now_est.weekday()  # 0=Mon .. 6=Sun

    duel_open = 7 * 60 <= est_mins <= 23 * 60 + 59
    duel_grand_open = (12 * 60 <= est_mins <= 14 * 60) or (19 * 60 <= est_mins <= 21 * 60)

    if est_wday <= 4:
        draft_open = 18 * 60 <= est_mins <= 23 * 60 + 59
    else:
        draft_open = 9 * 60 <= est_mins <= 23 * 60 + 59

    encounter_open = 17 * 60 <= est_mins or est_mins <= 2 * 60

    day_keys = ["songstress", "shinkirou", "oboroguruma", "odokuro", "namazu", "tsuchigumo", "aramitama"]
    today_boss_key = day_keys[est_wday]

    return {
        "vn_time": now_vn.strftime("%H:%M:%S"),
        "vn_date": now_vn.strftime("%d/%m/%Y"),
        "est_time": now_est.strftime("%H:%M:%S"),
        "est_weekday_idx": est_wday,
        "today_boss_key": today_boss_key,
        "duel_open": duel_open,
        "duel_grand_open": duel_grand_open,
        "draft_open": draft_open,
        "encounter_open": encounter_open,
        "demon_duel_open": True,
    }


def translate_raw_skills_on_demand(raw_skills):
    _, build_i18n_database = _get_builders()
    zh_pool = []
    for sk in raw_skills:
        for k in ("name_cn", "summary_cn", "detail_cn"):
            if sk.get(k):
                zh_pool.append(sk[k].strip())
        for u in sk.get("upgrades_cn") or []:
            zh_pool.append(u.strip())
        for ex in sk.get("extra_skills") or []:
            if ex.get("name_cn"):
                zh_pool.append(ex["name_cn"].strip())
            if ex.get("desc_cn"):
                zh_pool.append(ex["desc_cn"].strip())
    build_i18n_database.batch_translate([build_i18n_database.prep_zh_for_target(x, "vi") for x in zh_pool], "zh-CN", "vi")
    build_i18n_database.batch_translate([build_i18n_database.prep_zh_for_target(x, "en") for x in zh_pool], "zh-CN", "en")
    return [build_i18n_database.format_skill_entry_i18n(sk) for sk in raw_skills]


class HubRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        return

    def _send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _serve_file(self, full_path: str, cache_sec: int = 0):
        if not os.path.isfile(full_path):
            self.send_error(404, "File not found")
            return
        ctype, _ = mimetypes.guess_type(full_path)
        if not ctype:
            ctype = "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/javascript", "application/json"):
            ctype += "; charset=utf-8"
        with open(full_path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", f"public, max-age={cache_sec}" if cache_sec > 0 else "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        if path == "/api/hub":
            pub_db = os.path.join(PUBLIC_DIR, "data", "hub_i18n.json")
            db_path = pub_db if os.path.isfile(pub_db) else os.path.join(DATA_DIR, "hub_i18n.json")
            if not os.path.isfile(db_path):
                _, build_i18n_database = _get_builders()
                build_i18n_database.main()
                db_path = os.path.join(DATA_DIR, "hub_i18n.json")
            with open(db_path, encoding="utf-8") as f:
                db = json.load(f)
            db["live_status"] = compute_live_clock_status()
            return self._send_json(db)

        if path == "/api/clock":
            return self._send_json(compute_live_clock_status())

        if path == "/api/shards":
            shards_fp = os.path.join(DATA_DIR, "shard_listings.json")
            with _CACHE_LOCK:
                rows = []
                if os.path.isfile(shards_fp):
                    try:
                        with open(shards_fp, encoding="utf-8") as sf:
                            rows = json.load(sf)
                    except Exception:
                        rows = []
            pub_rows = [{k: v for k, v in r.items() if k != "editTokenHash"} for r in rows if isinstance(r, dict)]
            return self._send_json({"ok": True, "listings": pub_rows})

        if path.startswith("/api/hero/"):
            hid_str = path.rsplit("/", 1)[-1].strip()
            if not hid_str.isdigit():
                return self._send_json({"error": "Invalid heroid"}, status=400)
            hid = int(hid_str)
            i18n_cache_path = os.path.join(DATA_DIR, "i18n_skills_cache.json")
            raw_cache_path = os.path.join(DATA_DIR, "skills_cache.json")

            with _CACHE_LOCK:
                i18n_cache = {}
                if os.path.isfile(i18n_cache_path):
                    try:
                        with open(i18n_cache_path, encoding="utf-8") as f:
                            i18n_cache = json.load(f)
                    except Exception:
                        i18n_cache = {}
                skills_i18n = i18n_cache.get(str(hid))

            if not skills_i18n:
                build_dataset, _ = _get_builders()
                raw_skills = build_dataset.fetch_hero_skills_netease(hid)
                if raw_skills:
                    with _CACHE_LOCK:
                        raw_cache = {}
                        if os.path.isfile(raw_cache_path):
                            try:
                                with open(raw_cache_path, encoding="utf-8") as f:
                                    raw_cache = json.load(f)
                            except Exception:
                                raw_cache = {}
                        raw_cache[str(hid)] = raw_skills
                        with open(raw_cache_path, "w", encoding="utf-8") as f:
                            json.dump(raw_cache, f, ensure_ascii=False, indent=2)

                    skills_i18n = translate_raw_skills_on_demand(raw_skills)
                    with _CACHE_LOCK:
                        i18n_cache[str(hid)] = skills_i18n
                        with open(i18n_cache_path, "w", encoding="utf-8") as f:
                            json.dump(i18n_cache, f, ensure_ascii=False, indent=2)

            return self._send_json({"heroid": hid, "skills": skills_i18n or []})

        if path.startswith("/cdn-img/"):
            parts = [p for p in path.split("/") if p]
            if len(parts) == 3 and parts[1] in ("shishen", "hero", "skill", "suit"):
                kind = parts[1]
                fname = parts[2]
                item_id = fname.replace(".png", "").strip()
                if not item_id.isdigit():
                    self.send_error(400, "Invalid image id")
                    return
                pub_fp = os.path.join(PUBLIC_DIR, "cdn-img", kind, f"{item_id}.png")
                if os.path.isfile(pub_fp) and os.path.getsize(pub_fp) > 120:
                    return self._serve_file(pub_fp, cache_sec=86400)
                cached_fp = os.path.join(IMG_CACHE_DIR, kind, f"{item_id}.png")
                if os.path.isfile(cached_fp) and os.path.getsize(cached_fp) > 120:
                    return self._serve_file(cached_fp, cache_sec=86400)

                if kind == "shishen":
                    urls = [
                        f"https://yys.res.netease.com/pc/zt/20161108171335/data/shishen/{item_id}.png",
                        f"https://cbg-yys.res.netease.com/game_res/hero/{item_id}/{item_id}.png",
                    ]
                elif kind == "hero":
                    urls = [
                        f"https://cbg-yys.res.netease.com/game_res/hero/{item_id}/{item_id}.png",
                        f"https://yys.res.netease.com/pc/zt/20161108171335/data/shishen/{item_id}.png",
                    ]
                elif kind == "skill":
                    urls = [f"https://yys.res.netease.com/pc/zt/20161108171335/data/skill/{item_id}.png"]
                else:
                    urls = [f"https://cbg-yys.res.netease.com/game_res/suit/{item_id}.png"]

                ua_hdr = {"User-Agent": "Mozilla/5.0"}
                for u in urls:
                    try:
                        raw_bytes = urllib.request.urlopen(urllib.request.Request(u, headers=ua_hdr), timeout=7).read()
                        if raw_bytes and len(raw_bytes) > 120:
                            with _CACHE_LOCK:
                                with open(cached_fp, "wb") as wf:
                                    wf.write(raw_bytes)
                            return self._serve_file(cached_fp, cache_sec=86400)
                    except Exception:
                        continue

                svg = (
                    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96">'
                    '<rect width="96" height="96" rx="16" fill="#18181b" stroke="#c89d54" stroke-width="2"/>'
                    '<circle cx="48" cy="48" r="22" fill="none" stroke="#c89d54" stroke-width="1.5" stroke-dasharray="4 3"/>'
                    '<polygon points="48,30 62,48 48,66 34,48" fill="none" stroke="#e4c88c" stroke-width="1.75"/>'
                    "</svg>"
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "image/svg+xml; charset=utf-8")
                self.send_header("Content-Length", str(len(svg)))
                self.send_header("Cache-Control", "public, max-age=3600")
                self.end_headers()
                self.wfile.write(svg)
                return

        if path.startswith("/local-assets/"):
            rel = path[len("/local-assets/") :].replace("/", os.sep)
            if ".." in rel:
                self.send_error(403, "Forbidden")
                return
            cand0 = os.path.join(PUBLIC_DIR, "local-assets", rel)
            cand1 = os.path.join(TOOL_DIR, "assets", rel)
            cand2 = os.path.join(TOOL_DIR, "templates", rel)
            for cand in (cand0, cand1, cand2):
                if os.path.isfile(cand):
                    return self._serve_file(cand, cache_sec=3600)
            self.send_error(404, "Asset not found")
            return

        if path in ("/", "/index.html"):
            return self._serve_file(os.path.join(PUBLIC_DIR, "index.html"))

        rel_pub = path.lstrip("/").replace("/", os.sep)
        if ".." in rel_pub:
            self.send_error(403, "Forbidden")
            return
        target = os.path.join(PUBLIC_DIR, rel_pub)
        if os.path.isfile(target):
            return self._serve_file(target)
        return self._serve_file(os.path.join(PUBLIC_DIR, "index.html"))

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/shards":
            try:
                clen = int(self.headers.get("Content-Length", "0") or 0)
                raw_body = self.rfile.read(clen).decode("utf-8") if clen > 0 else "{}"
                body = json.loads(raw_body)
            except Exception as exc:
                return self._send_json({"ok": False, "error": str(exc)}, status=400)

            action = str(body.get("action") or "create")
            shards_fp = os.path.join(DATA_DIR, "shard_listings.json")

            def _sha(s: str) -> str:
                return hashlib.sha256(str(s or "").encode("utf-8")).hexdigest()

            def _clean_post(raw_p: dict, tok_hash: str, force_id: str = "") -> dict | None:
                want_hid = int(raw_p.get("wantHeroId") or 0)
                if want_hid <= 0:
                    return None
                max_c = min(80, max(1, int(raw_p.get("maxCount") or 50)))
                cur_c = min(max_c, max(0, int(raw_p.get("curCount") or 0)))
                bowl = bool(raw_p.get("bowlOpened"))
                offers = []
                seen = set()
                for o in raw_p.get("haveShards") or []:
                    if not isinstance(o, dict):
                        continue
                    ohid = int(o.get("heroid") or 0)
                    ocnt = min(999, max(1, int(o.get("count") or 1)))
                    if ohid > 0 and ohid not in seen and len(offers) < 24:
                        seen.add(ohid)
                        offers.append({"heroid": ohid, "count": ocnt})
                ign = str(raw_p.get("ign") or "").strip()[:60]
                if not ign:
                    return None
                srv = raw_p.get("server") if raw_p.get("server") in ("global", "asia", "cn", "jp", "twhk") else "global"
                grule = (
                    raw_p.get("guildRule")
                    if raw_p.get("guildRule") in ("can_move", "stay_here", "flexible", "friend_3")
                    else "flexible"
                )
                rat = raw_p.get("ratio") if raw_p.get("ratio") in ("1:1", "1:2", "2:1", "flex") else "1:1"
                now_ms = int(time.time() * 1000)
                pid = force_id or str(raw_p.get("id") or "").strip()[:40] or f"sh_{now_ms:x}_{secrets.token_hex(3)}"
                return {
                    "id": pid,
                    "wantHeroId": want_hid,
                    "curCount": cur_c,
                    "maxCount": max_c,
                    "bowlOpened": bowl,
                    "haveShards": offers,
                    "server": srv,
                    "guildRule": grule,
                    "ratio": rat,
                    "ign": ign,
                    "guildName": str(raw_p.get("guildName") or "").strip()[:60],
                    "contactUrl": str(raw_p.get("contactUrl") or "").strip()[:180],
                    "note": str(raw_p.get("note") or "").strip()[:180],
                    "createdAt": int(raw_p.get("createdAt") or now_ms),
                    "updatedAt": now_ms,
                    "editTokenHash": tok_hash,
                }

            acted_item = None
            with _CACHE_LOCK:
                rows = []
                if os.path.isfile(shards_fp):
                    try:
                        with open(shards_fp, encoding="utf-8") as sf:
                            rows = json.load(sf)
                    except Exception:
                        rows = []

                if action == "create":
                    tok = str(body.get("editToken") or "").strip()[:80]
                    if len(tok) < 8:
                        return self._send_json({"ok": False, "error": "Invalid token"}, status=400)
                    th = _sha(tok)
                    item = _clean_post(body.get("post") or {}, th)
                    if not item:
                        return self._send_json({"ok": False, "error": "Invalid payload"}, status=400)
                    idx = next((i for i, x in enumerate(rows) if x.get("id") == item["id"]), -1)
                    if idx >= 0:
                        if rows[idx].get("editTokenHash") == th:
                            item["createdAt"] = rows[idx].get("createdAt", item["createdAt"])
                            rows[idx] = item
                        else:
                            item["id"] = f"sh_{int(time.time()*1000):x}_{secrets.token_hex(3)}"
                            rows.insert(0, item)
                    else:
                        rows.insert(0, item)
                    acted_item = {k: v for k, v in item.items() if k != "editTokenHash"}
                elif action == "progress":
                    pid = str(body.get("id") or "").strip()
                    th = _sha(str(body.get("editToken") or "").strip())
                    idx = next((i for i, x in enumerate(rows) if x.get("id") == pid), -1)
                    if idx < 0 or rows[idx].get("editTokenHash") != th:
                        return self._send_json({"ok": False, "error": "Forbidden"}, status=403)
                    delta = int(body.get("delta") or 0)
                    rows[idx]["curCount"] = min(rows[idx]["maxCount"], max(0, int(rows[idx].get("curCount") or 0) + delta))
                    if rows[idx]["curCount"] > 0:
                        rows[idx]["bowlOpened"] = True
                    rows[idx]["updatedAt"] = int(time.time() * 1000)
                    acted_item = {k: v for k, v in rows[idx].items() if k != "editTokenHash"}
                elif action == "delete":
                    pid = str(body.get("id") or "").strip()
                    th = _sha(str(body.get("editToken") or "").strip())
                    idx = next((i for i, x in enumerate(rows) if x.get("id") == pid), -1)
                    if idx < 0 or rows[idx].get("editTokenHash") != th:
                        return self._send_json({"ok": False, "error": "Forbidden"}, status=403)
                    rows.pop(idx)
                elif action == "sync_own":
                    for raw_e in (body.get("items") or [])[:10]:
                        if not isinstance(raw_e, dict):
                            continue
                        tok = str(raw_e.get("editToken") or "").strip()
                        if len(tok) < 8:
                            continue
                        if not any(x.get("id") == raw_e.get("id") for x in rows):
                            restored = _clean_post(raw_e, _sha(tok), str(raw_e.get("id") or "").strip()[:40])
                            if restored:
                                rows.append(restored)
                else:
                    return self._send_json({"ok": False, "error": "Unknown action"}, status=400)

                rows = sorted(rows, key=lambda r: int(r.get("updatedAt") or 0), reverse=True)[:200]
                with open(shards_fp, "w", encoding="utf-8") as sf:
                    json.dump(rows, sf, ensure_ascii=False, indent=2)

            pub_rows = [{k: v for k, v in r.items() if k != "editTokenHash"} for r in rows]
            return self._send_json({"ok": True, "item": acted_item, "listings": pub_rows})

        if parsed.path == "/api/sync":
            try:
                _, build_i18n_database = _get_builders()
                build_i18n_database.main()
                db_path = os.path.join(DATA_DIR, "hub_i18n.json")
                pub_data_dir = os.path.join(PUBLIC_DIR, "data")
                os.makedirs(pub_data_dir, exist_ok=True)
                with open(db_path, encoding="utf-8") as f:
                    db = json.load(f)
                with open(os.path.join(pub_data_dir, "hub_i18n.json"), "w", encoding="utf-8") as pf:
                    json.dump(db, pf, ensure_ascii=False, indent=2)
                db["live_status"] = compute_live_clock_status()
                return self._send_json({"ok": True, "hub": db})
            except Exception as exc:
                return self._send_json({"ok": False, "error": str(exc)}, status=500)
        self.send_error(404, "Unknown endpoint")


def run_server(host="127.0.0.1", port=8765):
    srv = ThreadingHTTPServer((host, port), HubRequestHandler)
    print(f"Onmyoji Meta Hub v2 (Pure i18n) running at http://{host}:{port}", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    port_arg = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    run_server("127.0.0.1", port_arg)
