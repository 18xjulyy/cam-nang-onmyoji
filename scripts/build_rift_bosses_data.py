# -*- coding: utf-8 -*-
"""
Builds and strictly validates the Onmyoji Global Rift Boss / Rift Shadows (狭间暗域 & 极·狭间暗域)
compendium (100% Global-Server Ready, Pure 3-Language VI / EN / ZH) into:
  - public/rift_bosses_data.js        (window.ONMYOJI_RIFT_BOSSES)
  - public/data/rift_bosses_i18n.json (for MongoDB Atlas `rift_bosses` collection & REST API)
  - public/assets/icons/rift_boss_icon.png (Abyssal Purple Rift Torii icon)
"""

import json
import os
import re

import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_DIR = os.path.join(ROOT, "public")
HUB_PATH = os.path.join(PUBLIC_DIR, "data", "hub_i18n.json")

with open(HUB_PATH, encoding="utf-8") as f:
    HUB = json.load(f)

HERO_BY_CN = {h["name"]["zh"]: h for h in HUB["shikigami"]}

# Strict Global-Server Released Shikigami Allowlist for Rift Shadows
GLOBAL_RELEASED_ALLOWLIST = {
    "天照",
    "伊邪那美",
    "纺愿缘结神",
    "千姬",
    "鲸汐千姬",
    "因幡辉夜姬",
    "平将门",
    "神无月",
    "葛叶",
    "云间不见岳",
    "不见岳",
    "雪御前",
    "空相面灵气",
    "食灵",
    "帝释天",
    "心狩鬼女红叶",
    "蝎女",
    "小袖之手",
    "丑时之女",
    "清姬",
    "龙吟铃鹿御前",
    "孔雀明王",
    "须佐之男",
    "烬天玉藻前",
    "缘结神",
    "流光追月神",
    "白藏主",
    "梦山白藏主",
    "八岐大蛇",
    "神堕八岐大蛇",
    "龙珏",
    "入殓师",
    "雪童子",
}

for ck in GLOBAL_RELEASED_ALLOWLIST:
    assert ck in HERO_BY_CN, f"Missing Shikigami in hub_i18n.json: {ck}"


def ensure_rift_boss_icon():
    src_icon = os.path.join(PUBLIC_DIR, "assets", "icons", "event_icon.png")
    dst_icon = os.path.join(PUBLIC_DIR, "assets", "icons", "rift_boss_icon.png")
    if os.path.isfile(src_icon):
        im = cv2.imread(src_icon, cv2.IMREAD_UNCHANGED)
        if im is not None and im.shape[2] == 4:
            bgr = im[:, :, :3]
            alpha = im[:, :, 3:]
            hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV).astype(np.int32)
            # Shift crimson-orange Torii vortex to deep abyssal violet-indigo Rift Shadows palette
            hsv[:, :, 0] = (hsv[:, :, 0] + 128) % 180
            hsv[:, :, 1] = np.clip((hsv[:, :, 1] * 1.12), 0, 255)
            out_bgr = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
            out = np.concatenate([out_bgr, alpha], axis=2)
            cv2.imwrite(dst_icon, out)


ensure_rift_boss_icon()

S = {
    "shadow": "/local-assets/soul_icons/shadow.png",
    "odokuro": "/local-assets/soul_icons/odokuro.png",
    "azure": "/local-assets/soul_icons/azure_basan.png",
    "sea_moon": "/local-assets/soul_icons/sea_moon.png",
    "possessor": "/local-assets/soul_icons/possessor.png",
    "watcher": "/local-assets/soul_icons/watcher.png",
    "kyokotsu": "/local-assets/soul_icons/kyokotsu.png",
    "songstress": "/local-assets/soul_icons/songstress.png",
    "seductress": "/local-assets/soul_icons/seductress.png",
    "sea_sprite": "/local-assets/soul_icons/sea_sprite.png",
    "tomb_guard": "/local-assets/soul_icons/tomb_guard.png",
    "fortune_cat": "/local-assets/soul_icons/fortune_cat.png",
    "wispzoa": "/local-assets/soul_icons/wispzoa.png",
    "nuribotoke": "/local-assets/soul_icons/nuribotoke.png",
    "bell_haunt": "/local-assets/soul_icons/bell_haunt.png",
    "dangler": "/local-assets/soul_icons/dangler.png",
    "aramitama": "/local-assets/soul_icons/aramitama.png",
    "tsuchigumo": "/local-assets/soul_icons/tsuchigumo.png",
    "shinkirou": "/local-assets/soul_icons/shinkirou.png",
    "akuro": "/local-assets/soul_icons/akuro.png",
    "snow_spirit": "/cdn-img/suit/300002.png",
    "house_imp": "/cdn-img/suit/300020.png",
}

for s_key, s_url in S.items():
    disk_p = os.path.join(PUBLIC_DIR, s_url.lstrip("/").replace("/", os.sep))
    assert os.path.isfile(disk_p), f"Missing soul icon file on disk: {s_key} -> {disk_p}"

CHAMPIONS = {
    "seimei_death": {
        "key": "seimei",
        "spd": 128,
        "avatar_url": "/assets/champions/ingame_skills/O1a.jpg",
        "name": {"vi": "An Bội Tình Minh", "en": "Abe no Seimei", "zh": "安倍晴明"},
        "role_tag": {
            "vi": "Tốc 128 • Khóa Phù Chú Diệt (+30% ST Toàn Sân)",
            "en": "SPD 128 • Lock Amulet: Death (+30% AoE DMG Taken)",
            "zh": "128速 · 锁定符咒·灭（敌方全体30%易伤）",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O1skill5.png",
                "name": {"vi": "Phù Chú • Diệt", "en": "Amulet: Death", "zh": "符咒·灭"},
                "kind": {"vi": "Khóa kỹ năng • +30% ST", "en": "Lock Skill • +30% DMG", "zh": "锁定施放 · 30%易伤"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O1skill8.png",
                "name": {"vi": "Ngôn Linh • Tinh", "en": "Spell: Star", "zh": "言灵·星"},
                "kind": {"vi": "+30% ST Phe Ta", "en": "+30% Ally DMG", "zh": "友方30%增伤"},
            },
        ],
    },
    "seimei_star_bind": {
        "key": "seimei",
        "spd": 128,
        "avatar_url": "/assets/champions/ingame_skills/O1a.jpg",
        "name": {"vi": "An Bội Tình Minh", "en": "Abe no Seimei", "zh": "安倍晴明"},
        "role_tag": {
            "vi": "Tốc 128 • Tinh & Phược Dồn Sát Thương Thủ Lĩnh",
            "en": "SPD 128 • Star & Bind Single-Target Boss Focus",
            "zh": "128速 · 星与缚单体首领攻坚",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O1skill8.png",
                "name": {"vi": "Ngôn Linh • Tinh", "en": "Spell: Star", "zh": "言灵·星"},
                "kind": {"vi": "+30% ST Toàn Đội", "en": "+30% Team DMG", "zh": "全队30%增伤"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O1skill2.png",
                "name": {"vi": "Ngôn Linh • Phược", "en": "Spell: Bind", "zh": "言灵·缚"},
                "kind": {"vi": "+40% ST Mục Tiêu", "en": "+40% Target DMG", "zh": "单体40%易伤"},
            },
        ],
    },
    "yorimitsu": {
        "key": "yorimitsu",
        "spd": 142,
        "avatar_url": "/assets/champions/ingame_skills/O5a.jpg",
        "name": {"vi": "Nguyên Lại Quang", "en": "Minamoto no Yorimitsu", "zh": "源赖光"},
        "role_tag": {
            "vi": "Tốc 142 • Anh Kiệt Sốc Sát Thương & Kéo Lượt Chủ Lực",
            "en": "SPD 142 • Burst CRIT DMG & Carry Turn-Advance",
            "zh": "142速 · 爆发增伤与拉条速刷英杰",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O5skill5.png",
                "name": {"vi": "Huyết Chi Khế", "en": "Blood Pact", "zh": "血之契"},
                "kind": {"vi": "Chủ động • Tăng ST", "en": "Active • DMG Boost", "zh": "主动 · 爆发增伤"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O5skill4.png",
                "name": {"vi": "Quỷ Thần Chi Sách", "en": "Weaponized Demon", "zh": "鬼神之策"},
                "kind": {"vi": "Chủ động • Hiệp chiến", "en": "Active • Assist", "zh": "主动 · 鬼兵协同"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O5skill8.png",
                "name": {"vi": "Vô Úy", "en": "Fearless", "zh": "无畏"},
                "kind": {"vi": "Nội tại • +ST Chí Mạng", "en": "Passive • +CRIT DMG", "zh": "被动 · 暴伤强化"},
            },
        ],
    },
}

BONDLINGS = {
    "tomb_guard_death": {
        "icon_url": "/local-assets/bondling_icons/tomb_guard.png",
        "name": {
            "vi": "Khế Linh Trấn Mộ Thú (3 Diệt / 3 Tinh)",
            "en": "Tomb Guard Bondling (3x Death / 3x Star)",
            "zh": "镇墓兽契灵（三灭 / 三星）",
        },
        "imprint_note": {
            "vi": "Ưu tiên Ấn 3 Diệt khi Tình Minh khóa Diệt (tăng thêm sát thương lên mục tiêu dính Diệt), tối ưu trần sát thương Thủ Lĩnh & Phó Tướng",
            "en": "Prioritize 3x Amulet: Death imprints when Seimei locks Death to maximize Chief & Deputy boss damage ceiling",
            "zh": "晴明锁灭时优先携带三灭词缀，最大化首领与副将易伤乘区上限",
        },
    },
    "ibaraki_ball": {
        "icon_url": "/local-assets/bondling_icons/ibaraki_ball.png",
        "name": {
            "vi": "Khế Linh Tư Cầu (3 Diệt / 3 Huyết Chi Khế)",
            "en": "Ibaraki Ball Bondling (3x Death / 3x Blood Pact)",
            "zh": "茨球契灵（三灭 / 三血之契）",
        },
        "imprint_note": {
            "vi": "Khuếch đại sát thương bùng nổ diện rộng trong 13–18 giây đầu, cực mạnh khi cướp sát thương Tinh Anh trong Hội đông người",
            "en": "Amplifies front-loaded AoE burst during the first 13–18 seconds for competitive Guild Elite hit-and-run clears",
            "zh": "强化开局前18秒群体爆发斩杀线，顺位大寮抢精英与蛇魔伤害首选",
        },
    },
    "azure_basan": {
        "icon_url": "/local-assets/bondling_icons/azure_basan.png",
        "name": {
            "vi": "Khế Linh Hỏa Linh (3 Diệt / 3 Tinh)",
            "en": "Azure Basan Bondling (3x Death / 3x Star)",
            "zh": "火灵契灵（三灭 / 三星）",
        },
        "imprint_note": {
            "vi": "Bổ sung Quỷ Hỏa đầu trận giúp chủ lực và hỗ trợ rảnh tay mang Di Niệm Hỏa / Đồ Phật mà không sợ thiếu lửa ở Vùng Thần Long",
            "en": "Supplies starting Orbs so supports can freely equip Wispzoa / Nuribotoke without running dry in the Dark Dragon realm",
            "zh": "开局补足鬼火，解放辅助位携带遗念火与涂佛，稳定应对神龙区域减火上限机制",
        },
    },
    "seductress": {
        "icon_url": "/local-assets/bondling_icons/seductress.png",
        "name": {
            "vi": "Khế Linh Châm Nữ (3 Tinh / 3 Diệt)",
            "en": "Seductress Bondling (3x Star / 3x Death)",
            "zh": "针女契灵（三星 / 三灭）",
        },
        "imprint_note": {
            "vi": "Tối ưu cho các đội đa đoạn đánh Bạch Hồ và Khổng Tước (Thiên Chiếu, Long Ngâm Linh Lộc, Khổng Tước Minh Vương)",
            "en": "Ideal for multi-hit carries in the Dark Fox and Dark Peacock realms (Amaterasu, Dragonchant Suzuka, Kujaku-Myoo)",
            "zh": "契合多段输出在白藏主与孔雀区域的持续破盾与追加伤害",
        },
    },
}


def member(slot_num, cn_key, four_icons, two_icons, souls, stats, skill_lock, note, is_green_mark=False):
    assert cn_key in GLOBAL_RELEASED_ALLOWLIST, f"Shikigami not in Global allowlist: {cn_key}"
    h = HERO_BY_CN[cn_key]
    return {
        "slot_num": slot_num,
        "is_green_mark": is_green_mark,
        "cn_key": cn_key,
        "name": h["name"],
        "four_icons": four_icons,
        "two_icons": two_icons,
        "souls": souls,
        "stats": stats,
        "skill_lock": skill_lock,
        "note": note,
    }


# ==============================================================================
# Reusable Verified Global Team Builders (0 Duplicate Boilerplate, Exact Stats)
# ==============================================================================

def team_masakado_kannazuki_universal(bvid="BV1ibFMzvEYN", author="鼠鼠要薯了", code="|TA|10a27133ef4178ffbdeab7a3bf572507"):
    return {
        "score_badge": {
            "vi": "Tự Động 100% • 80M–140M+",
            "en": "100% Full Auto • 80M–140M+",
            "zh": "全自动挂机 · 8000万～1.4亿+",
        },
        "title": {
            "vi": "Bình Tướng Môn + Thần Vô Nguyệt + Y Tà Na Mỹ + Phường Nguyện Duyên + Vân Gian Bất Kiến Nhạc",
            "en": "Taira no Masakado + Kannazuki + Izanami + Bondweaver Enmusubi + Cloudpeak Fukengaku",
            "zh": "平将门 + 神无月 + 伊邪那美 + 纺愿缘结神 + 云间不见岳",
        },
        "lineup_code": code,
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Y Tà Na Mỹ (>200) > Thần Vô Nguyệt (~195) > Phường Nguyện Duyên Kết Thần (>168) > Vân Gian Bất Kiến Nhạc (>145) > Tình Minh (128) > Bình Tướng Môn (>120, Công cao nhất)",
            "en": "Izanami (>200) > Kannazuki (~195) > Bondweaver Enmusubi (>168) > Cloudpeak Fukengaku (>145) > Seimei (128) > Taira no Masakado (>120, Highest ATK)",
            "zh": "伊邪那美 (>200速) > 神无月 (~195速) > 纺愿缘结神 (>168速) > 云间不见岳 (>145速) > 晴明 (128) > 平将门 (>120速，全队最高攻)",
        },
        "champion_setup": CHAMPIONS["seimei_death"],
        "bondling_setup": BONDLINGS["tomb_guard_death"],
        "battle_steps": {
            "vi": [
                "Tự động hoàn toàn (không cần bấm dấu xanh/đỏ): Tình Minh khóa Phù Chú • Diệt, toàn bộ 5 thức thần để Tự Động Yêu Thuật.",
                "Y Tà Na Mỹ đi đầu giảm sạch Phòng Thủ và khóa cứng quái phụ bằng Nguyên Hưng Tự; Thần Vô Nguyệt kích Điếu Bình Hỏa duy trì mạch Quỷ Hỏa ổn định kể cả ở Vùng Thần Long.",
                "Phường Nguyện Duyên Kết Thần tự động kết duyên kéo lượt cho Bình Tướng Môn (Tấn Công cao nhất đội) xả kiếm khí diện rộng lẫn đơn thể cực nhanh trong 30–60 giây đầu.",
            ],
            "en": [
                "100% Full Auto (no manual green/red targeting required): Lock Seimei on Amulet: Death and leave all 5 Shikigami on Auto Skill.",
                "Izanami opens with AoE DEF shred and Bell-Haunt crowd control on minions, while Kannazuki triggers Dangler for an unbreakable low-Orb cycle even in Dark Dragon.",
                "Bondweaver Enmusubi automatically links onto Taira no Masakado (highest team ATK) for rapid AoE + splash nuking within the first 30–60 seconds.",
            ],
            "zh": [
                "全程全自动无需红绿标：晴明锁定符咒·灭，五名式神全部开启妖术自动。",
                "伊邪那美先手群体破防并触发元兴寺控场增伤，神无月配合钓瓶火提供稳定回火与减耗循环，无惧神龙区域扣火上限。",
                "纺愿缘结神自动绑定全队最高攻的平将门拉条增伤，出伤极快，非常适合30人活跃寮与极·狭间暗域抢高档位奖励。",
            ],
        },
        "members": [
            member(
                1,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["aramitama"]],
                {"vi": "Nguyên Hưng Tự + Dạ Hoang Hồn", "en": "Bell-Haunt + Nightly Aramitama", "zh": "元兴寺 + 夜荒魂"},
                {"vi": "Tốc / Chính Xác / Công%", "en": "SPD / Effect HIT / ATK%", "zh": "速 / 命 / 攻"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 200, ưu tiên Chính Xác cao để khóa quái phụ + kích +ST Nguyên Hưng Tự, Máu > 15.000",
                    "en": "SPD > 200, stack Effect HIT to control minions & trigger Bell-Haunt DMG bonus, HP > 15,000",
                    "zh": "速度 > 200，高命中稳定控小怪并触发元兴寺增伤，生命 > 15000",
                },
            ),
            member(
                2,
                "神无月",
                [S["dangler"]],
                [S["shinkirou"]],
                {"vi": "Điếu Bình Hỏa + Thận Khí Lâu", "en": "Dangler + Shinkirou", "zh": "钓瓶火 + 蜃气楼"},
                {"vi": "Tốc / Máu% / Máu%", "en": "SPD / HP% / HP%", "zh": "速 / 生 / 生"},
                {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
                {
                    "vi": "Tốc ~195 đi ngay sau Y Tà Na Mỹ, cấp lửa & hồi phục ổn định xuyên cơ chế khóa trần lửa",
                    "en": "SPD ~195 right after Izanami, sustains Orb economy & healing under max-Orb penalties",
                    "zh": "速度约 195 紧跟那美，配合钓瓶火稳定供火续航",
                },
            ),
            member(
                3,
                "纺愿缘结神",
                [S["wispzoa"]],
                [],
                {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"},
                {"vi": "Tốc / Máu% / ST Chí Mạng", "en": "SPD / HP% / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                {"vi": "Tự động kết duyên chủ lực", "en": "Auto Bond Carry", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 168, 100% Chí Mạng, hướng tới 275% ST Chí Mạng để đạt trần khuếch đại sát thương",
                    "en": "SPD > 168, 100% CRIT, target ~275% CRIT DMG to cap her CRIT DMG buff multiplier",
                    "zh": "速度 > 168，满暴堆至 275% 暴伤吃满增伤上限",
                },
            ),
            member(
                4,
                "云间不见岳",
                [S["wispzoa"]],
                [],
                {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"},
                {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 145, dồn tối đa Phòng Thủ để chuyển hóa thành Tấn Công & giảm tiêu hao lửa cho toàn đội",
                    "en": "SPD > 145, maximize total DEF to convert into team ATK & smooth Orb consumption",
                    "zh": "速度 > 145，极限堆防御面板提供全队攻击与减耗增益",
                },
            ),
            member(
                5,
                "平将门",
                [S["possessor"]],
                [S["tsuchigumo"]],
                {"vi": "Ẩn Niệm + Thổ Tri Thù", "en": "Possessor + Tsuchigumo", "zh": "隐念 + 土蜘蛛"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 120, 100% Chí Mạng, Tấn Công CAO NHẤT ĐỘI (có thể thay bằng Cuồng Cốt + Thổ Tri Thù)",
                    "en": "SPD > 120, 100% CRIT, HIGHEST TEAM ATK (Kyokotsu + Tsuchigumo is equally strong)",
                    "zh": "速度 > 120，满暴且全队攻击最高（亦可换狂骨+土蜘蛛）",
                },
                is_green_mark=True,
            ),
        ],
    }


def team_kuzunoha_solo_carry(bvid="BV1uRAgzTEdo", author="流沙河底", code="|TA|3592ccd9177717ddaf2e1f0cfc025858"):
    return {
        "score_badge": {
            "vi": "Đơn Ăn 110M–170M • Tự Động",
            "en": "110M–170M Solo Carry • Auto",
            "zh": "副将1.7亿 / 首领1.1亿 · 全自动",
        },
        "title": {
            "vi": "Cát Diệp + Thần Vô Nguyệt + Y Tà Na Mỹ + Phường Nguyện Duyên + Vân Gian Bất Kiến Nhạc",
            "en": "Kuzunoha + Kannazuki + Izanami + Bondweaver Enmusubi + Cloudpeak Fukengaku",
            "zh": "葛叶 + 神无月 + 伊邪那美 + 纺愿缘结神 + 云间不见岳",
        },
        "lineup_code": code,
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Y Tà Na Mỹ (>200) > Thần Vô Nguyệt (~192) > Phường Nguyện Duyên Kết Thần (>168) > Vân Gian Bất Kiến Nhạc (>142) > Tình Minh (128) > Cát Diệp (>122, Công cao nhất)",
            "en": "Izanami (>200) > Kannazuki (~192) > Bondweaver Enmusubi (>168) > Cloudpeak Fukengaku (>142) > Seimei (128) > Kuzunoha (>122, Highest ATK)",
            "zh": "伊邪那美 (>200速) > 神无月 (~192速) > 纺愿缘结神 (>168速) > 云间不见岳 (>142速) > 晴明 (128) > 葛叶 (>122速，全队最高攻)",
        },
        "champion_setup": CHAMPIONS["seimei_death"],
        "bondling_setup": BONDLINGS["tomb_guard_death"],
        "battle_steps": {
            "vi": [
                "Tự động 100% không cần gắn tiêu điểm xanh/đỏ: cực mạnh cho Hội ít người hoặc đánh Ám Vực • Cực máu nhân đôi cần tự mình gánh trọn 100M–170M sát thương.",
                "Bộ ngự Hải Nguyệt Hỏa Ngọc + Thổ Tri Thù trên Cát Diệp cho tổng sát thương ngang ngửa Ẩn Niệm + Thổ Tri Thù nhờ lượng ST Chí Mạng cộng thẳng vào độc nổ Thổ Tri Thù.",
                "Lưu ý cho Hội có quy định trần sát thương (hạn thương): đội hình này rút máu Phó Tướng/Thủ Lĩnh cực sâu, nên chủ động thoát trận khi đã đạt mốc điểm quy định của Hội.",
            ],
            "en": [
                "100% hands-free Full Auto: highest total damage ceiling (110M Chief / 170M Deputy) for small Guilds or 2x-HP Ultra Rift Shadows.",
                "Sea Moon Fire Jade + Tsuchigumo on Kuzunoha matches Possessor + Tsuchigumo because Sea Moon's bonus multiplier directly amplifies Tsuchigumo poison ticks.",
                "Damage-cap Guild note: this team melts Deputies & Chiefs rapidly—exit manually once you hit your Guild's personal score bracket.",
            ],
            "zh": [
                "全程全自动无需红绿标：适合休闲寮单吃或极·狭间暗域翻倍血量攻坚，实测副将可达1.7亿、首领1.1亿以上。",
                "葛叶携带海月火玉+土蜘蛛实战总伤与隐念+土蜘蛛几乎持平（海月增伤可同步放大土蜘蛛毒伤，面板更容易成型）。",
                "限伤顺位寮提醒：该阵容打满伤害极高，达到寮内规定伤害档位后请及时退出让伤害。",
            ],
        },
        "members": [
            member(
                1,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["aramitama"]],
                {"vi": "Nguyên Hưng Tự + Dạ Hoang Hồn", "en": "Bell-Haunt + Nightly Aramitama", "zh": "元兴寺 + 夜荒魂"},
                {"vi": "Tốc / Chính Xác / Công%", "en": "SPD / Effect HIT / ATK%", "zh": "速 / 命 / 攻"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 200, Chính Xác cao gom khống chế quái nhỏ và bào mòn Phòng Thủ mục tiêu chính",
                    "en": "SPD > 200, high Effect HIT to lock down adds and shred boss DEF",
                    "zh": "速度 > 200，高命中控场减防并稳定触发元兴寺",
                },
            ),
            member(
                2,
                "神无月",
                [S["dangler"]],
                [S["shinkirou"]],
                {"vi": "Điếu Bình Hỏa + Thận Khí Lâu", "en": "Dangler + Shinkirou", "zh": "钓瓶火 + 蜃气楼"},
                {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"},
                {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
                {
                    "vi": "Tốc ~192, duy trì nguồn lửa & hồi máu Điếu Bình Hỏa xuyên suốt 3 phút giao tranh",
                    "en": "SPD ~192, maintains Dangler Orb flow & sustain across full 3-minute fights",
                    "zh": "速度约 192，全程维持钓瓶火供火与治疗循环",
                },
            ),
            member(
                3,
                "纺愿缘结神",
                [S["wispzoa"]],
                [],
                {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"},
                {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                {"vi": "Tự động kết duyên", "en": "Auto Bond", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 168, 100% Chí Mạng, ST Chí Mạng ~275%, Máu > 15.000 để an toàn trước phản đòn",
                    "en": "SPD > 168, 100% CRIT, ~275% CRIT DMG, HP > 15,000 for counter survivability",
                    "zh": "速度 > 168，满暴 275% 暴伤，生命 > 15000 防反击暴毙",
                },
            ),
            member(
                4,
                "云间不见岳",
                [S["wispzoa"]],
                [],
                {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"},
                {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 142, tối đa chỉ số Phòng Thủ tăng trần Tấn Công và bảo hộ toàn đội",
                    "en": "SPD > 142, max DEF build to boost team ATK ceiling and mitigation",
                    "zh": "速度 > 142，极限防御面板拉满全队增伤与减伤",
                },
            ),
            member(
                5,
                "葛叶",
                [S["sea_moon"]],
                [S["tsuchigumo"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Thổ Tri Thù", "en": "Sea Moon Fire Jade + Tsuchigumo", "zh": "海月火玉 + 土蜘蛛"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 122, 100% Chí Mạng, Tấn Công CAO NHẤT ĐỘI (hoặc dùng Ẩn Niệm + Thổ Tri Thù)",
                    "en": "SPD > 122, 100% CRIT, HIGHEST TEAM ATK (Possessor + Tsuchigumo also top-tier)",
                    "zh": "速度 > 122，满暴且全队攻击最高（隐念+土蜘蛛同级最优）",
                },
                is_green_mark=True,
            ),
        ],
    }


def team_amaterasu_4realm_classic(bvid="BV1rDn86GEC1", author="快乐陈小包"):
    return {
        "score_badge": {
            "vi": "Quốc Dân 4 Vùng • 1 Đội Duy Nhất",
            "en": "All-4-Realms Staple • 1 Team Only",
            "zh": "四区域一套通吃 · 经典稳定",
        },
        "title": {
            "vi": "Thiên Chiếu + Y Tà Na Mỹ + Phường Nguyện Duyên + Thiên Cơ + Nhân Phiên Huy Dạ Cơ",
            "en": "Amaterasu + Izanami + Bondweaver Enmusubi + Senhime + Inaba Kaguya",
            "zh": "天照 + 伊邪那美 + 纺愿缘结神 + 千姬 + 因幡辉夜姬",
        },
        "lineup_code": "",
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Thiên Cơ (205~210) > Phường Nguyện Duyên Kết Thần (201~205) > Y Tà Na Mỹ (192~200) > Tình Minh (128, Khóa Diệt) > Thiên Chiếu (>127, Công cao nhất) > Nhân Phiên Huy Dạ Cơ (<126)",
            "en": "Senhime (205~210) > Bondweaver Enmusubi (201~205) > Izanami (192~200) > Seimei (128, Lock Death) > Amaterasu (>127, Highest ATK) > Inaba Kaguya (<126)",
            "zh": "千姬 (205~210速) > 纺愿缘结神 (201~205速) > 伊邪那美 (192~200速) > 晴明 (128，锁灭) > 天照 (>127速，全队最高攻) > 因幡辉夜姬 (<126速)",
        },
        "champion_setup": CHAMPIONS["seimei_death"],
        "bondling_setup": BONDLINGS["tomb_guard_death"],
        "battle_steps": {
            "vi": [
                "Giáo án quốc dân phổ biến nhất trên máy chủ Global: KHÔNG cần bất kỳ tướng cuối 2025/2026 nào vẫn đánh thông cả 4 vùng Thần Long, Bạch Hồ, Hắc Báo, Khổng Tước mà không phải đổi đội hình.",
                "Thiên Cơ đi đầu cắm Chùy triều dâng rồi có thể chuyển Đánh thường kích Đồ Phật (+15% sát thương) hoặc để Tự Động; Nhân Phiên Huy Dạ Cơ khóa Kỹ năng 2 cấp Nguyện Lực & ST Chí Mạng.",
                "Thiên Chiếu giữ Tốc > 127 và Tấn Công cao nhất đội để được Phường Nguyện Duyên Kết Thần kéo lượt liên hoàn, vừa quét sạch quái nhỏ vừa dồn Thần Quang vào Boss chính.",
            ],
            "en": [
                "The #1 universal Global-server staple: requires ZERO late-2025/2026 releases and clears Dragon, Fox, Leopard, and Peacock realms with a single unchanged preset.",
                "Senhime plants her Conch Halberd first to solve Orb & DMG scaling (can switch to Basic Attack for Nuribotoke +15% DMG or stay Auto); lock Inaba Kaguya on Skill 2.",
                "Keep Amaterasu > 127 SPD with the highest ATK on the team so Bondweaver Enmusubi chains turns onto her, sweeping minions while funneling copied burst into the Boss.",
            ],
            "zh": [
                "国际服保有量最高的一套通吃方案：无需平将门/神无月/葛叶，一套阵容直接通刷神龙、白藏主、黑豹、孔雀四大区域所有精英、副将与首领。",
                "千姬开局插锤稳住鬼火循环（后续可切普攻常驻涂佛增伤或全程自动），因幡辉夜姬锁定二技能提供高额爆伤加成。",
                "天照保持速度 > 127 且全队攻击最高，稳定吃满纺愿缘结神结缘拉条，清杂与单体压血一气呵成。",
            ],
        },
        "members": [
            member(
                1,
                "千姬",
                [S["nuribotoke"]],
                [S["odokuro"]],
                {"vi": "Đồ Phật + Hoang Khô Lâu", "en": "Nuribotoke + Odokuro", "zh": "涂佛 + 荒骷髅"},
                {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"},
                {"vi": "Cắm Chùy rồi Đánh thường / Tự động", "en": "Plant Conch then Basic / Auto", "zh": "插锤后普攻或自动"},
                {
                    "vi": "Tốc 205~210 (nhanh hơn Duyên SP 1–3 tốc), cấp lửa bền bỉ vượt ải Thần Long",
                    "en": "SPD 205~210 (1–3 SPD faster than SP Enmusubi), guarantees Orb sustain in Dragon realm",
                    "zh": "速度 205~210（略快于SP缘1～3点），插锤供火增伤",
                },
            ),
            member(
                2,
                "纺愿缘结神",
                [S["azure"]],
                [],
                {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                {"vi": "Tốc / Máu% / ST Chí Mạng", "en": "SPD / HP% / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc 201~205 bám sát Thiên Cơ, 100% Chí Mạng, ST Chí Mạng ~275%",
                    "en": "SPD 201~205 right behind Senhime, 100% CRIT, ~275% CRIT DMG",
                    "zh": "速度 201~205 紧贴千姬，满暴堆 275% 暴伤",
                },
            ),
            member(
                3,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["aramitama"]],
                {"vi": "Nguyên Hưng Tự + Dạ Hoang Hồn", "en": "Bell-Haunt + Nightly Aramitama", "zh": "元兴寺 + 夜荒魂"},
                {"vi": "Tốc / Chính Xác / Chí Mạng", "en": "SPD / Effect HIT / CRIT", "zh": "速 / 命 / 暴"},
                {"vi": "Khóa Kỹ năng 2 hoặc Tự động", "en": "Lock Skill 2 or Auto", "zh": "锁二技能或自动"},
                {
                    "vi": "Tốc 192~200 đi trước quái nhỏ, phá Giáp + khống chế quái Hắc Báo phản kích",
                    "en": "SPD 192~200 to outspeed minions, apply DEF shred & stop Leopard counter mobs",
                    "zh": "速度 192~200 快过小怪，群体降防控场防黑豹反击",
                },
            ),
            member(
                4,
                "天照",
                [S["sea_moon"]],
                [S["tsuchigumo"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Thổ Tri Thù", "en": "Sea Moon Fire Jade + Tsuchigumo", "zh": "海月火玉 + 土蜘蛛"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 127, 100% Chí Mạng, Tấn Công CAO NHẤT ĐỘI để nhận kéo lượt & nhại sát thương",
                    "en": "SPD > 127, 100% CRIT, HIGHEST TEAM ATK to receive Enmusubi pulls & Divine Light",
                    "zh": "速度 > 127，满暴且全队攻击最高，核心清场与单体输出",
                },
                is_green_mark=True,
            ),
            member(
                5,
                "因幡辉夜姬",
                ["BROKEN"],
                [],
                {"vi": "Tán Kiện (Lẻ Full Bạo Thương)", "en": "Broken Set (Max CRIT DMG)", "zh": "散件极限爆伤"},
                {"vi": "Công% / Máu% / ST Chí Mạng", "en": "ATK% / HP% / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                {
                    "vi": "Tốc cuối < 126, không cần Chí Mạng, dồn tối đa ST Chí Mạng (>350%) truyền cho chủ lực",
                    "en": "Base SPD < 126, 0% CRIT needed, stack maximum raw CRIT DMG (>350%) for the team",
                    "zh": "尾速 < 126，无需暴击，极限堆高爆伤面板",
                },
            ),
        ],
    }


def team_suzuka_amaterasu_elite_13s(bvid="BV1Kx4y1J7vB", author="惰落珈百璃", code="|TA|b6fb31111a6a8ad7f566a0e5337048dc"):
    return {
        "score_badge": {
            "vi": "13s–18s • 5M–12M Tinh Anh",
            "en": "13s–18s • 5M–12M Elite Burst",
            "zh": "13～18秒 · 500万～1200万抢精英",
        },
        "title": {
            "vi": "Long Ngâm Linh Lộc Ngự Tiền + Thiên Chiếu + Y Tà Na Mỹ + Nhân Phiên + Bất Kiến Nhạc",
            "en": "Dragonchant Suzuka Gozen + Amaterasu + Izanami + Inaba Kaguya + Fukengaku",
            "zh": "龙吟铃鹿御前 + 天照 + 伊邪那美 + 因幡辉夜姬 + 不见岳",
        },
        "lineup_code": code,
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Y Tà Na Mỹ (>135) > Tình Minh (128, Khóa Diệt) > Long Ngâm Linh Lộc Ngự Tiền (>123) > Thiên Chiếu (>120, Công cao nhất) > Nhân Phiên Huy Dạ Cơ (<120) > Bất Kiến Nhạc (<120)",
            "en": "Izanami (>135) > Seimei (128, Lock Death) > Dragonchant Suzuka Gozen (>123) > Amaterasu (>120, Highest ATK) > Inaba Kaguya (<120) > Fukengaku (<120)",
            "zh": "伊邪那美 (>135速) > 晴明 (128，锁灭) > 龙吟铃鹿御前 (>123速) > 天照 (>120速，全队最高攻) > 因幡辉夜姬 (<120) > 不见岳 (<120)",
        },
        "champion_setup": CHAMPIONS["seimei_death"],
        "bondling_setup": BONDLINGS["ibaraki_ball"],
        "battle_steps": {
            "vi": [
                "Chuyên dụng cướp sát thương Tinh Anh & Xà Ma trong các Âm Dương Liêu Top đông người (Tinh Anh bốc hơi chỉ trong 13–20 giây).",
                "Căn chỉnh Tấn Công: Thiên Chiếu cao nhất đội > Tấn Công của Long Ngâm Linh Lộc > 92.6% Tấn Công của Thiên Chiếu để Thiên Chiếu nhại trọn sát thương đa đoạn của Linh Lộc SP!",
                "Nhân Phiên Huy Dạ Cơ và Bất Kiến Nhạc đứng cuối trục tốc (không cần ra chiêu), tiết kiệm tuyệt đối thời gian hoạt ảnh.",
            ],
            "en": [
                "Built specifically for fast Top-Guild Elite & Serpent blitzes where targets melt within 13–20 seconds.",
                "ATK tuning rule: Keep Amaterasu at #1 highest ATK, and Dragonchant Suzuka's ATK between 92.6% and 99.9% of Amaterasu's ATK for maximum Divine Light replication!",
                "Inaba Kaguya and Fukengaku sit below 120 SPD as passive stat pedestals that never waste turn animations.",
            ],
            "zh": [
                "专为顺位大寮抢精英与蛇魔伤害设计：13～18秒全自动打出500万～1200万高额爆发。",
                "攻击面板细节：天照攻击全队第一 > 龙吟铃鹿攻击 > 天照攻击×0.926，确保天照完美复制SP铃鹿多段群伤并追击收割。",
                "火灵因幡与散件不见岳沉底尾速不出手，省去一切多余回合动画。",
            ],
        },
        "members": [
            member(
                1,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["odokuro"]],
                {"vi": "Nguyên Hưng Tự + Hoang Khô Lâu", "en": "Bell-Haunt + Odokuro", "zh": "元兴寺 + 荒骷髅"},
                {"vi": "Công% / Chính Xác / Chí Mạng", "en": "ATK% / Effect HIT / CRIT", "zh": "攻 / 命 / 暴"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 135 đi đầu trận, ~65% Chính Xác là đủ khống chế quái Tinh Anh & giảm Phòng Thủ",
                    "en": "SPD > 135 opening turn, ~65% Effect HIT suffices to control Elite adds & shred DEF",
                    "zh": "速度 > 135 先手破防控怪，约 60%~70% 命中即可",
                },
            ),
            member(
                2,
                "龙吟铃鹿御前",
                [S["sea_moon"]],
                [S["songstress"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Quỷ Linh Ca Kỹ", "en": "Sea Moon Fire Jade + Ghostly Songstress", "zh": "海月火玉 + 鬼灵歌伎"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 123 đi trước Thiên Chiếu, 100% Chí Mạng, Công đứng thứ 2 sát sau Thiên Chiếu",
                    "en": "SPD > 123 ahead of Amaterasu, 100% CRIT, 2nd highest ATK (>92.6% of Amaterasu ATK)",
                    "zh": "速度 > 123 快于天照，满暴，攻击仅次于天照（>天照攻击×0.926）",
                },
            ),
            member(
                3,
                "天照",
                [S["sea_moon"]],
                [S["odokuro"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Hoang Khô Lâu", "en": "Sea Moon Fire Jade + Odokuro", "zh": "海月火玉 + 荒骷髅"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 120, 100% Chí Mạng, Tấn Công CAO NHẤT ĐỘI, nhại nổ và bồi thêm lượt quét sạch bàn",
                    "en": "SPD > 120, 100% CRIT, HIGHEST TEAM ATK, replicates Suzuka's burst then sweeps clean",
                    "zh": "速度 > 120，满暴且全队攻击最高，复制SP铃鹿爆发并追击清场",
                },
                is_green_mark=True,
            ),
            member(
                4,
                "因幡辉夜姬",
                [S["azure"]],
                [],
                {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                {"vi": "Công% / Máu% / ST Chí Mạng", "en": "ATK% / HP% / CRIT DMG", "zh": "任意 / 生 / 暴伤"},
                {"vi": "Đứng sân cộng Bạo Thương", "en": "Passive CRIT DMG Pedestal", "zh": "尾速站场增伤"},
                {
                    "vi": "Tốc < 120 không tới lượt, dồn tối đa ST Chí Mạng truyền cho Linh Lộc SP & Thiên Chiếu",
                    "en": "SPD < 120 never takes a turn, stack max raw CRIT DMG for both carries",
                    "zh": "速度 < 120 不出手，极限堆爆伤",
                },
            ),
            member(
                5,
                "不见岳",
                ["BROKEN"],
                [],
                {"vi": "Tán Kiện (Lẻ Full Phòng Thủ)", "en": "Broken Set (Max DEF)", "zh": "散件极限防御"},
                {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                {"vi": "Đứng sân cộng Tấn Công", "en": "Passive ATK Pedestal", "zh": "尾速站场加攻"},
                {
                    "vi": "Tốc < 120 không tới lượt, dồn tối đa Phòng Thủ chuyển hóa thẳng thành Tấn Công đầu trận",
                    "en": "SPD < 120 never takes a turn, stack maximum DEF for passive team ATK boost",
                    "zh": "速度 < 120 不出手，极限堆防御面板放大双C攻击",
                },
            ),
        ],
    }


def team_sp_tamamo_veteran(bvid="BV1CYAAzMEEg", author="术介爱喝茶"):
    return {
        "score_badge": {
            "vi": "Cựu Binh Dễ Build • Ám Vực Cực",
            "en": "Veteran Friendly • Ultra Rift",
            "zh": "老牌烬玉通用 · 极难度实测",
        },
        "title": {
            "vi": "Tẫn Thiên Ngọc Tảo Tiền + Thần Vô Nguyệt + Y Tà Na Mỹ + Phường Nguyện Duyên + Vân Gian",
            "en": "Blazing Tamamonomae + Kannazuki + Izanami + Bondweaver Enmusubi + Cloudpeak Fukengaku",
            "zh": "烬天玉藻前 + 神无月 + 伊邪那美 + 纺愿缘结神 + 云间不见岳",
        },
        "lineup_code": "",
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Thần Vô Nguyệt (>185) > Y Tà Na Mỹ (>175) > Phường Nguyện Duyên Kết Thần (>145) > Tình Minh (128, Khóa Diệt) > Tẫn Thiên Ngọc Tảo Tiền (>122) > Vân Gian Bất Kiến Nhạc (<122)",
            "en": "Kannazuki (>185) > Izanami (>175) > Bondweaver Enmusubi (>145) > Seimei (128, Lock Death) > Blazing Tamamonomae (>122) > Cloudpeak Fukengaku (<122)",
            "zh": "神无月 (>185速) > 伊邪那美 (>175速) > 纺愿缘结神 (>145速) > 晴明 (128，锁灭) > 烬天玉藻前 (>122速) > 云间不见岳 (<122速)",
        },
        "champion_setup": CHAMPIONS["seimei_death"],
        "bondling_setup": BONDLINGS["tomb_guard_death"],
        "battle_steps": {
            "vi": [
                "Giải pháp cực dễ lắp ngự cho người chơi chưa có Thiên Chiếu / Bình Tướng Môn / Cát Diệp: Tẫn Thiên Ngọc Tảo Tiền hút Tấn Công toàn sân & đánh 9 đoạn Cuồng Cốt + Thổ Tri Thù cực rát.",
                "Mẹo tối ưu hóa chỉ số: Giữ Máu của Tẫn Thiên Ngọc Tảo Tiền < 15.000 và Máu của các hỗ trợ > 15.000 để hiệu ứng bảo hộ và hút công vận hành chuẩn xác nhất.",
                "Nếu chưa có Thần Vô Nguyệt hoặc Vân Gian Bất Kiến Nhạc, thay trực tiếp bằng Lưu Quang Truy Nguyệt Thần (Điếu Bình Hỏa) và Bất Kiến Nhạc SSR (Tán Kiện Full Thủ).",
            ],
            "en": [
                "Accessible veteran carry preset if you lack Amaterasu / Masakado / Kuzunoha: Blazing Tamamonomae steals ATK from the field and unleashes 9-hit Kyokotsu + Tsuchigumo barrages.",
                "Stat tuning tip: Keep Blazing Tamamonomae's HP < 15,000 while keeping supports > 15,000 HP for clean buff routing.",
                "Budget substitution: If missing Kannazuki or Cloudpeak Fukengaku, swap in Luminary Oitsuki (Dangler) and SSR Fukengaku (max DEF).",
            ],
            "zh": [
                "缺少天照/平将门/葛叶时的老牌亲民解：烬天玉藻前偷取全场攻击配合狂骨+土蜘蛛九段连轰，在极·狭间暗域同样全区域通用。",
                "面板细节：烬天玉藻前生命控制在 15000 以下，其余辅助生命 > 15000，确保增益与联动精准定向。",
                "下位替代：若暂无神无月或云间不见岳，可直接替换为流光追月神（钓瓶火）与SSR不见岳（散件极限防御）。",
            ],
        },
        "members": [
            member(
                1,
                "神无月",
                [S["dangler"]],
                [S["shinkirou"]],
                {"vi": "Điếu Bình Hỏa + Thận Khí Lâu", "en": "Dangler + Shinkirou", "zh": "钓瓶火 + 蜃气楼"},
                {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"},
                {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 185 mở đầu vòng lửa (có thể thay bằng Lưu Quang Truy Nguyệt Thần)",
                    "en": "SPD > 185 Orb opener (can substitute Luminary Oitsuki)",
                    "zh": "速度 > 185 先手供火（可由流光追月神替代）",
                },
            ),
            member(
                2,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["aramitama"]],
                {"vi": "Nguyên Hưng Tự + Dạ Hoang Hồn", "en": "Bell-Haunt + Nightly Aramitama", "zh": "元兴寺 + 夜荒魂"},
                {"vi": "Tốc / Chính Xác / Công%", "en": "SPD / Effect HIT / ATK%", "zh": "速 / 命 / 攻"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 175, Máu > 15.000, ưu tiên Chính Xác khóa quái và bào Giáp Boss",
                    "en": "SPD > 175, HP > 15,000, stack Effect HIT for AoE control and DEF shred",
                    "zh": "速度 > 175，生命 > 15000，高命中破防控场",
                },
            ),
            member(
                3,
                "纺愿缘结神",
                [S["wispzoa"]],
                [],
                {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"},
                {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                {"vi": "Tự động kết duyên", "en": "Auto Bond", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 145, 100% Chí Mạng, ST Chí Mạng > 275%, Máu > 15.000",
                    "en": "SPD > 145, 100% CRIT, CRIT DMG > 275%, HP > 15,000",
                    "zh": "速度 > 145，满暴且爆伤 > 275%，生命 > 15000",
                },
            ),
            member(
                4,
                "烬天玉藻前",
                [S["kyokotsu"]],
                [S["tsuchigumo"]],
                {"vi": "Cuồng Cốt + Thổ Tri Thù", "en": "Kyokotsu + Tsuchigumo", "zh": "狂骨 + 土蜘蛛"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 122, 100% Chí Mạng, Máu < 15.000, Tấn Công cao nhất đội để nhận kết duyên",
                    "en": "SPD > 122, 100% CRIT, HP < 15,000, highest team ATK to receive Bondweaver pulls",
                    "zh": "速度 > 122，满暴，生命 < 15000，全队最高攻击",
                },
                is_green_mark=True,
            ),
            member(
                5,
                "云间不见岳",
                [S["azure"]],
                [],
                {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
                {
                    "vi": "Tốc < 122, dồn tối đa Phòng Thủ (thay bằng Bất Kiến Nhạc SSR đều rất mượt)",
                    "en": "SPD < 122, max DEF build (SSR Fukengaku works seamlessly as well)",
                    "zh": "尾速 < 122，极限防御（可用SSR不见岳平替）",
                },
            ),
        ],
    }


def team_sp_menreiki_indirect_boss(bvid="BV1Vb4y1u7CP", author="小野GC", code="|TA|fc2a7c56a22792e400ac73215b887484", use_kosode=False):
    fifth_member = (
        member(
            5,
            "小袖之手",
            [S["fortune_cat"]],
            [S["shinkirou"]],
            {"vi": "Chiêu Tài Miêu + Thận Khí Lâu", "en": "Fortune Cat + Shinkirou", "zh": "招财猫 + 蜃气楼"},
            {"vi": "Tốc / Máu% / Công%", "en": "SPD / HP% / ATK%", "zh": "速 / 生 / 攻"},
            {"vi": "Khóa Kỹ năng 2 (Nối Kim Chỉ)", "en": "Lock Skill 2 (Thread Link)", "zh": "锁定二技能"},
            {
                "vi": "Tốc ~165, nối kim chỉ lên Thủ Lĩnh nhân đôi sát thương gián tiếp nổ từ mặt nạ & bữa tiệc",
                "en": "SPD ~165, links needle onto the Chief Boss to echo indirect mask & feast explosions",
                "zh": "速度约 165，连线首领传导放大空面与食灵的巨额间伤",
            },
        )
        if use_kosode
        else member(
            5,
            "鲸汐千姬",
            ["BROKEN"],
            [],
            {"vi": "Tán Kiện (Full Công & Bạo Thương)", "en": "Broken Set (Max ATK & CRIT DMG)", "zh": "散件高攻高爆伤"},
            {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
            {"vi": "Tự động Yêu thuật", "en": "Auto Skill", "zh": "自动妖术"},
            {
                "vi": "Tốc ~145, cộng khuếch đại sát thương gián tiếp (lưu ý Bạo Thương thấp hơn Diện SP để Thực Linh đút đúng người)",
                "en": "SPD ~145, amplifies indirect DMG (keep CRIT DMG lower than SP Menreiki so Shokurei feeds Menreiki)",
                "zh": "速度约 145，放大间伤乘区（爆伤须低于空面以确保食灵自动喂空面）",
            },
        )
    )
    fifth_vi = "Tiểu Tụ Chi Thủ" if use_kosode else "Kình Tịch Thiên Cơ"
    fifth_en = "Kosode no Te" if use_kosode else "Senhime Resurgent"
    fifth_zh = "小袖之手" if use_kosode else "鲸汐千姬"
    return {
        "score_badge": {
            "vi": "Đơn Thể 100M+ • 0% Chí Mạng",
            "en": "100M+ Boss Killer • 0% CRIT",
            "zh": "首领1亿+攻坚 · 零暴间伤流",
        },
        "title": {
            "vi": f"Không Tướng Diện Linh Khí + Thực Linh + Đế Thích Thiên + Tâm Thú Hồng Diệp + {fifth_vi}",
            "en": f"Void Menreiki + Shokurei + Taishakuten + Heartseeker Momiji + {fifth_en}",
            "zh": f"空相面灵气 + 食灵 + 帝释天 + 心狩鬼女红叶 + {fifth_zh}",
        },
        "lineup_code": code,
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": f"Tâm Thú Hồng Diệp (>186) > Không Tướng Diện Linh Khí (>180, Bạo Thương cao nhất) > Thực Linh (>176) > {fifth_vi} (~155) > Đế Thích Thiên (~140) > Tình Minh (128)",
            "en": f"Heartseeker Momiji (>186) > Void Menreiki (>180, Highest CRIT DMG) > Shokurei (>176) > {fifth_en} (~155) > Taishakuten (~140) > Seimei (128)",
            "zh": f"心狩鬼女红叶 (>186速) > 空相面灵气 (>180速，全队最高爆伤) > 食灵 (>176速) > {fifth_zh} (~155速) > 帝释天 (~140速) > 晴明 (128)",
        },
        "champion_setup": CHAMPIONS["seimei_star_bind"],
        "bondling_setup": BONDLINGS["tomb_guard_death"],
        "battle_steps": {
            "vi": [
                "Đội hình 'Búp Bê Nổ Ấn' kinh điển trên Global để đánh Thủ Lĩnh & Phó Tướng máu trâu mà không cần bất kỳ thức thần 2026 nào.",
                "Tâm Thú Hồng Diệp khóa Đánh thường bào Phòng Thủ Thủ Lĩnh về 0 (nếu chưa có Hồng Diệp SP thì thay bằng Yết Nữ khóa Kỹ năng 3); khi Boss về 0 Giáp, mọi sát thương gián tiếp đều TẤT BẠO nên Không Tướng Diện Linh Khí hoàn toàn không cần Chí Mạng!",
                "Giữ ST Chí Mạng của Không Tướng Diện Linh Khí CAO NHẤT ĐỘI để Thực Linh tự động đút cơm mà không cần bấm dấu xanh tay; bấm dấu đỏ khóa thẳng vào Thủ Lĩnh.",
            ],
            "en": [
                "Classic Global single-target 'Matryoshka Indirect Burst' for high-HP Chief & Deputy bosses requiring zero 2026 releases.",
                "Lock Heartseeker Momiji on Basic Attack to shred Boss DEF to 0 (Sasori on Skill 3 is a 100% free SR substitute); once DEF hits 0, indirect damage ALWAYS crits, letting Void Menreiki build 0% CRIT Rate and pure CRIT DMG!",
                "Make Void Menreiki the highest CRIT DMG unit on the team so Shokurei auto-feeds her on Full Auto; place a Red Mark on the Boss.",
            ],
            "zh": [
                "国际服经典单体“套娃间伤队”：无需新SSR即可在2分50秒内对首领与高血副将轰出1亿+伤害。",
                "心狩鬼女红叶锁普攻快速削空首领防御（可用SR蝎女锁三技能平替）；怪物0防御时间接伤害必定暴击，因此空相面灵气0暴击极限堆爆伤即可！",
                "保持空相面灵气全队爆伤最高，食灵将自动定向喂饭无需手动绿标，开局红标首领即可稳定挂机。",
            ],
        },
        "members": [
            member(
                1,
                "心狩鬼女红叶",
                [S["dangler"]],
                [S["tsuchigumo"]],
                {"vi": "Điếu Bình Hỏa + Thổ Tri Thù", "en": "Dangler + Tsuchigumo", "zh": "钓瓶火 + 土蜘蛛"},
                {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"},
                {"vi": "Khóa Đánh thường", "en": "Lock Basic Attack", "zh": "锁定普攻"},
                {
                    "vi": "Tốc > 186, bào sạch Giáp Thủ Lĩnh về 0 + kích Điếu Bình Hỏa cấp lửa (thay bằng Yết Nữ nếu thiếu)",
                    "en": "SPD > 186, strips Boss DEF to 0 + triggers Dangler Orbs (Sasori is the direct SR replacement)",
                    "zh": "速度 > 186，锁普攻扒光首领防御并触发钓瓶火（缺SP红叶可用蝎女替代）",
                },
            ),
            member(
                2,
                "空相面灵气",
                [S["sea_moon"]],
                [S["shinkirou"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Thận Khí Lâu", "en": "Sea Moon Fire Jade + Shinkirou", "zh": "海月火玉 + 蜃气楼"},
                {"vi": "Tốc / Công% / ST Chí Mạng", "en": "SPD / ATK% / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 180, 0% Chí Mạng, dồn ST Chí Mạng CAO NHẤT ĐỘI (>330%) để Thực Linh tự đút cơm",
                    "en": "SPD > 180, 0% CRIT Rate needed, HIGHEST TEAM CRIT DMG (>330%) so Shokurei auto-targets her",
                    "zh": "速度 > 180，零暴击极限堆全队最高爆伤（>330%），确保食灵自动喂饭",
                },
                is_green_mark=True,
            ),
            member(
                3,
                "食灵",
                [S["wispzoa"]],
                [S["shinkirou"]],
                {"vi": "Di Niệm Hỏa + Thận Khí Lâu", "en": "Wispzoa + Shinkirou", "zh": "遗念火 + 蜃气楼"},
                {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 176 đi ngay sau Diện SP, dồn tối đa Tấn Công nâng trần ghi nhận bữa ăn",
                    "en": "SPD > 176 right after SP Menreiki, stack high ATK to raise Feast damage cap",
                    "zh": "速度 > 176 紧随空面出手，高攻击拉高飨食记录上限",
                },
            ),
            member(
                4,
                "帝释天",
                [S["azure"]],
                [S["shinkirou"]],
                {"vi": "Hỏa Linh + Thận Khí Lâu", "en": "Azure Basan + Shinkirou", "zh": "火灵 + 蜃气楼"},
                {"vi": "Công% / Công% / Công%", "en": "ATK% / ATK% / ATK%", "zh": "攻 / 攻 / 攻"},
                {"vi": "Cắm Kim Liên rồi Đánh thường / Khóa KN2", "en": "Plant Lotus then Basic / Skill 2", "zh": "挂金莲后普攻或锁二"},
                {
                    "vi": "Tốc ~140, Full Tấn Công khuếch đại +40% sát thương truyền dẫn lên Thủ Lĩnh",
                    "en": "SPD ~140, triple ATK% for Golden Lotus damage amplification on the Boss",
                    "zh": "速度约 140，极限堆攻击放大金莲传导伤害",
                },
            ),
            fifth_member,
        ],
    }


def team_yuki_gozen_freeze_burst(bvid="BV1ozpn61EEC", author="大猪小猪罗玉盘"):
    return {
        "score_badge": {
            "vi": "18s Tinh Anh 13M • 100s Thủ Lĩnh 80M",
            "en": "18s 13M Elite • 100s 80M Boss",
            "zh": "18秒1300万精英 · 100秒8000万首领",
        },
        "title": {
            "vi": "Tuyết Ngự Tiền + Thanh Cơ + Sửu Thời Chi Nữ + Nhân Phiên Huy Dạ Cơ + Bất Kiến Nhạc",
            "en": "Yuki Gozen + Kiyohime + Ushi no Toki + Inaba Kaguya + Fukengaku",
            "zh": "雪御前 + 清姬 + 丑时之女 + 因幡辉夜姬 + 不见岳",
        },
        "lineup_code": "",
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Thanh Cơ (>195) > Sửu Thời Chi Nữ (>185) > Tình Minh (128, Tinh + Phược) > Tuyết Ngự Tiền (>124) > Nhân Phiên Huy Dạ Cơ (<122) > Bất Kiến Nhạc (<120)",
            "en": "Kiyohime (>195) > Ushi no Toki (>185) > Seimei (128, Star + Bind) > Yuki Gozen (>124) > Inaba Kaguya (<122) > Fukengaku (<120)",
            "zh": "清姬 (>195速) > 丑时之女 (>185速) > 晴明 (128，星+缚) > 雪御前 (>124速) > 因幡辉夜姬 (<122) > 不见岳 (<120)",
        },
        "champion_setup": CHAMPIONS["seimei_star_bind"],
        "bondling_setup": BONDLINGS["tomb_guard_death"],
        "battle_steps": {
            "vi": [
                "Khắc tinh số 1 của Vùng Hắc Báo & Tinh Anh đông quái: Thanh Cơ đeo Tuyết U Hồn vừa đóng băng cứng toàn bộ quái phản kích vừa xuyên trừ sạch Phòng Thủ về 0.",
                "Lưu ý quan trọng từ thực chiến: Tuyệt đối dùng Thanh Cơ chứ KHÔNG thay bằng Y Tà Na Mỹ khi đi kèm Sửu Thời Chi Nữ (Y Tà Na Mỹ làm rối rơm nhảy lượt quá nhanh khiến mất Phược của Tình Minh!).",
                "Sau khi Sửu Thời Chi Nữ cắm rối rơm vào Boss chính, chuyển dấu đỏ sang rối rơm để Tuyết Ngự Tiền chém xuyên 2 mục tiêu bốc hơi 80M máu trong 100 giây.",
            ],
            "en": [
                "Hard counter against Dark Leopard counter-mobs & Elite waves: Snow Spirit Kiyohime freezes every add solid while shredding DEF to 0.",
                "Critical practical rule: Always pair Ushi no Toki with Kiyohime rather than Izanami here—Izanami's turn-acceleration burns through the Straw Doll's turns too fast and drops Seimei's Bind!",
                "Once Ushi plants the Straw Doll on the Boss, focus Red Mark on the doll so Yuki Gozen cleaves double-amplified damage (80M in 100s).",
            ],
            "zh": [
                "黑豹反击怪与精英抢伤克星：雪幽魂清姬群体冰冻控死全部小怪并叠毒破防至零。",
                "实战核心铁律：搭配丑女草人时务必使用清姬而不要换伊邪那美（那美会让草人回合跳得过快导致提前消失并丢失晴明缚增伤）。",
                "丑女连上首领草人后红标草人，雪御前刀刀双倍溅射，实测精英18秒1300万、首领100秒8000万伤害。",
            ],
        },
        "members": [
            member(
                1,
                "清姬",
                [S["snow_spirit"]],
                [S["tsuchigumo"]],
                {"vi": "Tuyết U Hồn + Thổ Tri Thù", "en": "Snow Spirit + Tsuchigumo", "zh": "雪幽魂 + 土蜘蛛"},
                {"vi": "Tốc / Chính Xác / Máu%", "en": "SPD / Effect HIT / HP%", "zh": "速 / 命 / 生"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 195, Chính Xác cao đóng băng toàn sân & trừ sạch Giáp mà không làm mất rối rơm sớm",
                    "en": "SPD > 195, high Effect HIT to freeze adds & shred DEF without expiring Straw Doll early",
                    "zh": "速度 > 195，高命中群体冰冻破防且不加速消耗草人回合",
                },
            ),
            member(
                2,
                "丑时之女",
                [S["kyokotsu"]],
                [S["odokuro"]],
                {"vi": "Cuồng Cốt + Hoang Khô Lâu", "en": "Kyokotsu + Odokuro", "zh": "狂骨 + 荒骷髅"},
                {"vi": "Tốc / Chính Xác / Máu%", "en": "SPD / Effect HIT / HP%", "zh": "速 / 命 / 生"},
                {"vi": "Tự động cắm Rối rơm", "en": "Auto Straw Doll", "zh": "自动连草人"},
                {
                    "vi": "Tốc > 185, nối Rối rơm khuếch đại toàn bộ sát thương Cuồng Cốt truyền vào Thủ Lĩnh",
                    "en": "SPD > 185, links Straw Doll onto Boss with Kyokotsu + Odokuro transfer bonus",
                    "zh": "速度 > 185，狂骨荒骷髅草人大幅放大传导伤害",
                },
            ),
            member(
                3,
                "雪御前",
                [S["sea_moon"]],
                [S["tsuchigumo"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Thổ Tri Thù", "en": "Sea Moon Fire Jade + Tsuchigumo", "zh": "海月火玉 + 土蜘蛛"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 124, 100% Chí Mạng, dồn tối đa Công & ST Chí Mạng chém mục tiêu đang đóng băng",
                    "en": "SPD > 124, 100% CRIT, max ATK & CRIT DMG punishing frozen & DEF-broken targets",
                    "zh": "速度 > 124，满暴高爆伤，对冰冻零防目标打出毁灭级爆发",
                },
                is_green_mark=True,
            ),
            member(
                4,
                "因幡辉夜姬",
                [S["azure"]],
                [],
                {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                {"vi": "Công% / Máu% / ST Chí Mạng", "en": "ATK% / HP% / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                {
                    "vi": "Tốc < 122, cấp Quỷ Hỏa đầu trận và truyền ST Chí Mạng cho Tuyết Ngự Tiền",
                    "en": "SPD < 122, supplies starting Orbs and massive CRIT DMG share to Yuki Gozen",
                    "zh": "尾速 < 122，火灵供火并提供高额爆伤加成",
                },
            ),
            member(
                5,
                "不见岳",
                ["BROKEN"],
                [],
                {"vi": "Tán Kiện (Lẻ Full Phòng Thủ)", "en": "Broken Set (Max DEF)", "zh": "散件极限防御"},
                {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                {"vi": "Đứng sân cộng Tấn Công", "en": "Passive ATK Pedestal", "zh": "站场加攻"},
                {
                    "vi": "Tốc < 120 (hoặc thay bằng Thần Vô Nguyệt nếu muốn tự động tái cấp lửa dài hơi)",
                    "en": "SPD < 120 max DEF pedestal (or swap in Kannazuki for longer fights)",
                    "zh": "尾速极限堆防御（长线作战亦可换神无月供火）",
                },
            ),
        ],
    }


def team_kujaku_peacock_specialist(bvid="BV1MU411Z7hA", author="在下小贱哥哥"):
    return {
        "score_badge": {
            "vi": "Chỉ Cần 60% Crit • Chuyên Trị Khổng Tước",
            "en": "Only 60% CRIT Needed • Peacock Counter",
            "zh": "仅需60%暴击 · 孔雀区域特攻",
        },
        "title": {
            "vi": "Khổng Tước Minh Vương + Thiên Cơ + Phường Nguyện Duyên + Y Tà Na Mỹ + Nhân Phiên",
            "en": "Kujaku-Myoo + Senhime + Bondweaver Enmusubi + Izanami + Inaba Kaguya",
            "zh": "孔雀明王 + 千姬 + 纺愿缘结神 + 伊邪那美 + 因幡辉夜姬",
        },
        "lineup_code": "",
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Thiên Cơ (>205) > Phường Nguyện Duyên Kết Thần (~201) > Y Tà Na Mỹ (>190) > Nguyên Lại Quang (142) > Khổng Tước Minh Vương (>126, 60% Chí Mạng) > Nhân Phiên Huy Dạ Cơ (<125)",
            "en": "Senhime (>205) > Bondweaver Enmusubi (~201) > Izanami (>190) > Yorimitsu (142) > Kujaku-Myoo (>126, 60% CRIT) > Inaba Kaguya (<125)",
            "zh": "千姬 (>205速) > 纺愿缘结神 (~201速) > 伊邪那美 (>190速) > 源赖光 (142) > 孔雀明王 (>126速，60%暴击) > 因幡辉夜姬 (<125速)",
        },
        "champion_setup": CHAMPIONS["yorimitsu"],
        "bondling_setup": BONDLINGS["seductress"],
        "battle_steps": {
            "vi": [
                "Chuyên trị Vùng Khổng Tước (xóa buff) và cực dễ đắp ngự: Khi bung Kết Giới Khổng Tước Vũ, Khổng Tước Minh Vương tự cộng +40% Chí Mạng từ Chính Xác chuyển hóa nên bảng chỉ số CHỈ CẦN 60% Chí Mạng, phần còn lại dồn sạch vào ST Chí Mạng (>310%)!",
                "Kết giới của Khổng Tước Minh Vương, Chùy Thiên Cơ và Nguyện Lực Nhân Phiên không thể bị cơ chế Vùng Khổng Tước xóa bỏ.",
                "Phối hợp Anh Kiệt Nguyên Lại Quang (Tốc 142) kéo lượt và cộng thêm ST Chí Mạng nội tại Vô Úy, xả mưa lông vũ dọn sạch cả quái phụ lẫn Thủ Lĩnh.",
            ],
            "en": [
                "Tailor-made against Dark Peacock's buff-dispel mechanic with lenient Soul requirements: once Kujaku-Myoo opens her Plumage Realm, she gains up to +40% CRIT, so you ONLY need ~60% CRIT on her stat sheet and can stack 310%+ CRIT DMG!",
                "Realm fields from Kujaku-Myoo, Senhime's Conch, and Inaba Kaguya's Wish Power cannot be stripped by Dark Peacock.",
                "Pair with Minamoto no Yorimitsu (142 SPD) for Fearless CRIT DMG scaling and rapid multi-hit feather volleys.",
            ],
            "zh": [
                "孔雀驱散区域特攻且御魂极易成型：孔雀明王展开结界后自带最高40%暴击加成，面板仅需堆 60% 暴击即可满暴，其余词条全堆 310%+ 极限爆伤！",
                "孔雀结界、千姬锤子与因幡愿力均属于结界/印记类效果，无惧孔雀区域驱散机制。",
                "搭配国际服英杰源赖光（142速）无畏被动与血之契增伤，多段翎羽横扫全场。",
            ],
        },
        "members": [
            member(
                1,
                "千姬",
                [S["nuribotoke"]],
                [S["odokuro"]],
                {"vi": "Đồ Phật + Hoang Khô Lâu", "en": "Nuribotoke + Odokuro", "zh": "涂佛 + 荒骷髅"},
                {"vi": "Tốc / Công% / Công%", "en": "SPD / ATK% / ATK%", "zh": "速 / 攻 / 攻"},
                {"vi": "Cắm Chùy rồi Đánh thường / Tự động", "en": "Plant Conch then Basic / Auto", "zh": "插锤后普攻或自动"},
                {
                    "vi": "Tốc > 205, giữ nhịp Quỷ Hỏa và khuếch đại sát thương ổn định",
                    "en": "SPD > 205, anchors team Orb generation and damage aura",
                    "zh": "速度 > 205，稳定供火与增伤",
                },
            ),
            member(
                2,
                "纺愿缘结神",
                [S["azure"]],
                [],
                {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                {"vi": "Tốc / Máu% / ST Chí Mạng", "en": "SPD / HP% / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                {"vi": "Tự động kết duyên", "en": "Auto Bond", "zh": "自动妖术"},
                {
                    "vi": "Tốc ~201, 100% Chí Mạng, ST Chí Mạng ~275% (có thể thay bằng Duyên Kết Thần SSR)",
                    "en": "SPD ~201, 100% CRIT, ~275% CRIT DMG (SSR Enmusubi works as budget option)",
                    "zh": "速度约 201，满暴 275% 爆伤（可用SSR缘结神替代）",
                },
            ),
            member(
                3,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["aramitama"]],
                {"vi": "Nguyên Hưng Tự + Dạ Hoang Hồn", "en": "Bell-Haunt + Nightly Aramitama", "zh": "元兴寺 + 夜荒魂"},
                {"vi": "Tốc / Chính Xác / Công%", "en": "SPD / Effect HIT / ATK%", "zh": "速 / 命 / 攻"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 190, khóa quái phụ kích điều kiện tăng sát thương Minh Ốc / Nguyên Hưng Tự",
                    "en": "SPD > 190, controls adds to activate House Imp / Bell-Haunt bonus multipliers",
                    "zh": "速度 > 190，控住小怪稳触发鸣屋与元兴寺双增伤",
                },
            ),
            member(
                4,
                "孔雀明王",
                [S["house_imp"]],
                [S["tsuchigumo"]],
                {"vi": "Minh Ốc + Thổ Tri Thù", "en": "House Imp + Tsuchigumo", "zh": "鸣屋 + 土蜘蛛"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 126, CHỈ CẦN ~60% Chí Mạng, dồn 300%+ ST Chí Mạng & Tấn Công cao nhất đội",
                    "en": "SPD > 126, ONLY ~60% CRIT Rate required, stack 300%+ CRIT DMG & highest team ATK",
                    "zh": "速度 > 126，仅需约 60% 暴击，极限堆 300%+ 爆伤且全队最高攻",
                },
                is_green_mark=True,
            ),
            member(
                5,
                "因幡辉夜姬",
                ["BROKEN"],
                [],
                {"vi": "Tán Kiện (Lẻ Full Bạo Thương)", "en": "Broken Set (Max CRIT DMG)", "zh": "散件极限爆伤"},
                {"vi": "Công% / Máu% / ST Chí Mạng", "en": "ATK% / HP% / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                {
                    "vi": "Tốc < 125, cung cấp Nguyện Lực và ST Chí Mạng không thể bị xóa",
                    "en": "SPD < 125, supplies unstrippable Wish Orbs and CRIT DMG share",
                    "zh": "尾速 < 125，提供不可驱散的愿力与爆伤加成",
                },
            ),
        ],
    }


def team_susanoo_amaterasu_elite_18s(bvid="BV1kUsR6sEHr", author="魷魚的葉洄老師"):
    return {
        "score_badge": {
            "vi": "18s • 12M Tinh Anh 4 Vùng",
            "en": "18s • 12M All-Realm Elite",
            "zh": "18秒1200万 · 四区域精英通用",
        },
        "title": {
            "vi": "Thiên Chiếu + Tu Tá Chi Nam + Y Tà Na Mỹ + Nhân Phiên Huy Dạ Cơ + Bất Kiến Nhạc",
            "en": "Amaterasu + Susanoo + Izanami + Inaba Kaguya + Fukengaku",
            "zh": "天照 + 须佐之男 + 伊邪那美 + 因幡辉夜姬 + 不见岳",
        },
        "lineup_code": "",
        "bvid": bvid,
        "video_url": f"https://www.bilibili.com/video/{bvid}",
        "author": author,
        "speed_axis": {
            "vi": "Y Tà Na Mỹ (>145) > Nguyên Lại Quang (142) > Thiên Chiếu (>130, Công cao nhất) > Tu Tá Chi Nam (>125) > Nhân Phiên Huy Dạ Cơ (<122) > Bất Kiến Nhạc (<120)",
            "en": "Izanami (>145) > Yorimitsu (142) > Amaterasu (>130, Highest ATK) > Susanoo (>125) > Inaba Kaguya (<122) > Fukengaku (<120)",
            "zh": "伊邪那美 (>145速) > 源赖光 (142) > 天照 (>130速，全队最高攻) > 须佐之男 (>125速) > 因幡辉夜姬 (<122) > 不见岳 (<120)",
        },
        "champion_setup": CHAMPIONS["yorimitsu"],
        "bondling_setup": BONDLINGS["seductress"],
        "battle_steps": {
            "vi": [
                "Cặp bài trùng Quốc Tế Thiên Chiếu + Tu Tá Chi Nam chuyên càn quét Tinh Anh cả 4 vùng trong đúng 18 giây (~12M sát thương).",
                "Thiên Chiếu đi trước dọn sạch toàn bộ quái vệ tinh xung quanh, giúp 6 tia sét Thiên Uy của Tu Tá Chi Nam giội thẳng 100% vào quái Tinh Anh chính không bị chia sát thương.",
                "Toàn bộ 2 vị trí cuối (Nhân Phiên + Bất Kiến Nhạc) đứng dưới tốc 122 không tốn lượt ra chiêu.",
            ],
            "en": [
                "Iconic Global duo Amaterasu + Susanoo engineered to delete any of the 4-Realm Elites in 18 seconds (~12M burst).",
                "Amaterasu sweeps every side minion first so Susanoo's 6-strike Heavenly Might concentrates 100% onto the isolated Elite commander.",
                "Inaba Kaguya and Fukengaku stay below 122 SPD to avoid wasting turn animations.",
            ],
            "zh": [
                "国际服高人气双神组合（天照+须佐之男），18秒稳定轰出1200万伤害通吃四区域精英。",
                "天照先手清光两侧小怪，随后须佐之男六段天威雷击100%集中劈向精英主怪完成斩杀。",
                "因幡与不见岳沉底不出手，最大化压缩动画耗时。",
            ],
        },
        "members": [
            member(
                1,
                "伊邪那美",
                [S["bell_haunt"]],
                [S["aramitama"]],
                {"vi": "Nguyên Hưng Tự + Dạ Hoang Hồn", "en": "Bell-Haunt + Nightly Aramitama", "zh": "元兴寺 + 夜荒魂"},
                {"vi": "Tốc / Chính Xác / Công%", "en": "SPD / Effect HIT / ATK%", "zh": "速 / 命 / 攻"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 145 đi trước Anh Kiệt Nguyên Lại Quang, phá Giáp toàn diện",
                    "en": "SPD > 145 ahead of Yorimitsu for opening AoE DEF break",
                    "zh": "速度 > 145 快于源赖光，开局群体破防控场",
                },
            ),
            member(
                2,
                "天照",
                [S["sea_moon"]],
                [S["odokuro"]],
                {"vi": "Hải Nguyệt Hỏa Ngọc + Hoang Khô Lâu", "en": "Sea Moon Fire Jade + Odokuro", "zh": "海月火玉 + 荒骷髅"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 130, 100% Chí Mạng, Tấn Công CAO NHẤT ĐỘI quét sạch quái phụ mở đường",
                    "en": "SPD > 130, 100% CRIT, HIGHEST TEAM ATK to clear side minions",
                    "zh": "速度 > 130，满暴且全队最高攻，一轮清杂并复制须佐单体雷击",
                },
                is_green_mark=True,
            ),
            member(
                3,
                "须佐之男",
                [S["kyokotsu"]],
                [S["songstress"]],
                {"vi": "Cuồng Cốt + Quỷ Linh Ca Kỹ", "en": "Kyokotsu + Ghostly Songstress", "zh": "狂骨 + 鬼灵歌伎"},
                {"vi": "Công% / Công% / ST Chí Mạng", "en": "ATK% / ATK% / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                {"vi": "Tự động (Kỹ năng 3)", "en": "Auto (Skill 3)", "zh": "自动妖术"},
                {
                    "vi": "Tốc > 125 đi ngay sau Thiên Chiếu, 100% Chí Mạng, giật 6 tia sét dứt điểm Tinh Anh",
                    "en": "SPD > 125 right behind Amaterasu, 100% CRIT, 6-hit single-target execution",
                    "zh": "速度 > 125 紧跟天照，满暴六段天威精准点杀主怪",
                },
            ),
            member(
                4,
                "因幡辉夜姬",
                [S["azure"]],
                [],
                {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                {"vi": "Công% / Máu% / ST Chí Mạng", "en": "ATK% / HP% / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                {"vi": "Đứng sân cộng Bạo Thương", "en": "Passive CRIT DMG Pedestal", "zh": "站场增伤"},
                {
                    "vi": "Tốc < 122, cấp đủ lửa cho cả Thiên Chiếu và Tu Tá Chi Nam xả chiêu",
                    "en": "SPD < 122, provides starting Orbs and CRIT DMG share",
                    "zh": "速度 < 122，火灵供火加爆伤",
                },
            ),
            member(
                5,
                "不见岳",
                ["BROKEN"],
                [],
                {"vi": "Tán Kiện (Lẻ Full Phòng Thủ)", "en": "Broken Set (Max DEF)", "zh": "散件极限防御"},
                {"vi": "Thủ% / Thủ% / Thủ%", "en": "DEF% / DEF% / DEF%", "zh": "防 / 防 / 防"},
                {"vi": "Đứng sân cộng Tấn Công", "en": "Passive ATK Pedestal", "zh": "站场加攻"},
                {
                    "vi": "Tốc < 120, tăng mạnh Tấn Công cho song sát Thiên Chiếu + Tu Tá",
                    "en": "SPD < 120, boosts base ATK scaling for both carries",
                    "zh": "速度 < 120，极限防御拉高双C攻击",
                },
            ),
        ],
    }


# ==============================================================================
# 5 Complete Rift Boss Realms Modeled 1:1 After In-Game Rift's Shadow Map:
#   4 Dark Guardian Totem Realms (Dragon, Fox, Leopard, Peacock) + 1 All-4-Realms
#   Each Realm exposes the exact 3 In-Game Map Target Nodes:
#     1. chief  (Thủ Lĩnh / Chief Boss: 1 Node, 2/2 Attempts, 134.4M HP)
#     2. deputy (Phó Tướng / Deputy:    2 Nodes, 4/4 Attempts, 67.2M HP)
#     3. elite  (Tinh Anh / Elite:      6 Nodes, 6/6 Attempts, 33.6M HP)
# ==============================================================================

RIFT_REGIONS = [
    # 1. DARK SHINRYU DRAGON REALM (暗神龙区域 — Ngự Linh Tình Minh)
    {
        "key": "dragon",
        "order": 1,
        "kind": "realm",
        "totem_owner": {"vi": "Ngự Linh Tình Minh", "en": "Seimei's Dark Totem", "zh": "晴明暗御灵"},
        "boss_cn": "",
        "boss_heroid": 0,
        "boss_avatar": "/assets/rift/rift_dark_dragon.jpg",
        "est_time": {"vi": "Trừ Trần Lửa", "en": "Max-Orb Cut", "zh": "削减火上限"},
        "short_name": {"vi": "Ám Thần Long", "en": "Dark Shinryu", "zh": "暗神龙"},
        "title": {
            "vi": "Vùng Ám Thần Long — Sơ Đồ Đánh Thủ Lĩnh • Phó Tướng • Tinh Anh (Global)",
            "en": "Dark Shinryu Realm — Chief Boss • Deputy • Elite Map Lineups (Global)",
            "zh": "暗神龙区域 — 首领 · 副将 · 精英实战对应阵容图（国际服）",
        },
        "desc": {
            "vi": "Vùng phong ấn Ngự Linh Ám Thần Long cắt giảm trần Quỷ Hỏa tối đa của phe ta. Hãy bấm chọn đúng nút mục tiêu bạn đang khiêu chiến trên bản đồ trong game (Thủ Lĩnh trên đỉnh, 2 Phó Tướng ở giữa hoặc 6 Tinh Anh bên dưới) để xem đội hình chống đứt lửa chuẩn nhất.",
            "en": "The Dark Shinryu totem realm reduces your maximum Orb cap. Tap the exact enemy node you are challenging on the in-game map below (1 Chief Boss at apex, 2 Deputies in middle, or 6 Elites at base) to load its anti-Orb-starve team.",
            "zh": "暗神龙领地会大幅削减我方鬼火上限。请在下方还原游戏内的三层暗域节点图中，直接点击您当前准备攻打的目标（顶层首领、中层2只副将、底层6只精英）查看对应不断火阵容。",
        },
        "gimmick_tag": {"vi": "Cơ Chế: Trừ Trần Quỷ Hỏa Tối Đa", "en": "Gimmick: Reduces Max Orb Cap", "zh": "领地机制：削减鬼火上限"},
        "search_aliases": "vung than long am than long dark dragon shinryu rift giam quy hoa khoa lua ngu linh tinh minh",
        "rules": [
            {
                "vi": "Tránh dùng thuần Cuồng Cốt khi trần lửa bị ép thấp: Ưu tiên Ẩn Niệm hoặc Hải Nguyệt Hỏa Ngọc (xài Nguyện Lực Nhân Phiên độc lập với Quỷ Hỏa) để giữ 100% sát thương.",
                "en": "Avoid pure Kyokotsu under reduced Orb cap: Run Possessor or Sea Moon Fire Jade (powered by Inaba Kaguya's independent Wish Power pool) for full multipliers.",
                "zh": "鬼火上限被压缩时少用纯狂骨：优先采用隐念或海月火玉（消耗因幡独立愿力条），全程保持满倍率伤害。",
            },
            {
                "vi": "Chuỗi cấp lửa bất tử ở Ám Thần Long: Điếu Bình Hỏa trên Thần Vô Nguyệt + 2 bộ Di Niệm Hỏa hoặc Chùy Thiên Cơ giúp đánh trọn 3 phút không bao giờ kẹt lửa.",
                "en": "Unbreakable Orb engine in Dark Shinryu: Dangler on Kannazuki + dual Wispzoa supports (or Senhime's Conch) sustains 3-minute Boss fights effortlessly.",
                "zh": "不断火核心组合：神无月钓瓶火搭配双遗念火辅助（或千姬插锤），三分钟长线攻坚永不卡火。",
            },
            {
                "vi": "Thứ tự phá phong ấn giống trong game: Hạ Tinh Anh (6 lượt) làm yếu quái phụ Phó Tướng → Hạ Phó Tướng (4 lượt) xóa sạch 2 hộ vệ của Thủ Lĩnh → Dồn tổng lực diệt Thủ Lĩnh (2 lượt).",
                "en": "In-game seal progression: Clear Elites (6 chances) to weaken Deputy adds → Clear Deputies (4 chances) to remove the Chief's 2 side guards → Finish the Chief Boss (2 chances).",
                "zh": "暗域破印联动顺序：先清精英（6次）削弱副将随从 → 再破副将（4次）直接清除首领两侧护卫 → 最后集火首领（2次）。",
            },
        ],
        "modes": [
            {
                "mode_key": "chief",
                "rift_rank": "chief",
                "node_count": 1,
                "quota_badge": {"vi": "2 / 2 Lượt", "en": "2 / 2 Chances", "zh": "2 / 2 次挑战"},
                "hp_badge": {"vi": "Máu: 134.4M (+2 Hộ Vệ)", "en": "HP: 134.4M (+2 Guards)", "zh": "血量：1.344亿（含2护卫）"},
                "badge": {"vi": "ĐỈNH BẢN ĐỒ • 1 THỦ LĨNH", "en": "MAP APEX • 1 CHIEF BOSS", "zh": "地图顶层 · 1只首领"},
                "title": {
                    "vi": "Thủ Lĩnh: Ám Thần Long (Trùm Cuối Vùng)",
                    "en": "Chief Boss: Dark Shinryu (Apex Boss)",
                    "zh": "首领：暗神龙（顶层主怪）",
                },
                "subtitle": {
                    "vi": "Tối đa 2 lượt đánh • Cần đội giữ lửa bền bỉ 3 phút để đạt mốc 80M–140M+ sát thương",
                    "en": "Max 2 attempts • Requires sustained 3-minute anti-Orb-drain DPS for 80M–140M+ score",
                    "zh": "限挑战2次 · 需稳定续航供火打满3分钟，目标伤害8000万～1.4亿+",
                },
                "stages": [
                    {
                        "stage_key": "dragon_chief_masakado",
                        "floor_badge": {"vi": "Đội 1: Đỉnh Cao 2026 (Bình Tướng Môn Ẩn Niệm)", "en": "Team 1: 2026 Meta (Possessor Masakado)", "zh": "一队：2026顶配（隐念平将门）"},
                        "time_badge": {"vi": "95M–140M • Tự Động", "en": "95M–140M • Full Auto", "zh": "9500万～1.4亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Thần Long: Ẩn Niệm + Thổ Tri Thù cộng sát thương theo nhịp đánh liên tiếp, kết hợp Song Di Niệm Hỏa + Điếu Bình Hỏa bỏ qua hoàn toàn cơ chế cắt trần Quỷ Hỏa.",
                            "en": "Vs Dark Shinryu Chief: Possessor + Tsuchigumo scales per consecutive hit while Dual Wispzoa + Dangler completely ignores the Max-Orb penalty.",
                            "zh": "针对暗神龙首领：隐念+土蜘蛛不依赖剩余鬼火数，配合双遗念火+钓瓶火彻底无视减火上限。",
                        },
                        "team": team_masakado_kannazuki_universal(
                            bvid="BV1xRNT67ERW",
                            author="阴阳师阵容菌",
                            code="|TA|472a93221224580a149e62609669cd26",
                        ),
                    },
                    {
                        "stage_key": "dragon_chief_amaterasu",
                        "floor_badge": {"vi": "Đội 2: Quốc Dân Global (Thiên Chiếu + Thiên Cơ)", "en": "Team 2: Global Staple (Amaterasu + Senhime)", "zh": "二队：国民通用（海月天照+千姬）"},
                        "time_badge": {"vi": "80M–110M • Không Cần Tướng Mới", "en": "80M–110M • No 2026 Units", "zh": "8000万～1.1亿 · 免新卡"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Thần Long: Chùy Thiên Cơ cộng Nguyện Lực Nhân Phiên (8 tầng độc lập không bị trừ trần) nuôi Thiên Chiếu Hải Nguyệt xả đại chiêu đều đặn suốt 3 phút.",
                            "en": "Vs Dark Shinryu Chief: Senhime's Conch plus Inaba's independent 8-stack Wish Power keeps Sea Moon Amaterasu firing every turn.",
                            "zh": "针对暗神龙首领：千姬锤子叠加因幡独立8点愿力池，保障海月天照全程满火力轰炸首领。",
                        },
                        "team": team_amaterasu_4realm_classic(bvid="BV1TaRdB3Ekd", author="快乐陈小包"),
                    },
                    {
                        "stage_key": "dragon_chief_menreiki",
                        "floor_badge": {"vi": "Đội 3: Đơn Thể 0% Crit (Không Tướng Diện)", "en": "Team 3: 0% CRIT Boss Killer (SP Menreiki)", "zh": "三队：零暴单体（空相面灵气）"},
                        "time_badge": {"vi": "100M+ • Dễ Ghép Ngự", "en": "100M+ • Easy 0%-CRIT Souls", "zh": "1亿+ · 零暴易成型"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Thần Long (khi đã hạ Phó Tướng dọn bớt hộ vệ): Bấm dấu đỏ vào Thủ Lĩnh để dồn 100M+ sát thương gián tiếp tất bạo không cần Chí Mạng.",
                            "en": "Vs Dark Shinryu Chief (ideal once Deputies clear side guards): Red-mark the Chief Boss for 100M+ guaranteed indirect crits.",
                            "zh": "针对暗神龙首领（副将已破时更佳）：开局红标首领，依靠空面+食灵零暴间伤轻松轰出破亿总伤。",
                        },
                        "team": team_sp_menreiki_indirect_boss(),
                    },
                ],
            },
            {
                "mode_key": "deputy",
                "rift_rank": "deputy",
                "node_count": 2,
                "quota_badge": {"vi": "4 / 4 Lượt", "en": "4 / 4 Chances", "zh": "4 / 4 次挑战"},
                "hp_badge": {"vi": "Máu: 67.2M / Con", "en": "HP: 67.2M Each", "zh": "血量：6720万 / 只"},
                "badge": {"vi": "TẦNG GIỮA • 2 PHÓ TƯỚNG", "en": "MID TIER • 2 DEPUTIES", "zh": "地图中层 · 2只副将"},
                "title": {
                    "vi": "Phó Tướng Ám Thần Long (2 Nút Giữa Bản Đồ)",
                    "en": "Dark Shinryu Deputies (2 Mid-Map Nodes)",
                    "zh": "暗神龙副将（中层 2 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 4 lượt đánh • Hạ 2 Phó Tướng sẽ trực tiếp xóa quái hộ vệ hai bên của Thủ Lĩnh Ám Thần Long",
                    "en": "Max 4 attempts • Defeating the 2 Deputies directly removes Dark Shinryu's side guards",
                    "zh": "限挑战4次 · 击破2只副将后可直接削去暗神龙首领身旁的护卫小怪",
                },
                "stages": [
                    {
                        "stage_key": "dragon_deputy_kuzunoha",
                        "floor_badge": {"vi": "Đội 1: Đơn Ăn Trọn Phó Tướng (Cát Diệp Hải Nguyệt)", "en": "Team 1: Solo 1-Shot Deputy (Sea Moon Kuzunoha)", "zh": "一队：单吃满血副将（海月葛叶）"},
                        "time_badge": {"vi": "67.2M–150M • Tự Động", "en": "67.2M–150M • Full Auto", "zh": "单吃6720万+ · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Thần Long: Cát Diệp Hải Nguyệt + Thần Vô Nguyệt Điếu Bình Hỏa vừa quét sạch đám quái tùy tùng vừa một mình nuốt trọn cây máu 67.2M của Phó Tướng.",
                            "en": "Vs Dark Shinryu Deputy: Sea Moon Kuzunoha + Dangler Kannazuki clears Deputy retinues and solo-deletes the entire 67.2M HP bar.",
                            "zh": "针对暗神龙副将：海月葛叶配钓瓶火神无月无惧减火，单人即可打穿整只满血困难副将。",
                        },
                        "team": team_kuzunoha_solo_carry(),
                    },
                    {
                        "stage_key": "dragon_deputy_amaterasu",
                        "floor_badge": {"vi": "Đội 2: Quốc Dân Dọn Quái + Phó Tướng (Thiên Chiếu)", "en": "Team 2: Global Staple Cleave (Amaterasu)", "zh": "二队：国民清杂攻坚（天照+千姬）"},
                        "time_badge": {"vi": "65M–95M • Tự Động", "en": "65M–95M • Full Auto", "zh": "6500万～9500万 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Thần Long: Dùng chung đúng 1 bộ Thiên Chiếu + Thiên Cơ với Thủ Lĩnh để khỏi mất công chuyển đội hình giữa trận.",
                            "en": "Vs Dark Shinryu Deputy: Shares the exact same Amaterasu + Senhime preset as Chief Boss so you never waste seconds swapping teams.",
                            "zh": "针对暗神龙副将：与首领共用同一套千姬+天照预设，无需中途换阵即可拿满副将最高档奖励。",
                        },
                        "team": team_amaterasu_4realm_classic(bvid="BV1TaRdB3Ekd", author="快乐陈小包"),
                    },
                ],
            },
            {
                "mode_key": "elite",
                "rift_rank": "elite",
                "node_count": 6,
                "quota_badge": {"vi": "6 / 6 Lượt", "en": "6 / 6 Chances", "zh": "6 / 6 次挑战"},
                "hp_badge": {"vi": "Máu: 33.6M (6 Quái)", "en": "HP: 33.6M (6 Foes)", "zh": "血量：3360万（6怪）"},
                "badge": {"vi": "TẦNG DƯỚI • 6 QUÁI TINH ANH", "en": "BASE TIER • 6 ELITE NODES", "zh": "地图底层 · 6只精英"},
                "title": {
                    "vi": "Quái Tinh Anh Ám Thần Long (6 Nút Dưới Bản Đồ)",
                    "en": "Dark Shinryu Elites (6 Base-Map Nodes)",
                    "zh": "暗神龙精英（底层 6 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 6 lượt đánh • Máu mỏng bốc hơi sau 15 giây, bắt buộc dùng Đội AoE Tốc Chiến cướp điểm nhanh!",
                    "en": "Max 6 attempts • Melts in 15s in active Guilds—use 13s–18s AoE Blitz presets to grab full score!",
                    "zh": "限挑战6次 · 活跃寮15秒内即被秒光，务必切换13～18秒双输出速刷队抢分！",
                },
                "stages": [
                    {
                        "stage_key": "dragon_elite_suzuka",
                        "floor_badge": {"vi": "Đội 1: Tốc Chiến 13s (Linh Lộc SP + Thiên Chiếu)", "en": "Team 1: 13s AoE Blitz (SP Suzuka + Amaterasu)", "zh": "一队：13秒极速抢伤（SP铃鹿+天照）"},
                        "time_badge": {"vi": "13s–16s • 6M–12M", "en": "13s–16s • 6M–12M", "zh": "13～16秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Thần Long: Cả Linh Lộc SP lẫn Thiên Chiếu đều rút Nguyện Lực của Nhân Phiên Huy Dạ Cơ để xả Hải Nguyệt ngay lượt 1, không hề bị ảnh hưởng bởi trừ trần Quỷ Hỏa.",
                            "en": "Vs Dark Shinryu Elites: Both SP Suzuka and Amaterasu draw from Inaba Kaguya's Wish Power on Turn 1, completely bypassing the reduced Orb cap.",
                            "zh": "针对暗神龙精英：SP铃鹿与天照开局消耗因幡愿力施放海月大招，13秒清场完全无视减火机制。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                    {
                        "stage_key": "dragon_elite_susanoo",
                        "floor_badge": {"vi": "Đội 2: Song Thần 18s (Thiên Chiếu + Tu Tá)", "en": "Team 2: 18s Divine Duo (Amaterasu + Susanoo)", "zh": "二队：18秒双神点杀（天照+须佐）"},
                        "time_badge": {"vi": "18s • ~12M Sát Thương", "en": "18s • ~12M Burst", "zh": "18秒 · 1200万满档"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Thần Long: Thiên Chiếu quét bay 5 quái nhỏ trong 1 chiêu rồi Tu Tá Chi Nam giật 6 tia sét dứt điểm chủ quái Tinh Anh.",
                            "en": "Vs Dark Shinryu Elites: Amaterasu wipes the 5 side minions so Susanoo funnels all 6 lightning strikes into the Elite leader.",
                            "zh": "针对暗神龙精英：天照一轮清光5只小怪，须佐之男六段天威精准斩杀精英主怪。",
                        },
                        "team": team_susanoo_amaterasu_elite_18s(),
                    },
                ],
            },
        ],
    },
    # 2. DARK HAKUZOSU FOX REALM (暗白藏主区域 — Ngự Linh Thần Nhạc)
    {
        "key": "fox",
        "order": 2,
        "kind": "realm",
        "totem_owner": {"vi": "Ngự Linh Thần Nhạc", "en": "Kagura's Dark Totem", "zh": "神乐暗御灵"},
        "boss_cn": "",
        "boss_heroid": 0,
        "boss_avatar": "/assets/rift/rift_dark_fox.jpg",
        "est_time": {"vi": "Giảm Đòn Đầu", "en": "1st-Hit Shield", "zh": "首段伤害衰减"},
        "short_name": {"vi": "Ám Bạch Tạng Chủ", "en": "Dark Hakuzosu", "zh": "暗白藏主"},
        "title": {
            "vi": "Vùng Ám Bạch Tạng Chủ — Sơ Đồ Đánh Thủ Lĩnh • Phó Tướng • Tinh Anh (Global)",
            "en": "Dark Hakuzosu Realm — Chief Boss • Deputy • Elite Map Lineups (Global)",
            "zh": "暗白藏主区域 — 首领 · 副将 · 精英实战对应阵容图（国际服）",
        },
        "desc": {
            "vi": "Vùng phong ấn Ngự Linh Ám Bạch Tạng Chủ (Cửu Vĩ Hồ) giảm mạnh sát thương của đòn đánh đầu tiên nhưng khuếch đại các nhịp liên kích kế tiếp. Bấm chọn đúng nút Thủ Lĩnh, Phó Tướng hoặc Tinh Anh bên dưới để lấy đội đa đoạn & nổ ấn gián tiếp khắc chế chuẩn.",
            "en": "The Dark Hakuzosu fox totem realm heavily mitigates the first hit of any attack while amplifying subsequent multi-hits. Tap Chief Boss, Deputy, or Elite on the in-game map below for the optimal multi-hit & indirect-burst counter teams.",
            "zh": "暗白藏主领地具有“首段减伤、后续多段递增”的机制。点击下方三层地图中的首领、副将或精英节点，即可切换对应的多段连击与间伤爆破阵容。",
        },
        "gimmick_tag": {"vi": "Cơ Chế: Giảm Đòn Đầu • Tăng Đòn Sau", "en": "Gimmick: 1st-Hit Dampen • Multi-Hit Boost", "zh": "领地机制：首段减伤 · 多段递增"},
        "search_aliases": "vung bach ho am bach tang chu ho ly dark fox hakuzosu rift giam sat thuong don dau ngu linh than nhac",
        "rules": [
            {
                "vi": "Cấm kỵ tướng đánh đơn đoạn 1 hit: Đòn 1 hit sẽ bị hộ thuẫn Bạch Hồ nuốt mất phần lớn sát thương; luôn dùng tướng đa đoạn (Cát Diệp, Thiên Chiếu, Linh Lộc SP, Tẫn Thiên).",
                "en": "Never bring 1-hit single-strike carries: First-hit dampening absorbs single nukes; always bring multi-hit carries (Kuzunoha, Amaterasu, SP Suzuka, SP Tamamo).",
                "zh": "严禁单段核爆输出：单段伤害会被白藏主首段减伤吞没，务必选用葛叶、天照、SP铃鹿、烬玉等多段主C。",
            },
            {
                "vi": "Kẹp bộ 2 món Thổ Tri Thù cho chủ lực đa đoạn: Các nhịp liên kích phía sau vừa được vùng Bạch Hồ tăng sát thương vừa dồn độc nổ Thổ Tri Thù cực lớn.",
                "en": "Pair 2-piece Tsuchigumo on multi-hit carries: Amplified follow-up hits record massive Tsuchigumo poison detonations.",
                "zh": "多段主C标配土蜘蛛两件套：吃满后续段数增伤的同时叠出巨额土蜘蛛毒伤。",
            },
            {
                "vi": "Vũ khí bí mật diệt Thủ Lĩnh Bạch Hồ: Hệ Không Tướng Diện Linh Khí + Thực Linh + Tiểu Tụ Chi Thủ tính sát thương gián tiếp trễ nên bỏ qua hoàn toàn lớp giảm thương đòn đầu.",
                "en": "Secret weapon vs Dark Hakuzosu Chief: Void Menreiki + Shokurei + Kosode no Te delayed indirect explosions completely bypass first-hit mitigation.",
                "zh": "白藏主首领特攻秘籍：空面+食灵+小袖延迟结算的巨额间伤完全无视首段减伤。",
            },
        ],
        "modes": [
            {
                "mode_key": "chief",
                "rift_rank": "chief",
                "node_count": 1,
                "quota_badge": {"vi": "2 / 2 Lượt", "en": "2 / 2 Chances", "zh": "2 / 2 次挑战"},
                "hp_badge": {"vi": "Máu: 134.4M (+2 Hộ Vệ)", "en": "HP: 134.4M (+2 Guards)", "zh": "血量：1.344亿（含2护卫）"},
                "badge": {"vi": "ĐỈNH BẢN ĐỒ • 1 THỦ LĨNH", "en": "MAP APEX • 1 CHIEF BOSS", "zh": "地图顶层 · 1只首领"},
                "title": {
                    "vi": "Thủ Lĩnh: Ám Bạch Tạng Chủ (Trùm Cuối Vùng)",
                    "en": "Chief Boss: Dark Hakuzosu (Apex Boss)",
                    "zh": "首领：暗白藏主（顶层主怪）",
                },
                "subtitle": {
                    "vi": "Tối đa 2 lượt đánh • Dùng đội đa đoạn Thổ Tri Thù hoặc Búp Bê Nổ Ấn 0% Crit xuyên giáp 100M–170M",
                    "en": "Max 2 attempts • Use multi-hit Tsuchigumo or 0%-CRIT Indirect Feast teams for 100M–170M",
                    "zh": "限挑战2次 · 多段土蜘蛛或零暴空面间伤套娃流轻松打出1亿～1.7亿",
                },
                "stages": [
                    {
                        "stage_key": "fox_chief_kuzunoha",
                        "floor_badge": {"vi": "Đội 1: Kỷ Lục Đa Đoạn (Cát Diệp + Thổ Tri Thù)", "en": "Team 1: Multi-Hit Record (Kuzunoha + Tsuchigumo)", "zh": "一队：多段纪录（海月土蜘蛛葛叶）"},
                        "time_badge": {"vi": "120M–170M • Tự Động", "en": "120M–170M • Full Auto", "zh": "1.2亿～1.7亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Bạch Tạng Chủ: Chuỗi hồ hỏa nhiều đoạn của Cát Diệp tận dụng tối đa cơ chế tăng sát thương nhịp sau của Bạch Hồ, treo Tự Động 100% không cần bấm tay.",
                            "en": "Vs Dark Hakuzosu Chief: Kuzunoha's multi-hit foxfire flurries exploit follow-up hit amplification on 100% hands-free Auto.",
                            "zh": "针对暗白藏主首领：葛叶高频多段狐火吃满后续段数增伤，全程自动挂机即可冲击最高伤害。",
                        },
                        "team": team_kuzunoha_solo_carry(
                            bvid="BV16kADzqEbZ",
                            author="真的亏麻了_",
                            code="|TA|0d83ad5f68548b56e37fd18ab997ac64",
                        ),
                    },
                    {
                        "stage_key": "fox_chief_menreiki",
                        "floor_badge": {"vi": "Đội 2: Nổ Ấn 0% Crit (Không Tướng Diện + Tiểu Tụ)", "en": "Team 2: 0% CRIT Indirect Nuke (SP Menreiki + Kosode)", "zh": "二队：零暴套娃（空面+食灵+小袖）"},
                        "time_badge": {"vi": "100M+ / 2p50s • Không Cần Tướng 2026", "en": "100M+ / 2m50s • No 2026 Units", "zh": "1亿+ / 2分50秒 · 免新卡"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Bạch Tạng Chủ: Bấm dấu đỏ vào Thủ Lĩnh Bạch Hồ đầu trận để Tiểu Tụ Chi Thủ nối kim chỉ và Đế Thích Thiên cắm Kim Liên nổ bay hơn 100M máu.",
                            "en": "Vs Dark Hakuzosu Chief: Red-mark the Fox Boss at start so Kosode no Te's thread and Taishakuten's Lotus detonate 100M+ indirect damage.",
                            "zh": "针对暗白藏主首领：开局红标白藏主主怪，小袖连线传导空面与食灵间伤稳破1亿。",
                        },
                        "team": team_sp_menreiki_indirect_boss(
                            bvid="BV1Vb4y1u7CP",
                            author="小野GC",
                            code="|TA|234ba200048667b3437c2e4711927ca6",
                            use_kosode=True,
                        ),
                    },
                    {
                        "stage_key": "fox_chief_sptamamo",
                        "floor_badge": {"vi": "Đội 3: Cựu Binh 9 Đoạn (Tẫn Thiên Ngọc Tảo Tiền)", "en": "Team 3: 9-Hit Veteran (SP Tamamonomae)", "zh": "三队：九段亲民（烬天玉藻前）"},
                        "time_badge": {"vi": "75M–100M • Dễ Lắp Ngự", "en": "75M–100M • Accessible", "zh": "7500万～1亿 · 亲民易凑"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Bạch Tạng Chủ: 9 nhịp quẹt lửa liên tiếp của Tẫn Thiên chỉ mất đúng nhịp 1 phá khiên, 8 nhịp sau ăn trọn khuếch đại sát thương.",
                            "en": "Vs Dark Hakuzosu Chief: SP Tamamonomae's 9-hit barrage sacrifices only hit 1 to the dampener while hits 2–9 deal boosted damage.",
                            "zh": "针对暗白藏主首领：烬天玉藻前九段焚天仅第一段受减伤，后八段全部吃满白藏主递增加成。",
                        },
                        "team": team_sp_tamamo_veteran(),
                    },
                ],
            },
            {
                "mode_key": "deputy",
                "rift_rank": "deputy",
                "node_count": 2,
                "quota_badge": {"vi": "4 / 4 Lượt", "en": "4 / 4 Chances", "zh": "4 / 4 次挑战"},
                "hp_badge": {"vi": "Máu: 67.2M / Con", "en": "HP: 67.2M Each", "zh": "血量：6720万 / 只"},
                "badge": {"vi": "TẦNG GIỮA • 2 PHÓ TƯỚNG", "en": "MID TIER • 2 DEPUTIES", "zh": "地图中层 · 2只副将"},
                "title": {
                    "vi": "Phó Tướng Ám Bạch Tạng Chủ (2 Nút Giữa Bản Đồ)",
                    "en": "Dark Hakuzosu Deputies (2 Mid-Map Nodes)",
                    "zh": "暗白藏主副将（中层 2 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 4 lượt đánh • Cần chủ lực đa đoạn vừa quét nhanh quái hộ tống vừa xuyên giáp Phó Tướng",
                    "en": "Max 4 attempts • Multi-hit AoE + single-target transition melts both escort adds and the Deputy",
                    "zh": "限挑战4次 · 推荐多段群攻兼单体追击阵容，快速清空随从并击破副将",
                },
                "stages": [
                    {
                        "stage_key": "fox_deputy_masakado",
                        "floor_badge": {"vi": "Đội 1: Dồn Sát Thương Nhanh Hội Đông (Bình Tướng Môn)", "en": "Team 1: Fast Guild Burst (Masakado)", "zh": "一队：顺位寮快攻（隐念平将门）"},
                        "time_badge": {"vi": "85M–135M • Tự Động", "en": "85M–135M • Full Auto", "zh": "8500万～1.35亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Bạch Tạng Chủ: Kiếm khí đa tầng kèm Thổ Tri Thù của Bình Tướng Môn cướp sát thương cực nhanh trước khi đồng đội đánh sập Phó Tướng.",
                            "en": "Vs Dark Hakuzosu Deputy: Masakado's multi-layered sword waves + Tsuchigumo secure top damage brackets in fast-clearing Guilds.",
                            "zh": "针对暗白藏主副将：平将门多段剑气配合土蜘蛛出伤极快，大寮抢副将高档位首选。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                    {
                        "stage_key": "fox_deputy_amaterasu",
                        "floor_badge": {"vi": "Đội 2: Quốc Dân 4 Đoạn (Thiên Chiếu Hải Nguyệt)", "en": "Team 2: 4-Hit Global Staple (Sea Moon Amaterasu)", "zh": "二队：四段国民流（海月天照）"},
                        "time_badge": {"vi": "75M–110M • Tự Động", "en": "75M–110M • Full Auto", "zh": "7500万～1.1亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Bạch Tạng Chủ: 4 nhịp đại chiêu + nhịp nhại Thần Quang của Thiên Chiếu phá hoàn toàn lớp giảm đòn đầu của Phó Tướng Bạch Hồ.",
                            "en": "Vs Dark Hakuzosu Deputy: Amaterasu's 4-hit divine nuke + replicated follow-up shreds right through the Fox Deputy's first-hit shield.",
                            "zh": "针对暗白藏主副将：天照四段神光加复制追击完美契合多段增伤机制，稳定挂机拿满奖励。",
                        },
                        "team": team_amaterasu_4realm_classic(),
                    },
                ],
            },
            {
                "mode_key": "elite",
                "rift_rank": "elite",
                "node_count": 6,
                "quota_badge": {"vi": "6 / 6 Lượt", "en": "6 / 6 Chances", "zh": "6 / 6 次挑战"},
                "hp_badge": {"vi": "Máu: 33.6M (6 Quái)", "en": "HP: 33.6M (6 Foes)", "zh": "血量：3360万（6怪）"},
                "badge": {"vi": "TẦNG DƯỚI • 6 QUÁI TINH ANH", "en": "BASE TIER • 6 ELITE NODES", "zh": "地图底层 · 6只精英"},
                "title": {
                    "vi": "Quái Tinh Anh Ám Bạch Tạng Chủ (6 Nút Dưới Bản Đồ)",
                    "en": "Dark Hakuzosu Elites (6 Base-Map Nodes)",
                    "zh": "暗白藏主精英（底层 6 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 6 lượt đánh • Dùng mưa tên đa đoạn phá lớp giảm thương đòn đầu ngay ở giây đầu tiên!",
                    "en": "Max 6 attempts • Multi-hit AoE volleys strip 1st-hit mitigation on hit 1 and wipe the wave in 13s!",
                    "zh": "限挑战6次 · 用高频多段群攻第一段破盾、后续段数瞬间清场！",
                },
                "stages": [
                    {
                        "stage_key": "fox_elite_suzuka",
                        "floor_badge": {"vi": "Đội 1: Mưa Tiễn Đa Đoạn 13s (Linh Lộc SP + Thiên Chiếu)", "en": "Team 1: 13s Multi-Hit Volley (SP Suzuka + Amaterasu)", "zh": "一队：13秒多段箭雨（SP铃鹿+天照）"},
                        "time_badge": {"vi": "13s–18s • 6M–12M", "en": "13s–18s • 6M–12M", "zh": "13～18秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Bạch Tạng Chủ: Mưa tên đa đoạn của Long Ngâm Linh Lộc phá nát lớp giảm thương đòn đầu ngay lập tức, mở đường cho Thiên Chiếu quét bay cả 6 quái.",
                            "en": "Vs Dark Hakuzosu Elites: Dragonchant Suzuka's multi-hit volley strips the 1st-hit shield immediately so Amaterasu vaporizes all 6 foes.",
                            "zh": "针对暗白藏主精英：龙吟铃鹿首段破盾、后续多段与天照追击吃满增伤，13秒极速收割。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                    {
                        "stage_key": "fox_elite_susanoo",
                        "floor_badge": {"vi": "Đội 2: 6 Tia Thiên Uy 18s (Thiên Chiếu + Tu Tá)", "en": "Team 2: 18s 6-Bolt Finisher (Amaterasu + Susanoo)", "zh": "二队：18秒六段天威（天照+须佐）"},
                        "time_badge": {"vi": "18s • ~12M Sát Thương", "en": "18s • ~12M Burst", "zh": "18秒 · 1200万满档"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Bạch Tạng Chủ: Thiên Chiếu 4 đoạn dọn sạch 5 quái phụ, sau đó 6 tia sét liên tiếp của Tu Tá Chi Nam được nhân sát thương cực mạnh lên chủ quái.",
                            "en": "Vs Dark Hakuzosu Elites: Amaterasu's 4-hit AoE clears side mobs, then Susanoo's 6-bolt chain ramps hard into the Elite leader.",
                            "zh": "针对暗白藏主精英：天照四段清杂后，须佐之男六段天威吃满白藏主多段增伤瞬间秒杀主怪。",
                        },
                        "team": team_susanoo_amaterasu_elite_18s(),
                    },
                ],
            },
        ],
    },
    # 3. DARK KUROHYO PANTHER / LEOPARD REALM (暗黑豹区域 — Ngự Linh Bác Nhã)
    {
        "key": "leopard",
        "order": 3,
        "kind": "realm",
        "totem_owner": {"vi": "Ngự Linh Bác Nhã", "en": "Hiromasa's Dark Totem", "zh": "博雅暗御灵"},
        "boss_cn": "",
        "boss_heroid": 0,
        "boss_avatar": "/assets/rift/rift_dark_leopard.jpg",
        "est_time": {"vi": "Phản Kích & Băng", "en": "Counter & Freeze", "zh": "黑豹反击 · 冰冻"},
        "short_name": {"vi": "Ám Hắc Báo", "en": "Dark Panther", "zh": "暗黑豹"},
        "title": {
            "vi": "Vùng Ám Hắc Báo — Sơ Đồ Đánh Thủ Lĩnh • Phó Tướng • Tinh Anh (Global)",
            "en": "Dark Panther Realm — Chief Boss • Deputy • Elite Map Lineups (Global)",
            "zh": "暗黑豹区域 — 首领 · 副将 · 精英实战对应阵容图（国际服）",
        },
        "desc": {
            "vi": "Vùng phong ấn Ngự Linh Ám Hắc Báo liên tục kích hoạt Hắc Báo nhảy ra phản kích sau lượt của ta, đồng thời quái Phó Tướng/Tinh Anh có chiêu đóng băng ngược làm mất rất nhiều thời gian. Bấm chọn từng nút Thủ Lĩnh, Phó Tướng, Tinh Anh bên dưới để lấy đội đóng băng khóa phản kích chuẩn nhất.",
            "en": "The Dark Panther totem realm triggers relentless counterattacks after your turns while Deputies and Elites cast freezing crowd control. Tap Chief Boss, Deputy, or Elite on the map below for freeze-lock and Shinkirou-shielded counter teams.",
            "zh": "暗黑豹领地会在我方行动后频繁触发黑豹反击，且副将与精英带有冰冻反控。点击下方三层地图节点，即可查看先手控死小怪、杜绝反击耗时的专属阵容。",
        },
        "gimmick_tag": {"vi": "Cơ Chế: Hắc Báo Nhảy Phản Kích & Đóng Băng", "en": "Gimmick: Panther Counters & Enemy Freeze", "zh": "领地机制：高频反击 · 敌方冰冻"},
        "search_aliases": "vung hac bao am hac bao bao den dark leopard panther kurohyo phan kich ngu linh bac nha",
        "rules": [
            {
                "vi": "Khống chế tốc > 190 đi trước quái 135 tốc: Thanh Cơ Tuyết U Hồn hoặc Y Tà Na Mỹ Nguyên Hưng Tự tốc > 190 sẽ khóa cứng toàn bộ quái phụ để chúng đứng im 0 phản kích.",
                "en": "Outspeed 135-SPD adds with >190 SPD CC: Snow Spirit Kiyohime or Bell-Haunt Izanami (>190 SPD) immobilizes minions so zero counter animations trigger.",
                "zh": "190+速先手控死135速小怪：雪幽魂清姬或元兴寺那美先手冰冻/石化随从，彻底消除反击动画耗时。",
            },
            {
                "vi": "Cảnh báo riêng khi đánh Phó Tướng Hắc Báo: Phó Tướng Hắc Báo tung khống chế rất dày — tránh mang đội Không Tướng Diện Linh Khí không có khiên vào nút Phó Tướng này!",
                "en": "Dark Panther Deputy warning: Deputies here pack heavy Freeze/CC—avoid unshielded SP Menreiki teams on Deputy nodes; use Yuki Gozen or Shinkirou-shielded Izanami teams!",
                "zh": "暗黑豹副将避坑：副将控制极多，切勿用无护盾空面队硬打副将，优先选用雪御前冰封流或带蜃气楼的那美全自动队！",
            },
            {
                "vi": "Đeo bộ 2 món Thận Khí Lâu cho hỗ trợ cấp lửa (Thần Vô Nguyệt): Chặn đứng nhịp đóng băng bất ngờ từ Thủ Lĩnh Ám Hắc Báo, giữ mạch Auto 100% mượt mà.",
                "en": "Equip 2-piece Shinkirou on your Orb support (Kannazuki): Blocks stray Freeze/Stun procs from Dark Panther so Full Auto never stalls.",
                "zh": "供火辅助携带蜃气楼两件套：免疫暗黑豹偶发的冰冻控制，保障全自动循环零翻车。",
            },
        ],
        "modes": [
            {
                "mode_key": "chief",
                "rift_rank": "chief",
                "node_count": 1,
                "quota_badge": {"vi": "2 / 2 Lượt", "en": "2 / 2 Chances", "zh": "2 / 2 次挑战"},
                "hp_badge": {"vi": "Máu: 134.4M (+2 Hộ Vệ)", "en": "HP: 134.4M (+2 Guards)", "zh": "血量：1.344亿（含2护卫）"},
                "badge": {"vi": "ĐỈNH BẢN ĐỒ • 1 THỦ LĨNH", "en": "MAP APEX • 1 CHIEF BOSS", "zh": "地图顶层 · 1只首领"},
                "title": {
                    "vi": "Thủ Lĩnh: Ám Hắc Báo (Trùm Cuối Vùng)",
                    "en": "Chief Boss: Dark Panther (Apex Boss)",
                    "zh": "首领：暗黑豹（顶层主怪）",
                },
                "subtitle": {
                    "vi": "Tối đa 2 lượt đánh • Khóa cứng 2 hộ vệ bằng Băng / Nguyên Hưng Tự và bọc Thận Khí Lâu chống ngắt nhịp",
                    "en": "Max 2 attempts • Freeze/petrify side guards to stop counter animations while shielding supports with Shinkirou",
                    "zh": "限挑战2次 · 冰封或控住护卫防反击拖时间，辅助配蜃气楼稳打8000万～1.4亿",
                },
                "stages": [
                    {
                        "stage_key": "leopard_chief_masakado",
                        "floor_badge": {"vi": "Đội 1: Tự Động Đỉnh Cao (Bình Tướng Môn + Thận Khí Lâu)", "en": "Team 1: Top Auto (Masakado + Shinkirou)", "zh": "一队：顶配全自动（平将门+蜃气楼）"},
                        "time_badge": {"vi": "90M–140M • Tự Động", "en": "90M–140M • Full Auto", "zh": "9000万～1.4亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Hắc Báo: Y Tà Na Mỹ (>200 tốc) hóa đá quái hộ vệ, Thần Vô Nguyệt bọc Thận Khí Lâu miễn khống chế, Bình Tướng Môn chém bay cả bàn cực gọn.",
                            "en": "Vs Dark Panther Chief: Izanami (>200 SPD) locks down guards, Shinkirou shields Kannazuki from CC, and Masakado cleaves 90M–140M effortlessly.",
                            "zh": "针对暗黑豹首领：高速那美控死护卫，神无月蜃气楼免控，平将门全程挂机轰出过亿伤害。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                    {
                        "stage_key": "leopard_chief_yuki",
                        "floor_badge": {"vi": "Đội 2: Khắc Tinh Đóng Băng 100s (Tuyết Ngự Tiền + Thanh Cơ)", "en": "Team 2: 100s Freeze Counter (Yuki Gozen + Kiyohime)", "zh": "二队：100秒冰封特攻（雪御前+清姬）"},
                        "time_badge": {"vi": "80M / 100s • 0 Phản Kích", "en": "80M / 100s • Zero Counters", "zh": "100秒8000万 · 零反击"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Hắc Báo: Thanh Cơ Tuyết U Hồn đóng băng cứng quái kèm trừ Giáp về 0; Sửu Thời cắm Rối rơm lên Thủ Lĩnh giúp Tuyết Ngự Tiền chém bốc hơi 80M chỉ trong 100 giây.",
                            "en": "Vs Dark Panther Chief: Snow Spirit Kiyohime freezes guards + strips Boss DEF to 0 while Yuki Gozen cleaves the Straw Doll for 80M in 100s.",
                            "zh": "针对暗黑豹首领：清姬冰冻全场零反击并扒光防御，红标丑女草人让雪御前100秒极速斩出8000万。",
                        },
                        "team": team_yuki_gozen_freeze_burst(),
                    },
                    {
                        "stage_key": "leopard_chief_amaterasu",
                        "floor_badge": {"vi": "Đội 3: Quốc Dân Global (Thiên Chiếu + Y Tà Na Mỹ)", "en": "Team 3: Global Staple (Amaterasu + Izanami)", "zh": "三队：国民稳健流（天照+那美）"},
                        "time_badge": {"vi": "75M–110M • Tự Động", "en": "75M–110M • Full Auto", "zh": "7500万～1.1亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Hắc Báo: Y Tà Na Mỹ tốc > 192 khống chế hộ vệ ngay lượt đầu, Thiên Chiếu quét sạch hộ vệ trong 1–2 nhịp để dồn toàn lực vào Hắc Báo.",
                            "en": "Vs Dark Panther Chief: Izanami (>192 SPD) locks guards on Turn 1 while Amaterasu deletes them in 1–2 sweeps to isolate the Boss.",
                            "zh": "针对暗黑豹首领：192+速那美开局控住护卫，天照两轮清光随从后专注单点暗黑豹主怪。",
                        },
                        "team": team_amaterasu_4realm_classic(bvid="BV1uhzSBXEtH", author="yys雪子"),
                    },
                ],
            },
            {
                "mode_key": "deputy",
                "rift_rank": "deputy",
                "node_count": 2,
                "quota_badge": {"vi": "4 / 4 Lượt", "en": "4 / 4 Chances", "zh": "4 / 4 次挑战"},
                "hp_badge": {"vi": "Máu: 67.2M / Con", "en": "HP: 67.2M Each", "zh": "血量：6720万 / 只"},
                "badge": {"vi": "TẦNG GIỮA • 2 PHÓ TƯỚNG", "en": "MID TIER • 2 DEPUTIES", "zh": "地图中层 · 2只副将"},
                "title": {
                    "vi": "Phó Tướng Ám Hắc Báo (2 Nút Giữa Bản Đồ)",
                    "en": "Dark Panther Deputies (2 Mid-Map Nodes)",
                    "zh": "暗黑豹副将（中层 2 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 4 lượt đánh • Quái Phó Tướng Hắc Báo có đóng băng ngược rất rát, BẮT BUỘC đi khống chế >190 tốc!",
                    "en": "Max 4 attempts • Panther Deputies cast heavy Freeze CC—ALWAYS bring >190 SPD crowd control!",
                    "zh": "限挑战4次 · 黑豹副将带强力冰冻反控，务必携带190+速先手控场阵容！",
                },
                "stages": [
                    {
                        "stage_key": "leopard_deputy_yuki",
                        "floor_badge": {"vi": "Đội 1: Đóng Băng Ngược Tuyệt Đối (Tuyết Ngự Tiền)", "en": "Team 1: Total Freeze Counter (Yuki Gozen)", "zh": "一队：以冰制冰（雪御前+清姬）"},
                        "time_badge": {"vi": "67.2M / ~75s • 0 Phản Kích", "en": "67.2M / ~75s • Zero Counters", "zh": "75秒单吃满血副将"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Hắc Báo: Thanh Cơ (>195 tốc) đóng băng cứng cả bầy quái Tuyết Đồng Tử / Nhập Liễm Sư trước khi chúng kịp đóng băng phe ta!",
                            "en": "Vs Dark Panther Deputy: Kiyohime (>195 SPD) freezes enemy Yuki Doji / Okuribito escorts solid before they can ever freeze your team!",
                            "zh": "针对暗黑豹副将：195+速清姬抢先冻住敌方雪童子/入殓师随从，零反击速杀副将。",
                        },
                        "team": team_yuki_gozen_freeze_burst(),
                    },
                    {
                        "stage_key": "leopard_deputy_amaterasu",
                        "floor_badge": {"vi": "Đội 2: Tự Động Quốc Dân (Y Tà Na Mỹ + Thiên Chiếu)", "en": "Team 2: Full-Auto Staple (Izanami + Amaterasu)", "zh": "二队：国民全自动（高速那美+天照）"},
                        "time_badge": {"vi": "67.2M+ • Tự Động 100%", "en": "67.2M+ • 100% Full Auto", "zh": "全自动稳吃副将"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Hắc Báo: Treo Tự Động 100% không cần thao tác cắm Rối rơm, Y Tà Na Mỹ khóa quái phụ để Thiên Chiếu dọn gọn.",
                            "en": "Vs Dark Panther Deputy: 100% hands-free Auto without manual Straw Doll targeting—Izanami locks adds while Amaterasu sweeps.",
                            "zh": "针对暗黑豹副将：免红标草人纯自动挂机，高速元兴寺那美控住随从由天照快速清场。",
                        },
                        "team": team_amaterasu_4realm_classic(bvid="BV1uhzSBXEtH", author="yys雪子"),
                    },
                ],
            },
            {
                "mode_key": "elite",
                "rift_rank": "elite",
                "node_count": 6,
                "quota_badge": {"vi": "6 / 6 Lượt", "en": "6 / 6 Chances", "zh": "6 / 6 次挑战"},
                "hp_badge": {"vi": "Máu: 33.6M (6 Quái)", "en": "HP: 33.6M (6 Foes)", "zh": "血量：3360万（6怪）"},
                "badge": {"vi": "TẦNG DƯỚI • 6 QUÁI TINH ANH", "en": "BASE TIER • 6 ELITE NODES", "zh": "地图底层 · 6只精英"},
                "title": {
                    "vi": "Quái Tinh Anh Ám Hắc Báo (6 Nút Dưới Bản Đồ)",
                    "en": "Dark Panther Elites (6 Base-Map Nodes)",
                    "zh": "暗黑豹精英（底层 6 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 6 lượt đánh • Dứt điểm gọn trong 13–18 giây lượt 1 để Hắc Báo không kịp nhảy ra phản kích!",
                    "en": "Max 6 attempts • Wipe in 13–18s on Turn 1 so Dark Panther never gets a chance to counterattack!",
                    "zh": "限挑战6次 · 开局13～18秒一轮秒杀控死，不给黑豹任何反击拖时间的机会！",
                },
                "stages": [
                    {
                        "stage_key": "leopard_elite_suzuka",
                        "floor_badge": {"vi": "Đội 1: Quét Bàn 13s (Y Tà Na Mỹ >135 + Linh Lộc SP + Thiên Chiếu)", "en": "Team 1: 13s Wipe (Izanami >135 + SP Suzuka + Amaterasu)", "zh": "一队：13秒秒清（那美+SP铃鹿+天照）"},
                        "time_badge": {"vi": "13s–16s • 6M–12M", "en": "13s–16s • 6M–12M", "zh": "13～16秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Hắc Báo: Y Tà Na Mỹ tốc > 135 đi trước quái Khiêu Khiêu Ca Ca khống chế cả sân, Linh Lộc SP + Thiên Chiếu quét bốc hơi trong 13 giây.",
                            "en": "Vs Dark Panther Elites: Izanami (>135 SPD) outspeeds Elite adds for AoE CC, then SP Suzuka + Amaterasu wipe the wave in 13s.",
                            "zh": "针对暗黑豹精英：伊邪那美快过135速精英小怪先手控场，SP铃鹿+天照13秒暴力清场。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                    {
                        "stage_key": "leopard_elite_yuki",
                        "floor_badge": {"vi": "Đội 2: Phá Băng 18s • 13M Điểm (Tuyết Ngự Tiền + Thanh Cơ)", "en": "Team 2: 18s 13M Ice Shatter (Yuki Gozen + Kiyohime)", "zh": "二队：18秒1300万破冰（雪御前+清姬）"},
                        "time_badge": {"vi": "18s • 13M Sát Thương", "en": "18s • 13M Burst", "zh": "18秒 · 1300万高伤"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Hắc Báo: Dùng chung luôn đội Tuyết Ngự Tiền của Thủ Lĩnh/Phó Tướng — vào trận 18 giây chém nổ băng 13M sát thương siêu nhàn!",
                            "en": "Vs Dark Panther Elites: Uses the exact same Yuki Gozen preset as Chief/Deputy—shatters frozen Elites for 13M in just 18 seconds!",
                            "zh": "针对暗黑豹精英：与首领/副将同用一套雪御前预设，18秒破冰轰出1300万满额贡献！",
                        },
                        "team": team_yuki_gozen_freeze_burst(),
                    },
                ],
            },
        ],
    },
    # 4. DARK KUJAKU PEACOCK REALM (暗孔雀区域 — Ngự Linh Bát Bách Tỳ Khâu Ni)
    {
        "key": "peacock",
        "order": 4,
        "kind": "realm",
        "totem_owner": {"vi": "Ngự Linh Bát Bách", "en": "Yao Bikuni's Dark Totem", "zh": "八百比丘尼暗御灵"},
        "boss_cn": "",
        "boss_heroid": 0,
        "boss_avatar": "/assets/rift/rift_dark_peacock.jpg",
        "est_time": {"vi": "Xóa Buff Thường", "en": "Buff Dispel", "zh": "驱散常规增益"},
        "short_name": {"vi": "Ám Khổng Tước", "en": "Dark Peacock", "zh": "暗孔雀"},
        "title": {
            "vi": "Vùng Ám Khổng Tước — Sơ Đồ Đánh Thủ Lĩnh • Phó Tướng • Tinh Anh (Global)",
            "en": "Dark Peacock Realm — Chief Boss • Deputy • Elite Map Lineups (Global)",
            "zh": "暗孔雀区域 — 首领 · 副将 · 精英实战对应阵容图（国际服）",
        },
        "desc": {
            "vi": "Vùng phong ấn Ngự Linh Ám Khổng Tước liên tục xóa bỏ các Buff có lợi thông thường trên người thức thần phe ta. Bấm chọn đúng nút Thủ Lĩnh, Phó Tướng hoặc Tinh Anh bên dưới để dùng các đội hình tăng sát thương qua Kết Giới & Ấn Ký không thể bị xóa!",
            "en": "The Dark Peacock totem realm repeatedly dispels standard removable buffs from your allies. Tap Chief Boss, Deputy, or Elite on the in-game map below for teams built around unstrippable Realms, Imprints, and Passives!",
            "zh": "暗孔雀领地会频繁驱散我方常规增益Buff。点击下方三层地图中的首领、副将或精英节点，切换依托不可驱散结界与印记满额输出的克制阵容！",
        },
        "gimmick_tag": {"vi": "Cơ Chế: Xóa Buff Thường • Cần Kết Giới/Ấn", "en": "Gimmick: Dispels Buffs • Use Realms/Marks", "zh": "领地机制：驱散常规Buff · 结界免疫"},
        "search_aliases": "vung khong tuoc am khong tuoc dark peacock kujaku rift xoa buff ngu linh bat bach ty khau ni",
        "rules": [
            {
                "vi": "Chỉ dùng Kết Giới & Ấn Ký bất hoại: Kết giới Khổng Tước Vũ, Chùy Thiên Cơ, Nguyện Lực Nhân Phiên, núi Bất Kiến Nhạc và Phù Chú • Diệt gắn trên địch KHÔNG THỂ bị Khổng Tước xóa.",
                "en": "Rely on unstrippable Realms & enemy debuffs: Plumage Realm, Senhime's Conch, Inaba Wish Power, Fukengaku's aura, and Amulet: Death cannot be dispelled.",
                "zh": "依托不可驱散结界与敌方Debuff：孔雀结界、千姬锤、因幡愿力、不见岳山行及敌方身上的符咒·灭均免疫驱散。",
            },
            {
                "vi": "Mẹo đắp Khổng Tước Minh Vương chỉ cần 60% Chí Mạng: Mở Kết Giới tự cộng thêm tới +40% Chí Mạng, giúp bạn dồn thẳng lên 310%–330% ST Chí Mạng cực dễ.",
                "en": "Kujaku-Myoo 60% CRIT shortcut: Opening her Plumage Realm grants up to +40% CRIT, letting you stack 310%–330% CRIT DMG effortlessly.",
                "zh": "孔雀明王60%暴击省御魂秘籍：展开结界自带最高40%暴击提升，面板仅需60%暴击即可堆出310%+高爆伤。",
            },
            {
                "vi": "Cướp Tinh Anh Khổng Tước trong 13 giây: Đôi chủ lực Long Ngâm Linh Lộc + Thiên Chiếu nổ sát thương gốc trực diện ngay lượt đầu mà không cần chờ tích Buff.",
                "en": "13s Peacock Elite blitz: Dragonchant Suzuka + Amaterasu unloads raw turn-1 multiplier damage with zero removable buffs needed.",
                "zh": "13秒速抢孔雀精英：龙吟铃鹿+天照无需叠任何可驱散Buff，开局首轮直接倾泻满额爆发。",
            },
        ],
        "modes": [
            {
                "mode_key": "chief",
                "rift_rank": "chief",
                "node_count": 1,
                "quota_badge": {"vi": "2 / 2 Lượt", "en": "2 / 2 Chances", "zh": "2 / 2 次挑战"},
                "hp_badge": {"vi": "Máu: 134.4M (+2 Hộ Vệ)", "en": "HP: 134.4M (+2 Guards)", "zh": "血量：1.344亿（含2护卫）"},
                "badge": {"vi": "ĐỈNH BẢN ĐỒ • 1 THỦ LĨNH", "en": "MAP APEX • 1 CHIEF BOSS", "zh": "地图顶层 · 1只首领"},
                "title": {
                    "vi": "Thủ Lĩnh: Ám Khổng Tước (Trùm Cuối Vùng)",
                    "en": "Chief Boss: Dark Peacock (Apex Boss)",
                    "zh": "首领：暗孔雀（顶层主怪）",
                },
                "subtitle": {
                    "vi": "Tối đa 2 lượt đánh • Dùng Kết Giới Khổng Tước 60% Crit hoặc Ấn Kết Duyên Bình Tướng Môn miễn nhiễm xóa buff",
                    "en": "Max 2 attempts • Run 60%-CRIT Kujaku Plumage Realm or Masakado Bond marks immune to buff dispel",
                    "zh": "限挑战2次 · 采用60%暴击孔雀结界流或平将门不可驱散印记流稳定破亿",
                },
                "stages": [
                    {
                        "stage_key": "peacock_chief_masakado",
                        "floor_badge": {"vi": "Đội 1: Đỉnh Cao 2026 (Bình Tướng Môn Ấn Bất Hoại)", "en": "Team 1: 2026 Meta (Unstrippable Masakado)", "zh": "一队：2026顶配（平将门不可驱散流）"},
                        "time_badge": {"vi": "90M–135M • Tự Động", "en": "90M–135M • Full Auto", "zh": "9000万～1.35亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Khổng Tước: Ấn Kết Duyên của Duyên SP, Kết Giới Vân Gian Bất Kiến Nhạc và Phù Chú • Diệt đều không thể bị xóa, giữ trọn 100% sát thương cho Bình Tướng Môn.",
                            "en": "Vs Dark Peacock Chief: SP Enmusubi's Bond mark, Cloudpeak's Realm, and Seimei's Death debuff are all unstrippable, keeping Masakado at 100% power.",
                            "zh": "针对暗孔雀首领：SP缘结缘印记、云间不见岳结界与晴明灭均不可驱散，平将门全程满输出。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                    {
                        "stage_key": "peacock_chief_kujaku",
                        "floor_badge": {"vi": "Đội 2: Đặc Công Kết Giới 60% Crit (Khổng Tước Minh Vương)", "en": "Team 2: 60% CRIT Realm Counter (Kujaku-Myoo)", "zh": "二队：60%暴击特攻（孔雀明王+源赖光）"},
                        "time_badge": {"vi": "85M–115M • Dễ Đắp Ngự", "en": "85M–115M • Lenient Souls", "zh": "8500万～1.15亿 · 易成型"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Khổng Tước: Chỉ cần 60% Chí Mạng trên bảng ngự, Kết Giới Khổng Tước Vũ miễn nhiễm xóa buff và xả mưa lông vũ cực rát cùng Nguyên Lại Quang.",
                            "en": "Vs Dark Peacock Chief: Needs only 60% sheet CRIT; Kujaku-Myoo's unstrippable Plumage Realm + Yorimitsu melts both guards and the Boss.",
                            "zh": "针对暗孔雀首领：面板仅需60%暴击，不可驱散的孔雀结界配合源赖光多段翎羽横扫主怪。",
                        },
                        "team": team_kujaku_peacock_specialist(),
                    },
                    {
                        "stage_key": "peacock_chief_amaterasu",
                        "floor_badge": {"vi": "Đội 3: Quốc Dân Global (Thiên Chiếu + Thiên Cơ)", "en": "Team 3: Global Staple (Amaterasu + Senhime)", "zh": "三队：国民通用（天照+千姬）"},
                        "time_badge": {"vi": "75M–110M • Tự Động", "en": "75M–110M • Full Auto", "zh": "7500万～1.1亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Thủ Lĩnh Ám Khổng Tước: Chùy Thiên Cơ và Nguyện Lực Nhân Phiên thuộc cơ chế vật triệu hồi/ấn ký nên hoàn toàn không bị Ám Khổng Tước xóa mất.",
                            "en": "Vs Dark Peacock Chief: Senhime's summoned Conch and Inaba's Wish Power are unstrippable, giving Amaterasu rock-solid output.",
                            "zh": "针对暗孔雀首领：千姬召唤锤与因幡愿力均不会被驱散，天照稳定挂机拿满首领档位。",
                        },
                        "team": team_amaterasu_4realm_classic(),
                    },
                ],
            },
            {
                "mode_key": "deputy",
                "rift_rank": "deputy",
                "node_count": 2,
                "quota_badge": {"vi": "4 / 4 Lượt", "en": "4 / 4 Chances", "zh": "4 / 4 次挑战"},
                "hp_badge": {"vi": "Máu: 67.2M / Con", "en": "HP: 67.2M Each", "zh": "血量：6720万 / 只"},
                "badge": {"vi": "TẦNG GIỮA • 2 PHÓ TƯỚNG", "en": "MID TIER • 2 DEPUTIES", "zh": "地图中层 · 2只副将"},
                "title": {
                    "vi": "Phó Tướng Ám Khổng Tước (2 Nút Giữa Bản Đồ)",
                    "en": "Dark Peacock Deputies (2 Mid-Map Nodes)",
                    "zh": "暗孔雀副将（中层 2 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 4 lượt đánh • Quái phụ Phó Tướng bị Y Tà Na Mỹ khống chế sẽ kích hoạt +45% sát thương Minh Ốc / Nguyên Hưng Tự",
                    "en": "Max 4 attempts • Izanami immobilizes Deputy escorts to trigger +45% House Imp & Bell-Haunt damage",
                    "zh": "限挑战4次 · 伊邪那美控住副将随从可稳定触发鸣屋45%增伤与元兴寺易伤",
                },
                "stages": [
                    {
                        "stage_key": "peacock_deputy_kujaku",
                        "floor_badge": {"vi": "Đội 1: Đặc Công Minh Ốc 60% Crit (Khổng Tước Minh Vương)", "en": "Team 1: 60% CRIT House Imp (Kujaku-Myoo)", "zh": "一队：鸣屋特攻（60%暴击孔雀明王）"},
                        "time_badge": {"vi": "67.2M+ • Tự Động", "en": "67.2M+ • Full Auto", "zh": "轻松单吃副将 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Khổng Tước: Quái hộ tống bị Y Tà Na Mỹ khống chế ăn trọn +45% sát thương Minh Ốc từ mưa lông vũ Khổng Tước Minh Vương, bốc hơi ngay lập tức.",
                            "en": "Vs Dark Peacock Deputy: Controlled Deputy escorts take +45% House Imp feather damage from Kujaku-Myoo, melting the node cleanly.",
                            "zh": "针对暗孔雀副将：被那美控住的副将随从吃满孔雀明王鸣屋45%额外增伤，清场极快。",
                        },
                        "team": team_kujaku_peacock_specialist(),
                    },
                    {
                        "stage_key": "peacock_deputy_masakado",
                        "floor_badge": {"vi": "Đội 2: Hội Đông Dồn Nhanh (Bình Tướng Môn / Cát Diệp)", "en": "Team 2: Fast Guild Cleave (Masakado)", "zh": "二队：顺位寮快攻（隐念平将门）"},
                        "time_badge": {"vi": "85M–130M • Tự Động", "en": "85M–130M • Full Auto", "zh": "8500万～1.3亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh Phó Tướng Ám Khổng Tước: Dùng nguyên đội Bình Tướng Môn của Thủ Lĩnh lao thẳng vào Phó Tướng không cần đổi ngự hồn.",
                            "en": "Vs Dark Peacock Deputy: Enter directly with your Chief Boss Masakado preset—zero Soul or team swapping needed.",
                            "zh": "针对暗孔雀副将：直接沿用首领同款平将门预设进场抢伤，零换阵损耗。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                ],
            },
            {
                "mode_key": "elite",
                "rift_rank": "elite",
                "node_count": 6,
                "quota_badge": {"vi": "6 / 6 Lượt", "en": "6 / 6 Chances", "zh": "6 / 6 次挑战"},
                "hp_badge": {"vi": "Máu: 33.6M (6 Quái)", "en": "HP: 33.6M (6 Foes)", "zh": "血量：3360万（6怪）"},
                "badge": {"vi": "TẦNG DƯỚI • 6 QUÁI TINH ANH", "en": "BASE TIER • 6 ELITE NODES", "zh": "地图底层 · 6只精英"},
                "title": {
                    "vi": "Quái Tinh Anh Ám Khổng Tước (6 Nút Dưới Bản Đồ)",
                    "en": "Dark Peacock Elites (6 Base-Map Nodes)",
                    "zh": "暗孔雀精英（底层 6 个节点）",
                },
                "subtitle": {
                    "vi": "Tối đa 6 lượt đánh • Dội sát thương dứt điểm ngay lượt 1 (13s–18s) trước khi quái kịp tung xóa Buff!",
                    "en": "Max 6 attempts • Nuke on Turn 1 in 13s–18s before Peacock Elites ever get to cast buff dispel!",
                    "zh": "限挑战6次 · 开局13～18秒首轮直接秒清，不给孔雀精英出手驱散的机会！",
                },
                "stages": [
                    {
                        "stage_key": "peacock_elite_suzuka",
                        "floor_badge": {"vi": "Đội 1: Tốc Chiến 13s (Linh Lộc SP + Thiên Chiếu)", "en": "Team 1: 13s Turn-1 Wipe (SP Suzuka + Amaterasu)", "zh": "一队：13秒首轮清场（SP铃鹿+天照）"},
                        "time_badge": {"vi": "13s–18s • 6M–12M", "en": "13s–18s • 6M–12M", "zh": "13～18秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Khổng Tước: Không cần tích bất kỳ lớp Buff có lợi nào dễ bị xóa, Linh Lộc SP + Thiên Chiếu dọn sạch cả 6 quái trong 13 giây.",
                            "en": "Vs Dark Peacock Elites: Zero removable buffs required—SP Suzuka + Amaterasu vaporize all 6 Elite enemies in 13 seconds.",
                            "zh": "针对暗孔雀精英：无需依赖任何可被驱散的常规Buff，SP铃鹿+天照13秒暴力秒场。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(bvid="BV1BhyRz1Eze", author="魷魚的葉洄老師"),
                    },
                    {
                        "stage_key": "peacock_elite_susanoo",
                        "floor_badge": {"vi": "Đội 2: Song Thần 18s (Thiên Chiếu + Tu Tá)", "en": "Team 2: 18s Divine Duo (Amaterasu + Susanoo)", "zh": "二队：18秒双神收割（天照+须佐）"},
                        "time_badge": {"vi": "18s • ~12M Sát Thương", "en": "18s • ~12M Burst", "zh": "18秒 · 1200万满档"},
                        "mechanic_note": {
                            "vi": "Đánh Tinh Anh Ám Khổng Tước: Nội tại Vô Úy của Nguyên Lại Quang + Thiên Chiếu + Tu Tá kết liễu gọn chủ quái Tinh Anh trong đúng 1 lượt.",
                            "en": "Vs Dark Peacock Elites: Yorimitsu's passive Fearless + Amaterasu + Susanoo executes the Elite node in a single rotation.",
                            "zh": "针对暗孔雀精英：源赖光被动增伤配合天照清杂、须佐点杀，18秒干净利落。",
                        },
                        "team": team_susanoo_amaterasu_elite_18s(),
                    },
                ],
            },
        ],
    },
    # 5. LAZY 1-PRESET ALL-4-REALMS UNIVERSAL (四域一套通用 — Không Cần Đổi Đội)
    {
        "key": "universal",
        "order": 5,
        "kind": "ultra",
        "totem_owner": {"vi": "Đánh Chung Cả 4 Vùng", "en": "All 4 Totem Realms", "zh": "四领地通用"},
        "boss_cn": "",
        "boss_heroid": 0,
        "boss_avatar": "/assets/rift/rift_all_realms.jpg",
        "est_time": {"vi": "Không Đổi Đội", "en": "No Team Swap", "zh": "免换阵通吃"},
        "short_name": {"vi": "1 Đội Đánh Cả 4 Vùng", "en": "1-Team All 4 Realms", "zh": "四域一套通"},
        "title": {
            "vi": "Giáo Án Lười Không Đổi Đội — Cài Đúng 1 Đội Đánh Thông Cả 4 Vùng Ám Vực (Global)",
            "en": "No-Swap Lazy Compendium — 1 Universal Preset for All 4 Rift Realms (Global)",
            "zh": "懒人免换阵总览 — 一套预设通吃四大暗域所有节点（国际服）",
        },
        "desc": {
            "vi": "Dành cho người chơi không muốn đổi đội theo từng vùng Thần Long / Bạch Hồ / Hắc Báo / Khổng Tước: chỉ cần lưu 1 đội đánh chung Thủ Lĩnh & Phó Tướng (kèm 1 đội phụ 13s cướp Tinh Anh nếu ở Hội đông) là treo Auto nhận tối đa thưởng cả 4 vùng!",
            "en": "For players who prefer NOT to swap teams between Shinryu, Hakuzosu, Panther, and Peacock: save 1 universal Boss/Deputy preset (plus 1 optional 13s Elite preset for fast Guilds) to Full-Auto every node on the map!",
            "zh": "适合不想在神龙、白藏主、黑豹、孔雀之间来回切阵容的玩家：只需保存1套通用首领/副将阵容（大寮可加存1套13秒抢精英阵容），即可无脑挂机拿满全域奖励！",
        },
        "gimmick_tag": {"vi": "Treo Auto Cả 4 Vùng • Không Đổi Ngự", "en": "Autos All 4 Realms • Zero Swaps", "zh": "四域全自动 · 无需换御魂"},
        "search_aliases": "rift boss rift shadows hiep gian am vuc guild rift boss hoi 4 vung da dung 1 doi binh tuong mon than vo nguyet cat diep thien chieu",
        "rules": [
            {
                "vi": "Cách lưu Preset chuẩn trong game cho Hội đông (30+ người online): Lưu 2 Preset — Preset 1 (Tốc chiến 13s đánh hết 6 lượt Tinh Anh trước) + Preset 2 (Đội đa dụng đánh 4 lượt Phó Tướng & 2 lượt Thủ Lĩnh bất kỳ vùng nào).",
                "en": "Optimal 2-Preset setup for active Guilds (30+ online): Preset 1 (13s AoE Blitz for your 6 Elite attempts first) + Preset 2 (Universal Auto for your 4 Deputy & 2 Chief Boss attempts in any realm).",
                "zh": "活跃大寮推荐双预设配置：预设一（13秒速刷队先打满6次精英）+ 预设二（四域通用队通刷任意区域的4次副将与2次首领）。",
            },
            {
                "vi": "Cách lưu Preset nhàn nhất cho Hội vừa & nhỏ: Chỉ cần duy nhất 1 đội (Bình Tướng Môn / Cát Diệp hoặc Thiên Chiếu + Thiên Cơ) bấm Tự Động từ Tinh Anh lên Phó Tướng tới Thủ Lĩnh cả 4 vùng.",
                "en": "1-Preset setup for casual/mid-size Guilds: Run a single universal team (Masakado / Kuzunoha or Amaterasu + Senhime) on Full Auto across Elites, Deputies, and Chiefs in all 4 realms.",
                "zh": "中小型休闲寮单预设配置：仅用1套阵容（平将门/葛叶或天照+千姬）即可从精英一路全自动挂机打完四区域首领。",
            },
            {
                "vi": "Mốc sát thương nhận đủ hộp thưởng cá nhân: Tinh Anh ~6M–12M, Phó Tướng ~30M–60M, Thủ Lĩnh ~30M–80M+; nếu Hội có luật hạn thương nhường máu thì đạt mốc có thể thoát sớm.",
                "en": "Personal max-reward damage brackets: Elites ~6M–12M, Deputies ~30M–60M, Chief Bosses ~30M–80M+; in damage-cap Guilds, you can exit early once reached.",
                "zh": "个人满档奖励参考伤害线：精英约600万～1200万、副将与首领约3000万～8000万+；限伤寮达标后可提前退出让血量。",
            },
        ],
        "modes": [
            {
                "mode_key": "chief",
                "rift_rank": "chief",
                "node_count": 1,
                "quota_badge": {"vi": "2 / 2 Lượt", "en": "2 / 2 Chances", "zh": "2 / 2 次挑战"},
                "hp_badge": {"vi": "Cả 4 Thủ Lĩnh Vùng", "en": "All 4 Realm Chiefs", "zh": "通吃四大区域首领"},
                "badge": {"vi": "ĐỈNH BẢN ĐỒ • 4 THỦ LĨNH", "en": "MAP APEX • ALL 4 CHIEFS", "zh": "顶层通用 · 四大首领"},
                "title": {
                    "vi": "1 Đội Đánh Mọi Thủ Lĩnh (Thần Long • Bạch Hồ • Hắc Báo • Khổng Tước)",
                    "en": "1 Universal Team vs Any Chief Boss (All 4 Realms)",
                    "zh": "一套阵容通吃任意区域首领（神龙 · 白狐 · 黑豹 · 孔雀）",
                },
                "subtitle": {
                    "vi": "Vào gặp Thủ Lĩnh vùng nào cũng đánh được ngay, không sợ đứt lửa Thần Long hay phản kích Hắc Báo",
                    "en": "Enter any surviving Chief Boss node immediately—immune to Dragon Orb drain & Panther counters",
                    "zh": "哪个区域首领还活着就直接进哪个，同时兼容神龙防断火与黑豹防反击",
                },
                "stages": [
                    {
                        "stage_key": "univ_chief_masakado",
                        "floor_badge": {"vi": "Đội 1: Đa Dụng Mạnh Nhất 2026 (Bình Tướng Môn)", "en": "Team 1: #1 Universal 2026 (Masakado)", "zh": "一队：2026最强四域通吃（平将门）"},
                        "time_badge": {"vi": "85M–140M • Cả 4 Vùng", "en": "85M–140M • All 4 Realms", "zh": "8500万～1.4亿 · 四域通用"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Thủ Lĩnh 4 vùng: Tự động 100%, chống đứt lửa Thần Long (Điếu Bình Hỏa + Di Niệm Hỏa), chống băng Hắc Báo (Thận Khí Lâu), chống xóa buff Khổng Tước (Ấn Kết Duyên).",
                            "en": "Vs any of the 4 Chief Bosses: 100% Auto—counters Dragon Orb cut (Dangler + Wispzoa), Panther CC (Shinkirou), and Peacock dispel (unstrippable marks).",
                            "zh": "通吃四大首领：同时解决神龙减火、黑豹冰冻反击与孔雀驱散三大痛点，全程免标全自动。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                    {
                        "stage_key": "univ_chief_amaterasu",
                        "floor_badge": {"vi": "Đội 2: Quốc Dân Không Cần Tướng 2026 (Thiên Chiếu)", "en": "Team 2: Classic Global Staple (Amaterasu)", "zh": "二队：国民经典四域通吃（天照+千姬）"},
                        "time_badge": {"vi": "75M–110M • Cả 4 Vùng", "en": "75M–110M • All 4 Realms", "zh": "7500万～1.1亿 · 四域通用"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Thủ Lĩnh 4 vùng: Đội hình quốc dân dễ sở hữu nhất trên máy chủ Global, 1 bộ duy nhất đi khắp 4 vùng Ám Vực.",
                            "en": "Vs any of the 4 Chief Bosses: Most widely owned Global roster—1 unchanged preset clears every Realm Boss cleanly.",
                            "zh": "通吃四大首领：国际服式神保有率最高的经典通解，一套御魂跨四区零压力。",
                        },
                        "team": team_amaterasu_4realm_classic(),
                    },
                    {
                        "stage_key": "univ_chief_sptamamo",
                        "floor_badge": {"vi": "Đội 3: Cựu Binh & Tân Thủ (Tẫn Thiên Ngọc Tảo Tiền)", "en": "Team 3: Veteran / Budget (SP Tamamonomae)", "zh": "三队：老牌亲民通吃（烬天玉藻前）"},
                        "time_badge": {"vi": "65M–95M • Dễ Ghép Ngự", "en": "65M–95M • Easy Souls", "zh": "6500万～9500万 · 低门槛"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Thủ Lĩnh 4 vùng khi chưa có Thiên Chiếu / Bình Tướng Môn: Tẫn Thiên tự hút Tấn Công quái bù chỉ số ngự hồn rất khỏe.",
                            "en": "Vs any of the 4 Chief Bosses without Amaterasu or Masakado: SP Tamamonomae steals enemy ATK to carry modest Soul sets.",
                            "zh": "无天照/平将门时的四域通解：烬天玉藻前偷取怪物攻击补足面板，轻松拿满个人奖励。",
                        },
                        "team": team_sp_tamamo_veteran(),
                    },
                ],
            },
            {
                "mode_key": "deputy",
                "rift_rank": "deputy",
                "node_count": 2,
                "quota_badge": {"vi": "4 / 4 Lượt", "en": "4 / 4 Chances", "zh": "4 / 4 次挑战"},
                "hp_badge": {"vi": "Cả 8 Phó Tướng 4 Vùng", "en": "All Deputies (4 Realms)", "zh": "通吃四区域全部副将"},
                "badge": {"vi": "TẦNG GIỮA • PHÓ TƯỚNG 4 VÙNG", "en": "MID TIER • ALL DEPUTIES", "zh": "中层通用 · 四域副将"},
                "title": {
                    "vi": "1 Đội Đánh Mọi Phó Tướng Cả 4 Vùng (4 / 4 Lượt)",
                    "en": "1 Universal Team vs Any Deputy Across All 4 Realms",
                    "zh": "一套阵容通吃四区域任意副将（4 / 4 次挑战）",
                },
                "subtitle": {
                    "vi": "Dùng chung luôn đội đánh Thủ Lĩnh ở trên hoặc đội Cát Diệp 170M đơn ăn trọn Phó Tướng",
                    "en": "Use the exact same team as Chief Boss above or Kuzunoha 170M to solo-melt any Deputy",
                    "zh": "可直接沿用上方首领同款阵容，或用海月葛叶单人吃下整只满血副将",
                },
                "stages": [
                    {
                        "stage_key": "univ_deputy_kuzunoha",
                        "floor_badge": {"vi": "Đội 1: Đơn Ăn 170M Mọi Phó Tướng (Cát Diệp)", "en": "Team 1: 170M Solo Deputy Carry (Kuzunoha)", "zh": "一队：1.7亿单吃任意副将（葛叶）"},
                        "time_badge": {"vi": "110M–170M • Tự Động", "en": "110M–170M • Full Auto", "zh": "1.1亿～1.7亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Phó Tướng 4 vùng: Sát thương duy trì 3 phút cao nhất hiện tại trên Global, một mình gánh gọn Phó Tướng kể cả ở Hội ít người.",
                            "en": "Vs any Deputy in all 4 realms: Highest 3-minute sustained output on Global, soloing full-HP Deputies in small Guilds.",
                            "zh": "通吃四区域副将：当前国际服三分钟总伤天花板，小寮单人即可打穿满血困难副将。",
                        },
                        "team": team_kuzunoha_solo_carry(),
                    },
                    {
                        "stage_key": "univ_deputy_amaterasu",
                        "floor_badge": {"vi": "Đội 2: Quốc Dân Chung Với Thủ Lĩnh (Thiên Chiếu)", "en": "Team 2: Same Preset as Chief (Amaterasu)", "zh": "二队：与首领同预设免切换（天照）"},
                        "time_badge": {"vi": "70M–110M • 0 Đổi Đội", "en": "70M–110M • Zero Swap", "zh": "7000万～1.1亿 · 零切换"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Phó Tướng 4 vùng: Giữ nguyên đội Thiên Chiếu đánh thẳng từ Phó Tướng lên Thủ Lĩnh không tốn 1 giây đổi Preset.",
                            "en": "Vs any Deputy in all 4 realms: Keep your exact Chief Boss Amaterasu team running from Deputies straight into Chiefs.",
                            "zh": "通吃四区域副将：与首领完全共用同一套天照预设，从副将无缝连打首领。",
                        },
                        "team": team_amaterasu_4realm_classic(),
                    },
                ],
            },
            {
                "mode_key": "elite",
                "rift_rank": "elite",
                "node_count": 6,
                "quota_badge": {"vi": "6 / 6 Lượt", "en": "6 / 6 Chances", "zh": "6 / 6 次挑战"},
                "hp_badge": {"vi": "Toàn Bộ Tinh Anh 4 Vùng", "en": "All Elites (4 Realms)", "zh": "通吃四区域全部精英"},
                "badge": {"vi": "TẦNG DƯỚI • TINH ANH 4 VÙNG", "en": "BASE TIER • ALL ELITES", "zh": "底层通用 · 四域精英"},
                "title": {
                    "vi": "1 Đội Tốc Chiến Cướp Mọi Tinh Anh Cả 4 Vùng (6 / 6 Lượt)",
                    "en": "1 Universal 13s–18s Blitz Team vs All 4-Realm Elites",
                    "zh": "一套13～18秒速刷队通抢四区域全部精英（6 / 6 次）",
                },
                "subtitle": {
                    "vi": "Lưu làm Preset mở màn lúc 07:00 sáng VN (19:00 EST): vào dọn hết 6 lượt Tinh Anh trong 2 phút đầu tiên!",
                    "en": "Save as your opening 19:00 EST preset: burn all 6 Elite attempts across any realm in the first 2 minutes!",
                    "zh": "开局第一顺位预设：活动开启前2分钟内跨区连抢6次精英拿满最高档奖励！",
                },
                "stages": [
                    {
                        "stage_key": "univ_elite_suzuka",
                        "floor_badge": {"vi": "Đội 1: Tốc Chiến 13s Cả 4 Vùng (Linh Lộc SP + Thiên Chiếu)", "en": "Team 1: 13s All-Realm Blitz (SP Suzuka + Amaterasu)", "zh": "一队：13秒四域精英通抢（SP铃鹿+天照）"},
                        "time_badge": {"vi": "13s–18s • 6M–12M", "en": "13s–18s • 6M–12M", "zh": "13～18秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Tinh Anh 4 vùng: Vượt qua cả trừ lửa Thần Long (nhờ Nguyện Lực Nhân Phiên), giảm thương Bạch Hồ (mưa tên đa đoạn), phản kích Hắc Báo (Y Tà Na Mỹ khống chế) và xóa buff Khổng Tước!",
                            "en": "Vs any Elite in all 4 realms: Simultaneously beats Dragon Orb cut (Wish Power), Fox 1st-hit shield (multi-hit), Panther counters (Izanami CC), and Peacock dispel!",
                            "zh": "四区域精英全通解：同时无视神龙减火、白狐首段减伤、黑豹反击与孔雀驱散，13秒稳抢满档！",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                    {
                        "stage_key": "univ_elite_susanoo",
                        "floor_badge": {"vi": "Đội 2: Song Thần 18s Cả 4 Vùng (Thiên Chiếu + Tu Tá)", "en": "Team 2: 18s All-Realm Duo (Amaterasu + Susanoo)", "zh": "二队：18秒四域双神（天照+须佐）"},
                        "time_badge": {"vi": "18s • ~12M Sát Thương", "en": "18s • ~12M Burst", "zh": "18秒 · 1200万满档"},
                        "mechanic_note": {
                            "vi": "Đánh mọi Tinh Anh 4 vùng: Dành cho tài khoản có sẵn cặp Thiên Chiếu + Tu Tá Chi Nam, 18 giây dọn sạch quái phụ và kết liễu chủ quái Tinh Anh.",
                            "en": "Vs any Elite in all 4 realms: Uses staple PvE duo Amaterasu + Susanoo to sweep side mobs and execute any Elite leader in 18s.",
                            "zh": "四区域精英通用：利用保有率极高的天照+须佐双神组合，18秒清杂加六段雷击稳收主怪。",
                        },
                        "team": team_susanoo_amaterasu_elite_18s(),
                    },
                ],
            },
        ],
    },
]


# ==============================================================================
# Strict Pure Single-Language & Global Asset Integrity Validation
# ==============================================================================

HANZI_RE = re.compile(r"[\u4e00-\u9fff]")
VI_DIACRITIC_RE = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]")


def validate_i18n_node(node, path="root"):
    if isinstance(node, dict):
        if set(node.keys()) == {"vi", "en", "zh"}:
            vi_v, en_v, zh_v = node["vi"], node["en"], node["zh"]
            if isinstance(vi_v, str):
                assert vi_v.strip(), f"Empty VI at {path}"
                assert not HANZI_RE.search(vi_v), f"Hanzi leak in VI at {path}: {vi_v}"
            elif isinstance(vi_v, list):
                for idx, s in enumerate(vi_v):
                    assert not HANZI_RE.search(s), f"Hanzi leak in VI[{idx}] at {path}: {s}"
            if isinstance(en_v, str):
                assert en_v.strip(), f"Empty EN at {path}"
                assert not HANZI_RE.search(en_v), f"Hanzi leak in EN at {path}: {en_v}"
                assert not VI_DIACRITIC_RE.search(en_v), f"VI diacritic leak in EN at {path}: {en_v}"
            elif isinstance(en_v, list):
                for idx, s in enumerate(en_v):
                    assert not HANZI_RE.search(s), f"Hanzi leak in EN[{idx}] at {path}: {s}"
                    assert not VI_DIACRITIC_RE.search(s), f"VI diacritic leak in EN[{idx}] at {path}: {s}"
            if isinstance(zh_v, str):
                assert zh_v.strip(), f"Empty ZH at {path}"
                assert not VI_DIACRITIC_RE.search(zh_v), f"VI diacritic leak in ZH at {path}: {zh_v}"
            elif isinstance(zh_v, list):
                for idx, s in enumerate(zh_v):
                    assert not VI_DIACRITIC_RE.search(s), f"VI diacritic leak in ZH[{idx}] at {path}: {s}"
        else:
            for k, v in node.items():
                if k in ("author", "bvid", "video_url", "lineup_code", "cn_key", "boss_cn", "search_aliases"):
                    continue
                validate_i18n_node(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, item in enumerate(node):
            validate_i18n_node(item, f"{path}[{i}]")


AUTHOR_I18N_MAP = {
    "鼠鼠要薯了": {"vi": "Thử Thử Yếu Thự Liễu (Bilibili)", "en": "Shushu Yaoshule (Bilibili)", "zh": "鼠鼠要薯了"},
    "流沙河底": {"vi": "Lưu Sa Hà Đế (Bilibili)", "en": "Liusha Hedi (Bilibili)", "zh": "流沙河底"},
    "快乐陈小包": {"vi": "Khoái Lạc Trần Tiểu Bao (Bilibili)", "en": "Kuaile Chen Xiaobao (Bilibili)", "zh": "快乐陈小包"},
    "惰落珈百璃": {"vi": "Đọa Lạc Gia Bách Ly (Bilibili)", "en": "Duoluo Jiabaili (Bilibili)", "zh": "惰落珈百璃"},
    "术介爱喝茶": {"vi": "Thuật Giới Ái Hát Trà (Bilibili)", "en": "Shujie Ai Hecha (Bilibili)", "zh": "术介爱喝茶"},
    "小野GC": {"vi": "Tiểu Dã GC (Bilibili)", "en": "Xiaoye GC (Bilibili)", "zh": "小野GC"},
    "大猪小猪罗玉盘": {"vi": "Đại Trư Tiểu Trư (Bilibili)", "en": "Dazhu Xiaozhu (Bilibili)", "zh": "大猪小猪罗玉盘"},
    "在下小贱哥哥": {"vi": "Tiểu Tiện Ca Ca (Bilibili)", "en": "Xiaojian Gege (Bilibili)", "zh": "在下小贱哥哥"},
    "魷魚的葉洄老師": {"vi": "Diệp Hồi Lão Sư (Bilibili)", "en": "Yehui Laoshi (Bilibili)", "zh": "魷魚的葉洄老師"},
    "阴阳师阵容菌": {"vi": "Âm Dương Sư Trận Dung Khuẩn (Bilibili)", "en": "Onmyoji Lineup Guide (Bilibili)", "zh": "阴阳师阵容菌"},
    "真的亏麻了_": {"vi": "Chân Đích Khuy Ma Liễu (Bilibili)", "en": "Zhende Kuimale (Bilibili)", "zh": "真的亏麻了_"},
    "yys雪子": {"vi": "YYS Tuyết Tử (Bilibili)", "en": "YYS Xuezi (Bilibili)", "zh": "yys雪子"},
}


def attach_author_i18n(regions):
    for reg in regions:
        for mo in reg["modes"]:
            for st in mo["stages"]:
                tm = st["team"]
                au = tm.get("author", "")
                assert au in AUTHOR_I18N_MAP, f"Missing AUTHOR_I18N_MAP entry for: {au}"
                tm["author_i18n"] = AUTHOR_I18N_MAP[au]


attach_author_i18n(RIFT_REGIONS)
validate_i18n_node(RIFT_REGIONS)

# Write outputs
OUT_JSON_PATH = os.path.join(PUBLIC_DIR, "data", "rift_bosses_i18n.json")
OUT_JS_PATH = os.path.join(PUBLIC_DIR, "rift_bosses_data.js")

payload = {
    "version": "2026.1-global",
    "schedule": {
        "vi": "T7, CN, T2: 07:00 – 09:00",
        "en": "Fri, Sat, Sun: 19:00 – 21:00 EST",
        "zh": "周五至周日：19:00 – 21:00 美东",
    },
    "regions": RIFT_REGIONS,
}

with open(OUT_JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

with open(OUT_JS_PATH, "w", encoding="utf-8") as f:
    f.write("// Auto-generated Onmyoji Global Rift Boss / Rift Shadows Compendium (VI / EN / ZH)\n")
    f.write("window.ONMYOJI_RIFT_BOSSES = ")
    json.dump(payload, f, ensure_ascii=False)
    f.write(";\n")

total_modes = sum(len(r["modes"]) for r in RIFT_REGIONS)
total_stages = sum(len(m["stages"]) for r in RIFT_REGIONS for m in r["modes"])
print(
    f"[OK] Built {len(RIFT_REGIONS)} Rift Boss regions | {total_modes} presets | {total_stages} target stages -> {OUT_JS_PATH} & {OUT_JSON_PATH}"
)
