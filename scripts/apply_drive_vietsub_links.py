# -*- coding: utf-8 -*-
"""
Injects all 110 Google Drive Vietsub links (49 NetEase CGs + 61 Bilibili Guide Videos)
into all static & dynamic datasets:
- data/hub_i18n.json & public/data/hub_i18n.json (encounter_bosses, shikigami.encounter_teams, pvp_archetypes, cg_videos)
- public/data/guild_kirin_i18n.json & public/guild_kirin_data.js
- public/data/rift_bosses_i18n.json & public/rift_bosses_data.js
"""

import json
import os

WEB_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(WEB_ROOT, "data")
PUBLIC_DIR = os.path.join(WEB_ROOT, "public")
PUB_DATA_DIR = os.path.join(PUBLIC_DIR, "data")

CG_MANIFEST = os.path.join(DATA_DIR, "drive_vietsub_manifest.json")
BILI_MANIFEST = os.path.join(DATA_DIR, "drive_bilibili_vietsub_manifest.json")


def patch_team_video(team_obj: dict, bili_map: dict) -> bool:
    if not isinstance(team_obj, dict):
        return False
    bvid = team_obj.get("bvid") or team_obj.get("video_bvid") or ""
    if not bvid or bvid not in bili_map:
        return False
    info = bili_map[bvid]
    did = info["drive_id"]
    prev_url = f"https://drive.google.com/file/d/{did}/preview"
    orig_url = team_obj.get("orig_bilibili_url") or (
        team_obj.get("video_url")
        if (team_obj.get("video_url") and "bilibili.com" in team_obj["video_url"])
        else f"https://www.bilibili.com/video/{bvid}"
    )
    team_obj["orig_bilibili_url"] = orig_url
    team_obj["video_url"] = orig_url
    team_obj["drive_id"] = did
    team_obj["drive_preview_url"] = prev_url
    team_obj.pop("drive_view_url", None)
    return True


def main():
    cg_map = {}
    if os.path.isfile(CG_MANIFEST):
        cg_map = (json.load(open(CG_MANIFEST, encoding="utf-8")).get("cgs")) or {}

    bili_map = {}
    if os.path.isfile(BILI_MANIFEST):
        bili_map = (json.load(open(BILI_MANIFEST, encoding="utf-8")).get("videos")) or {}

    print(f"Loaded manifests -> CGs={len(cg_map)} | Bilibili={len(bili_map)}")

    # 1. Patch hub_i18n.json (both data/ and public/data/)
    for hub_fp in [os.path.join(DATA_DIR, "hub_i18n.json"), os.path.join(PUB_DATA_DIR, "hub_i18n.json")]:
        if not os.path.isfile(hub_fp):
            continue
        hub = json.load(open(hub_fp, encoding="utf-8"))
        dd_cnt = shiki_cnt = pvp_cnt = cg_cnt = 0

        for b in hub.get("encounter_bosses", []):
            for t in b.get("normal_teams", []):
                if patch_team_video(t, bili_map):
                    dd_cnt += 1
            for s in b.get("buff_steps", []):
                for t in s.get("teams", []):
                    if patch_team_video(t, bili_map):
                        dd_cnt += 1

        for sh in hub.get("shikigami", []):
            for t in sh.get("encounter_teams", []):
                if patch_team_video(t, bili_map):
                    shiki_cnt += 1

        for a in hub.get("pvp_archetypes", []):
            if patch_team_video(a, bili_map):
                pvp_cnt += 1

        for cg in hub.get("cg_videos", []):
            cid = cg.get("id")
            if cid in cg_map:
                did = cg_map[cid]["drive_id"]
                cg["drive_id"] = did
                cg["drive_preview_url"] = f"https://drive.google.com/file/d/{did}/preview"
                cg["drive_view_url"] = f"https://drive.google.com/file/d/{did}/view?usp=sharing"
                cg_cnt += 1

        with open(hub_fp, "w", encoding="utf-8") as f:
            json.dump(hub, f, ensure_ascii=False, indent=2)
        print(f"[OK] Patched {hub_fp}: demon_duel={dd_cnt}, shiki_teams={shiki_cnt}, pvp={pvp_cnt}, cg={cg_cnt}")

    # 2. Patch guild_kirin_i18n.json & guild_kirin_data.js
    kirin_json_fp = os.path.join(PUB_DATA_DIR, "guild_kirin_i18n.json")
    if os.path.isfile(kirin_json_fp):
        kirin = json.load(open(kirin_json_fp, encoding="utf-8"))
        k_cnt = 0
        for r in kirin.get("regions", []):
            for m in r.get("modes", []):
                for st in m.get("stages", []):
                    if patch_team_video(st.get("team"), bili_map):
                        k_cnt += 1
        with open(kirin_json_fp, "w", encoding="utf-8") as f:
            json.dump(kirin, f, ensure_ascii=False, indent=2)
        kirin_js_fp = os.path.join(PUBLIC_DIR, "guild_kirin_data.js")
        with open(kirin_js_fp, "w", encoding="utf-8") as f:
            f.write("window.ONMYOJI_GUILD_KIRIN = " + json.dumps(kirin, ensure_ascii=False) + ";\n")
        print(f"[OK] Patched Guild Kirin ({k_cnt} stages) -> JSON + JS")

    # 3. Patch rift_bosses_i18n.json & rift_bosses_data.js
    rift_json_fp = os.path.join(PUB_DATA_DIR, "rift_bosses_i18n.json")
    if os.path.isfile(rift_json_fp):
        rift = json.load(open(rift_json_fp, encoding="utf-8"))
        r_cnt = 0
        for r in rift.get("regions", []):
            for m in r.get("modes", []):
                for st in m.get("stages", []):
                    if patch_team_video(st.get("team"), bili_map):
                        r_cnt += 1
        with open(rift_json_fp, "w", encoding="utf-8") as f:
            json.dump(rift, f, ensure_ascii=False, indent=2)
        rift_js_fp = os.path.join(PUBLIC_DIR, "rift_bosses_data.js")
        with open(rift_js_fp, "w", encoding="utf-8") as f:
            f.write("window.ONMYOJI_RIFT_BOSSES = " + json.dumps(rift, ensure_ascii=False) + ";\n")
        print(f"[OK] Patched Rift Bosses ({r_cnt} stages) -> JSON + JS")

    # 4. Patch boss_defense_i18n.json & boss_defense_data.js
    def_json_fp = os.path.join(PUB_DATA_DIR, "boss_defense_i18n.json")
    if os.path.isfile(def_json_fp):
        defense = json.load(open(def_json_fp, encoding="utf-8"))
        d_cnt = 0
        for r in defense.get("regions", []):
            for m in r.get("modes", []):
                for st in m.get("stages", []):
                    if patch_team_video(st.get("team"), bili_map):
                        d_cnt += 1
        with open(def_json_fp, "w", encoding="utf-8") as f:
            json.dump(defense, f, ensure_ascii=False, indent=2)
        def_js_fp = os.path.join(PUBLIC_DIR, "boss_defense_data.js")
        with open(def_js_fp, "w", encoding="utf-8") as f:
            f.write("window.ONMYOJI_BOSS_DEFENSE = " + json.dumps(defense, ensure_ascii=False) + ";\n")
        print(f"[OK] Patched Boss Defense ({d_cnt} stages) -> JSON + JS")


if __name__ == "__main__":
    main()
