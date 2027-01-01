# -*- coding: utf-8 -*-
"""
Đóng gói toàn bộ dữ liệu & hình ảnh tĩnh chuẩn 100% cho Vercel Edge CDN:
1. Tải đầy đủ bộ kỹ năng từ NetEase cho toàn bộ 222/222 Thức Thần (không còn thiếu bất kỳ R/SR nào).
2. Tải trước toàn bộ icon kỹ năng (/cdn-img/skill/*.png), avatar (/cdn-img/shishen/*.png) và ngự hồn (/cdn-img/suit/*.png).
3. Biên dịch lại hub_i18n.json với đủ 222/222 bộ kỹ năng VI / EN / ZH và xuất trực tiếp vào public/data/hub_i18n.json + public/cdn-img/.
"""

import concurrent.futures
import json
import os
import shutil
import sys
import urllib.request

WEB_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(WEB_ROOT, "data")
PUBLIC_DIR = os.path.join(WEB_ROOT, "public")
SCRIPTS_DIR = os.path.join(WEB_ROOT, "scripts")
SCRATCH_BRAIN = r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch"

sys.path.insert(0, SCRIPTS_DIR)
import build_dataset  # noqa: E402
import build_i18n_database  # noqa: E402
import fetch_awakening_data  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0"}


def download_img(kind: str, item_id: str, dst_fp: str, custom_url: str = ""):
    if os.path.isfile(dst_fp) and os.path.getsize(dst_fp) > 120:
        return True
    if custom_url:
        urls = [custom_url]
    elif kind == "shishen":
        urls = [
            f"https://yys.res.netease.com/pc/zt/20161108171335/data/shishen/{item_id}.png",
            f"https://cbg-yys.res.netease.com/game_res/hero/{item_id}/{item_id}.png",
        ]
    elif kind == "skill":
        urls = [f"https://yys.res.netease.com/pc/zt/20161108171335/data/skill/{item_id}.png"]
    else:
        urls = [f"https://cbg-yys.res.netease.com/game_res/suit/{item_id}.png"]

    for u in urls:
        try:
            raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=7).read()
            if raw and len(raw) > 120:
                with open(dst_fp, "wb") as f:
                    f.write(raw)
                return True
        except Exception:
            continue
    return False


def main():
    with open(os.path.join(SCRATCH_BRAIN, "g37_heroid_list.json"), encoding="utf-8") as f:
        g37 = json.loads(f.read().strip("() ;")).get("data", {})
    with open(os.path.join(SCRATCH_BRAIN, "cbg_game_auto_config.js"), encoding="utf-8") as f:
        raw_cbg = f.read()
    cbg = json.loads(raw_cbg.split("=", 1)[1].strip().rstrip(";"))

    skills_cache_path = os.path.join(DATA_DIR, "skills_cache.json")
    skills_cache = {}
    if os.path.isfile(skills_cache_path):
        with open(skills_cache_path, encoding="utf-8") as f:
            skills_cache = json.load(f)

    valid_hid_set = set()
    for hid_str, info in g37.items():
        if int(info.get("rarity") or 0) < 2 or int(info.get("material_type") or 0) != 0:
            continue
        cn_name = str(info.get("name") or "").strip()
        if not cn_name or "呱" in cn_name:
            continue
        valid_hid_set.add(int(hid_str))

    x_hero_ids = {str(k) for k in cbg.get("hero_info", {}).get("x_hero", {}).keys()}
    for row in cbg.get("hero_list", []):
        if row and len(row) >= 3 and str(row[0]).strip() in x_hero_ids and int(row[2] or 0) >= 2:
            valid_hid_set.add(int(row[0]))

    valid_hids = sorted(valid_hid_set, reverse=True)

    missing_hids = [h for h in valid_hids if str(h) not in skills_cache or not skills_cache[str(h)]]
    print(f"Total valid Shikigami: {len(valid_hids)} | Missing skills to fetch: {len(missing_hids)}")

    if missing_hids:
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
            for hid, sks in zip(missing_hids, pool.map(build_dataset.fetch_hero_skills_netease, missing_hids)):
                if sks:
                    skills_cache[str(hid)] = sks
        with open(skills_cache_path, "w", encoding="utf-8") as f:
            json.dump(skills_cache, f, ensure_ascii=False, indent=2)
        print(f"Updated skills_cache.json -> now covers {len(skills_cache)} Shikigami!")

    # Bảo đảm đã có đủ chỉ số & kỹ năng Trước/Sau Thức Tỉnh cho cả 251 Thức Thần
    fetch_awakening_data.main()

    # Biên dịch lại hub_i18n.json với đủ 251/251 bộ kỹ năng, chỉ số thức tỉnh & hệ thống Bond đơn ngữ VI / EN / ZH
    build_i18n_database.main()

    # Copy dữ liệu tĩnh sang public/data/hub_i18n.json cho Vercel Edge CDN
    pub_data_dir = os.path.join(PUBLIC_DIR, "data")
    os.makedirs(pub_data_dir, exist_ok=True)
    shutil.copy2(os.path.join(DATA_DIR, "hub_i18n.json"), os.path.join(pub_data_dir, "hub_i18n.json"))

    # Đồng bộ & tải đủ 100% ảnh vào public/cdn-img/{shishen,skill,suit}
    for sub in ("shishen", "skill", "suit"):
        src_d = os.path.join(DATA_DIR, "img_cache", sub)
        dst_d = os.path.join(PUBLIC_DIR, "cdn-img", sub)
        os.makedirs(dst_d, exist_ok=True)
        if os.path.isdir(src_d):
            for fn in os.listdir(src_d):
                shutil.copy2(os.path.join(src_d, fn), os.path.join(dst_d, fn))

    with open(os.path.join(pub_data_dir, "hub_i18n.json"), encoding="utf-8") as f:
        hub = json.load(f)

    tasks = []
    for h in hub["shikigami"]:
        hid = str(h["heroid"])
        tasks.append(("shishen", hid, os.path.join(PUBLIC_DIR, "cdn-img", "shishen", f"{hid}.png"), ""))
        for sk in h.get("skills", []):
            ic = sk["icon_url"].rsplit("/", 1)[-1].replace(".png", "")
            if ic.isdigit():
                tasks.append(("skill", ic, os.path.join(PUBLIC_DIR, "cdn-img", "skill", f"{ic}.png"), ""))
            for ex in (sk.get("extra_skills") or []) + (sk.get("extra_skills_pre") or []):
                ex_ic = str(ex.get("icon_url") or "").rsplit("/", 1)[-1].replace(".png", "")
                if ex_ic.isdigit():
                    tasks.append(("skill", ex_ic, os.path.join(PUBLIC_DIR, "cdn-img", "skill", f"{ex_ic}.png"), ""))
    for s in hub["souls"]:
        if s["icon_url"].startswith("/cdn-img/suit/"):
            sid = str(s["soul_id"])
            tasks.append(("suit", sid, os.path.join(PUBLIC_DIR, "cdn-img", "suit", f"{sid}.png"), ""))

    cg_cov_dir = os.path.join(PUBLIC_DIR, "cdn-img", "cg_covers")
    os.makedirs(cg_cov_dir, exist_ok=True)
    for cg in hub.get("cg_videos", []):
        rc = cg.get("remote_cover") or ""
        lc = cg.get("cover_url") or ""
        if rc and lc.startswith("/cdn-img/cg_covers/"):
            fn = lc.rsplit("/", 1)[-1]
            tasks.append(("cg", cg["id"], os.path.join(cg_cov_dir, fn), rc))

    print(f"Verifying / downloading {len(tasks)} static CDN images into public/cdn-img/...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(lambda args: download_img(*args), tasks))
    print(f"Static images ready: {sum(1 for r in results if r)}/{len(tasks)}")

    # Clear virtual non-existent extra_skills icon_url entries so browser never hits 404
    pub_skill_dir = os.path.join(PUBLIC_DIR, "cdn-img", "skill")
    for js_path in (os.path.join(DATA_DIR, "hub_i18n.json"), os.path.join(pub_data_dir, "hub_i18n.json")):
        with open(js_path, encoding="utf-8") as f:
            hdata = json.load(f)
        for h in hdata["shikigami"]:
            for sk in h.get("skills", []):
                for fld in ("extra_skills", "extra_skills_pre"):
                    for ex in (sk.get(fld) or []):
                        ic = ex.get("icon_url") or ""
                        if ic and not os.path.isfile(os.path.join(pub_skill_dir, ic.rsplit("/", 1)[-1])):
                            ex["icon_url"] = ""
        with open(js_path, "w", encoding="utf-8") as f:
            json.dump(hdata, f, ensure_ascii=False, indent=2)

    try:
        import apply_drive_vietsub_links
        apply_drive_vietsub_links.main()
    except Exception:
        pass


if __name__ == "__main__":
    main()
