# -*- coding: utf-8 -*-
"""
Tải song song toàn bộ dữ liệu Trước Thức Tỉnh (awake=0) & Sau Thức Tỉnh (awake=1)
cho cả 251 Thức Thần từ g37simulator.webapp.163.com:
- data/attrs_cache.json: { heroid: { "0": attr_awake0, "1": attr_awake1 } }
- data/skills_awake_cache.json: { heroid: { "0": raw_skill0, "1": raw_skill1 } }
"""

import concurrent.futures
import json
import os
import urllib.request

WEB_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(WEB_ROOT, "data")
SCRATCH_BRAIN = r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch"
UA = {"User-Agent": "Mozilla/5.0"}


def _fetch_json(url: str):
    for _ in range(2):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=8).read().decode("utf-8", "ignore")
            payload = json.loads(raw)
            data = payload.get("data")
            return data if isinstance(data, dict) else None
        except Exception:
            continue
    return None


def fetch_one_hero(hid: int):
    a0 = _fetch_json(f"https://g37simulator.webapp.163.com/get_hero_attr?heroid={hid}&awake=0&level=40&star=6")
    a1 = _fetch_json(f"https://g37simulator.webapp.163.com/get_hero_attr?heroid={hid}&awake=1&level=40&star=6")
    s0 = _fetch_json(f"https://g37simulator.webapp.163.com/get_hero_skill?heroid={hid}&awake=0&level=40&star=6")
    s1 = _fetch_json(f"https://g37simulator.webapp.163.com/get_hero_skill?heroid={hid}&awake=1&level=40&star=6")
    return str(hid), {"0": a0, "1": a1}, {"0": s0, "1": s1}


def get_all_valid_hids():
    with open(os.path.join(SCRATCH_BRAIN, "g37_heroid_list.json"), encoding="utf-8") as f:
        g37 = json.loads(f.read().strip("() ;")).get("data", {})
    with open(os.path.join(SCRATCH_BRAIN, "cbg_game_auto_config.js"), encoding="utf-8") as f:
        raw_cbg = f.read()
    cbg = json.loads(raw_cbg.split("=", 1)[1].strip().rstrip(";"))

    hids = set()
    for hid_str, info in g37.items():
        if int(info.get("rarity") or 0) < 2 or int(info.get("material_type") or 0) != 0:
            continue
        cn_name = str(info.get("name") or "").strip()
        if not cn_name or "呱" in cn_name:
            continue
        hids.add(int(hid_str))

    x_hero_ids = {str(k) for k in cbg.get("hero_info", {}).get("x_hero", {}).keys()}
    for row in cbg.get("hero_list", []):
        if row and len(row) >= 3 and str(row[0]).strip() in x_hero_ids and int(row[2] or 0) >= 2:
            hids.add(int(row[0]))
    return sorted(hids, reverse=True)


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    attrs_path = os.path.join(DATA_DIR, "attrs_cache.json")
    sk_awake_path = os.path.join(DATA_DIR, "skills_awake_cache.json")

    attrs_cache = json.load(open(attrs_path, encoding="utf-8")) if os.path.isfile(attrs_path) else {}
    sk_awake_cache = json.load(open(sk_awake_path, encoding="utf-8")) if os.path.isfile(sk_awake_path) else {}

    valid_hids = get_all_valid_hids()
    todo = [h for h in valid_hids if str(h) not in attrs_cache or str(h) not in sk_awake_cache or not attrs_cache[str(h)].get("0")]
    print(f"Total Shikigami: {len(valid_hids)} | To fetch awake=0/1 attrs & skills: {len(todo)}")

    if todo:
        with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
            for idx, (hk, a_pair, s_pair) in enumerate(pool.map(fetch_one_hero, todo), 1):
                attrs_cache[hk] = a_pair
                sk_awake_cache[hk] = s_pair
                if idx % 50 == 0 or idx == len(todo):
                    print(f"  Fetched {idx}/{len(todo)}...")

        with open(attrs_path, "w", encoding="utf-8") as f:
            json.dump(attrs_cache, f, ensure_ascii=False)
        with open(sk_awake_path, "w", encoding="utf-8") as f:
            json.dump(sk_awake_cache, f, ensure_ascii=False)

    # Summary audit
    can_awake = sum(1 for h in valid_hids if attrs_cache.get(str(h), {}).get("1"))
    no_awake = len(valid_hids) - can_awake
    adds = sorted({str((sk_awake_cache.get(str(h), {}).get("1") or {}).get("add") or "") for h in valid_hids})
    mats = sorted({
        m[0]
        for h in valid_hids
        for m in ((attrs_cache.get(str(h), {}).get("0") or {}).get("awakeitem") or [])
        if m
    })
    print(f"Done! Awakable heroes: {can_awake} | Non-awakable (SP/UR/special): {no_awake}")
    print("Unique awake 'add' strings:", adds)
    print("Unique awake material names:", mats)


if __name__ == "__main__":
    main()
