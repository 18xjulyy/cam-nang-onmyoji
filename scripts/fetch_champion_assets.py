import json
import os
import re
import urllib.request

WEB_ROOT = r"C:\Users\Admin\.gemini\antigravity\scratch\onmyoji-meta-hub"
OUT_DIR = os.path.join(WEB_ROOT, "public", "assets", "champions")
SKILL_DIR = os.path.join(OUT_DIR, "skills")
os.makedirs(SKILL_DIR, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0"}


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=6).read()


# 1. Download all official Champion & Onmyoji Skill Icons from NetEase CBG
SKILL_IDS = [1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48]
for sid in SKILL_IDS:
    fp = os.path.join(SKILL_DIR, f"{sid}.png")
    if not os.path.isfile(fp):
        data = fetch(f"https://cbg-yys.res.netease.com/game_res/hunling_pic/{sid}.png")
        with open(fp, "wb") as f:
            f.write(data)
print("Downloaded skill icons:", len(os.listdir(SKILL_DIR)))

# 2. Check CBG frontend JS or yaozhige / qiling_mark URLs for Champion avatars
cands = {
    "seimei": [
        "https://cbg-yys.res.netease.com/game_res/yaozhige/icon_zhujue01_douji_pose.png",
    ],
    "kagura": [
        "https://cbg-yys.res.netease.com/game_res/yaozhige/icon_zhujue02_douji_pose.png",
    ],
    "yorimitsu": [
        "https://cbg-yys.res.netease.com/game_res/yaozhige/icon_zhujue05_douji_pose.png",
    ],
    "fujiwara": [
        "https://cbg-yys.res.netease.com/game_res/yaozhige/icon_zhujue06_douji_pose.png",
        "https://cbg-yys.res.netease.com/game_res/yaozhige/icon_zhujue06_change_skill2.png",
        "https://cbg-yys.res.netease.com/game_res/yaozhige/icon_zhujue06_peishi_01.png",
    ],
}

# Also check CBG index page JS bundle to find the exact path template for head_skin_list / qiling_mark_list!
try:
    cbg_html = fetch("https://yys.cbg.163.com/").decode("utf-8", "ignore")
    js_urls = re.findall(r'https?://[^\s"\']+?\.js', cbg_html)
    print("CBG JS urls:", js_urls[:6])
    for ju in js_urls[:6]:
        js_txt = fetch(ju).decode("utf-8", "ignore")
        for kw in ("hunling_pic", "qiling_mark", "head_skin", "zhujue", "9011562"):
            for m in re.finditer(kw, js_txt):
                st = max(0, m.start() - 90)
                en = min(len(js_txt), m.end() + 90)
                print(f"  [{kw}] ->", js_txt[st:en])
                break
except Exception as exc:
    print("CBG JS check:", exc)

for key, urls in cands.items():
    fp = os.path.join(OUT_DIR, f"{key}.png")
    for u in urls:
        try:
            b = fetch(u)
            if len(b) > 500:
                with open(fp, "wb") as f:
                    f.write(b)
                print(f"Saved {key}.png from {u} ({len(b)} bytes)")
                break
        except Exception:
            continue
