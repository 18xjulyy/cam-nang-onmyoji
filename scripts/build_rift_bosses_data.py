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
# 5 Complete Rift Boss Realms (1 Universal Ultra + 4 Elemental Rift Realms)
# ==============================================================================

RIFT_REGIONS = [
    # 1. ALL-4-REALM UNIVERSAL & ULTRA RIFT
    {
        "key": "universal",
        "order": 1,
        "kind": "ultra",
        "boss_cn": "平将门",
        "boss_heroid": 592,
        "boss_avatar": "/cdn-img/shishen/592.png",
        "est_time": {"vi": "1 Đội 4 Vùng", "en": "1-Team All 4", "zh": "四域一套通"},
        "short_name": {"vi": "Tổ Hợp 4 Vùng & Cực", "en": "All 4 Realms & Ultra", "zh": "四区域通用 · 极"},
        "title": {
            "vi": "Hiệp Gian Ám Vực (Thường & Cực) — Giáo Án 1 Đội Càn Quét Cả 4 Vùng (Bản Global)",
            "en": "Rift Shadows (Normal & Ultra) — All-4-Realms Universal Auto Lineups (Global Server)",
            "zh": "狭间暗域（常规 & 极）— 四区域一套通吃全自动阵容（国际服适配）",
        },
        "desc": {
            "vi": "Tổng hợp các đội hình mạnh và mới nhất 100% dùng được trên máy chủ Global (không dùng Anh Kiệt hay thức thần độc quyền CN), tự động đánh thông cả 4 vùng Thần Long • Bạch Hồ • Hắc Báo • Khổng Tước từ Tinh Anh, Phó Tướng tới Thủ Lĩnh.",
            "en": "Latest meta Rift Shadows & 2x-HP Ultra Rift presets built 100% from Shikigami & Onmyoji live on the Global server—sweep Dragon, Fox, Leopard, and Peacock from Elites to Chief Bosses without swapping teams.",
            "zh": "汇总当前版本狭间暗域与极·狭间暗域最强通用阵容，100%采用国际服已实装式神与阴阳师/源赖光，无需频繁换阵即可通吃神龙、白藏主、黑豹、孔雀四大区域。",
        },
        "gimmick_tag": {"vi": "Đa Dụng 4 Vùng • Thường & Cực", "en": "All 4 Realms • Normal & Ultra", "zh": "四域通用 · 兼容极难度"},
        "search_aliases": "rift boss rift shadows hiep gian am vuc guild rift boss hoi 4 vung cuc ultra binh tuong mon than vo nguyet cat diep thien chieu",
        "rules": [
            {
                "vi": "Thứ tự đánh tối ưu điểm thưởng Âm Dương Liêu: Ưu tiên dọn Tinh Anh ( & Xà Ma ở bản Cực) → Phó Tướng → Thủ Lĩnh; trong Hội Top 30 người đánh cực nhanh, dùng đội Bình Tướng Môn hoặc Linh Lộc SP + Thiên Chiếu để nổ sát thương ngay 15–30 giây đầu.",
                "en": "Optimal Guild target order: Clear Elites (& Serpents in Ultra Rift) → Deputies → Chief Bosses; in fast 30+ active-player Guilds, run front-loaded burst (Masakado or SP Suzuka + Amaterasu) to secure top damage brackets in 15–30s.",
                "zh": "最优攻打顺序：优先清理精英（及极难度蛇魔）→ 副将 → 首领；30人以上活跃顺位寮建议使用出伤快的平将门或SP铃鹿+天照体系在前30秒抢满伤害档位。",
            },
            {
                "vi": "Quy tắc Hội hạn sát thương (Ám Vực • Cực): Khi Hội dọn xong dưới 15 phút, tuần sau máu Boss tự tăng (tối đa X2 máu); ở bản Cực chỉ cần ~60M–120M ở Tinh Anh và ~80M–100M ở Phó Tướng/Thủ Lĩnh là đạt trần thưởng cá nhân—đạt mốc hãy thoát nhường máu cho đồng đội.",
                "en": "Ultra Rift damage-cap etiquette: Clearing under 15 minutes scales Boss HP up next session; once you hit ~60M–100M on Deputy/Chief for max personal reward tier, exit early so guildmates can claim full boxes too.",
                "zh": "极·狭间暗域限伤礼仪：15分钟内通关会使下次血量翻倍；副将与首领打到约8000万～1亿即达理论个人满奖励档位，限伤寮达标后请主动退出让血量。",
            },
            {
                "vi": "Khóa kỹ năng chuẩn Auto không loạn tốc: Luôn dùng An Bội Tình Minh (khóa Phù Chú • Diệt) hoặc Anh Kiệt Nguyên Lại Quang (142 tốc), tránh dùng Thần Nhạc cũ bật nội tại phản đòn làm trôi thời gian quý giá.",
                "en": "Clean Auto Onmyoji lock: Run Abe no Seimei (locked on Amulet: Death) or Minamoto no Yorimitsu (142 SPD) instead of old Kagura passives that waste animation frames.",
                "zh": "阴阳师与英杰选择：推荐晴明（锁定符咒·灭）或源赖光（142速），避免旧版被动反击拖慢回合动画与打乱配速。",
            },
        ],
        "modes": [
            {
                "mode_key": "univ_2026_top",
                "badge": {"vi": "Meta Mới Nhất 2026 • Đỉnh Cao", "en": "2026 Latest Meta • Top Ceiling", "zh": "2026最新顶配 · 极速高伤"},
                "title": {
                    "vi": "Phương Án 1: Hệ Bình Tướng Môn / Cát Diệp × Thần Vô Nguyệt (Chuẩn Global Mới Nhất)",
                    "en": "Tier 1: Taira no Masakado / Kuzunoha × Kannazuki Core (Latest Global Meta)",
                    "zh": "方案一：平将门 / 葛叶 × 神无月体系（国际服最新顶配）",
                },
                "subtitle": {
                    "vi": "Tự động 100% không cần bấm tiêu điểm, miễn nhiễm đứt lửa Vùng Thần Long, càn quét cả Ám Vực Thường & Cực",
                    "en": "100% hands-free Auto, immune to Dark Dragon Orb-cap drain, dominates both Normal & 2x-HP Ultra Rift",
                    "zh": "全程全自动免红绿标，无视神龙减火上限，常规与极·狭间暗域双通天花板",
                },
                "stages": [
                    {
                        "stage_key": "univ_masakado_all",
                        "floor_badge": {"vi": "Thủ Lĩnh & Phó Tướng (Hội Đông)", "en": "Chief & Deputy (Fast Guilds)", "zh": "首领 & 副将（顺位寮抢伤）"},
                        "time_badge": {"vi": "80M–140M • Dồn ST Nhanh", "en": "80M–140M • Fast Ramp", "zh": "8000万～1.4亿 · 出伤极快"},
                        "mechanic_note": {
                            "vi": "Bình Tướng Môn dồn sát thương ngay từ lượt đầu cực nhanh, tối ưu nhất cho các Âm Dương Liêu đông thành viên đánh Boss tụt máu nhanh.",
                            "en": "Taira no Masakado front-loads massive AoE + splash burst from Turn 1, ideal for active Guilds where bosses drop fast.",
                            "zh": "平将门首轮即具备极高爆发与溅射效率，最适合活跃顺位寮在短时间内抢满首领与副将档位。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                    {
                        "stage_key": "univ_kuzunoha_solo",
                        "floor_badge": {"vi": "Đơn Ăn 170M (Hội Ít Người / Cực)", "en": "170M Solo Carry (Ultra / Small Guild)", "zh": "单吃1.7亿（极难度 / 休闲寮）"},
                        "time_badge": {"vi": "110M–170M / 3 phút", "en": "110M–170M / 3m", "zh": "1.1亿～1.7亿 / 3分钟"},
                        "mechanic_note": {
                            "vi": "Cát Diệp Hải Nguyệt + Thổ Tri Thù đạt trần tổng sát thương cao nhất trong 3 phút giao tranh, một mình gánh gọn Phó Tướng và Thủ Lĩnh máu dày.",
                            "en": "Kuzunoha on Sea Moon + Tsuchigumo reaches the highest 3-minute total damage ceiling, solo-clearing Hard Deputies & Chiefs effortlessly.",
                            "zh": "海月土蜘蛛葛叶打满三分钟总伤上限极高，轻松单吃困难副将与高血量首领。",
                        },
                        "team": team_kuzunoha_solo_carry(),
                    },
                    {
                        "stage_key": "univ_suzuka_elite",
                        "floor_badge": {"vi": "Tinh Anh & Xà Ma (Cướp Điểm 13s)", "en": "Elites & Serpents (13s Blitz)", "zh": "精英 & 蛇魔（13秒抢伤）"},
                        "time_badge": {"vi": "13s–18s • 5M–12M", "en": "13s–18s • 5M–12M", "zh": "13～18秒 · 500万～1200万"},
                        "mechanic_note": {
                            "vi": "Preset phụ dành riêng để lao vào quét Tinh Anh và Xà Ma trong 13–18 giây trước khi đồng đội kịp đánh bay quái.",
                            "en": "Dedicated secondary preset to vaporize Elites and Serpents in 13–18 seconds before fast guildmates finish them.",
                            "zh": "顺位大寮专用第二预设：13～18秒极速抢满精英与蛇魔伤害档位。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                ],
            },
            {
                "mode_key": "univ_amaterasu_staple",
                "badge": {"vi": "Quốc Dân Phổ Biến Nhất Global", "en": "#1 Popular Global Staple", "zh": "国际服国民级 · 一套通吃"},
                "title": {
                    "vi": "Phương Án 2: Hệ Thiên Chiếu × Phường Nguyện Duyên × Thiên Cơ (Không Cần Tướng 2026)",
                    "en": "Tier 2: Amaterasu × Bondweaver Enmusubi × Senhime (No Late-2025/2026 Units Needed)",
                    "zh": "方案二：天照 × 纺愿缘结神 × 千姬经典四区域通吃流",
                },
                "subtitle": {
                    "vi": "Đội hình ổn định và dễ mượn/lắp nhất trên Global: 1 bộ duy nhất treo Auto trọn 4 vùng Ám Vực",
                    "en": "Most widely owned Global roster: 1 unchanged preset cleanly autos all 4 Rift Shadows realms",
                    "zh": "式神保有率最高、配速最成熟的懒人挂机解，一套预设通刷四区域",
                },
                "stages": [
                    {
                        "stage_key": "univ_ama_all_targets",
                        "floor_badge": {"vi": "Thủ Lĩnh • Phó Tướng • Tinh Anh", "en": "Chief • Deputy • Elite All-in-One", "zh": "首领 · 副将 · 精英通吃"},
                        "time_badge": {"vi": "70M–110M • Tự Động", "en": "70M–110M • Full Auto", "zh": "7000万～1.1亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Thiên Cơ + Nhân Phiên bảo đảm không bao giờ cạn lửa, Y Tà Na Mỹ khóa quái nhỏ, Thiên Chiếu liên hoàn quét cả bầy lẫn dồn sát thương đơn thể.",
                            "en": "Senhime + Inaba Kaguya guarantee infinite Orbs, Izanami locks down adds, and Amaterasu seamlessly transitions from AoE waveclear to single-target focus.",
                            "zh": "千姬+因幡双供火永不断火，伊邪那美控场破防，天照兼顾群体清杂与主怪单点爆发。",
                        },
                        "team": team_amaterasu_4realm_classic(),
                    },
                    {
                        "stage_key": "univ_ama_susanoo_elite",
                        "floor_badge": {"vi": "Tốc Chiến Tinh Anh 18s (Nguyên Lại Quang)", "en": "18s Elite Burst (Yorimitsu)", "zh": "18秒精英速清（源赖光）"},
                        "time_badge": {"vi": "18s • ~12M Sát Thương", "en": "18s • ~12M Burst", "zh": "18秒 · 1200万爆发"},
                        "mechanic_note": {
                            "vi": "Kết hợp Thiên Chiếu dọn quái vệ tinh + Tu Tá Chi Nam giật 6 tia sét kết liễu Tinh Anh cực gọn trong 18 giây.",
                            "en": "Amaterasu clears surrounding minions so Susanoo's 6 lightning bolts execute the Elite commander in 18 seconds.",
                            "zh": "天照清杂后须佐之男六段天威集中斩杀精英主怪，18秒干净利落。",
                        },
                        "team": team_susanoo_amaterasu_elite_18s(),
                    },
                ],
            },
            {
                "mode_key": "univ_veteran_budget",
                "badge": {"vi": "Cựu Binh & Tân Thủ Global", "en": "Veteran & Accessible Global", "zh": "老牌亲民 · 零新卡门槛"},
                "title": {
                    "vi": "Phương Án 3: Tẫn Thiên Ngọc Tảo Tiền Đa Dụng & Không Tướng Diện Linh Khí Độc Tôn Thủ Lĩnh",
                    "en": "Tier 3: Blazing Tamamonomae Universal & Void Menreiki 0%-CRIT Boss Nuker",
                    "zh": "方案三：烬天玉藻前通用流 & 空相面灵气零暴首领套娃流",
                },
                "subtitle": {
                    "vi": "Dành cho tài khoản chưa có Thiên Chiếu / Bình Tướng Môn nhưng vẫn muốn đạt mốc thưởng tối đa",
                    "en": "High-scoring Global alternatives when your roster lacks Amaterasu or Taira no Masakado",
                    "zh": "无需天照与平将门，利用老牌SP主力同样轻松拿满狭间暗域最高档奖励",
                },
                "stages": [
                    {
                        "stage_key": "univ_sptama_all",
                        "floor_badge": {"vi": "Đa Dụng Mọi Mục Tiêu (Tẫn Thiên)", "en": "All-Target Universal (SP Tamamo)", "zh": "全目标通用（烬天玉藻前）"},
                        "time_badge": {"vi": "60M–95M • Dễ Ghép Ngự", "en": "60M–95M • Easy Souls", "zh": "6000万～9500万 · 易成型"},
                        "mechanic_note": {
                            "vi": "Tẫn Thiên Ngọc Tảo Tiền đánh cắp Tấn Công từ toàn bộ quái Ám Vực để bù đắp chỉ số ngự hồn, chạy mượt ở cả độ khó Cực.",
                            "en": "Blazing Tamamonomae steals ATK directly from Rift enemies to compensate for modest Soul stats, viable even in Ultra difficulty.",
                            "zh": "烬天玉藻前开局偷取敌方攻击补足面板，御魂门槛低且兼容极难度。",
                        },
                        "team": team_sp_tamamo_veteran(),
                    },
                    {
                        "stage_key": "univ_spmenreiki_chief",
                        "floor_badge": {"vi": "Chuyên Săn Thủ Lĩnh 100M+ (0% Crit)", "en": "100M+ Chief Specialist (0% CRIT)", "zh": "首领1亿+攻坚（零暴空面）"},
                        "time_badge": {"vi": "100M+ / 2p50s", "en": "100M+ / 2m50s", "zh": "1亿+ / 2分50秒"},
                        "mechanic_note": {
                            "vi": "Bào Phòng Thủ Thủ Lĩnh về 0 rồi dồn sát thương gián tiếp tất bạo từ Không Tướng Diện Linh Khí + Thực Linh + Đế Thích Thiên.",
                            "en": "Shreds Chief Boss DEF to 0 for guaranteed indirect-damage crits via Void Menreiki + Shokurei + Taishakuten.",
                            "zh": "削空首领防御后依靠空相面灵气+食灵+帝释天打出破亿必暴间接伤害。",
                        },
                        "team": team_sp_menreiki_indirect_boss(),
                    },
                ],
            },
        ],
    },
    # 2. DARK DRAGON REALM (神龙暗域)
    {
        "key": "dragon",
        "order": 2,
        "kind": "realm",
        "boss_cn": "龙珏",
        "boss_heroid": 573,
        "boss_avatar": "/cdn-img/shishen/573.png",
        "est_time": {"vi": "Khóa Trần Lửa", "en": "Max-Orb Cap", "zh": "减鬼火上限"},
        "short_name": {"vi": "Vùng Thần Long", "en": "Dark Dragon", "zh": "暗神龙区域"},
        "title": {
            "vi": "Vùng Ám Thần Long — Khắc Chế Cơ Chế Trừ Giới Hạn Quỷ Hỏa Tối Đa (Global)",
            "en": "Dark Dragon Rift — Countering Max-Orb Cap Reduction Mechanics (Global)",
            "zh": "暗神龙区域 — 克制鬼火上限扣减机制高分阵容（国际服）",
        },
        "desc": {
            "vi": "Khu vực Ám Thần Long áp hiệu ứng cắt giảm trần Quỷ Hỏa tối đa khiến các đội hình Cuồng Cốt tốn nhiều lửa dễ bị đứt mạch kỹ năng. Giải pháp chuẩn là phối Di Niệm Hỏa + Điếu Bình Hỏa hoặc trụ Chùy Thiên Cơ.",
            "en": "Dark Dragon reduces your maximum Orb cap, starving traditional high-cost Kyokotsu teams. Counter cleanly with Wispzoa + Dangler cost-reduction cycles or Senhime's Conch Halberd.",
            "zh": "暗神龙区域会大幅削减我方鬼火上限，传统高耗火狂骨队极易断火卡壳；采用遗念火+钓瓶火减耗体系或千姬插锤即可完美循环。",
        },
        "gimmick_tag": {"vi": "Cắt Giảm Trần Quỷ Hỏa", "en": "Reduced Max Orb Cap", "zh": "削减鬼火上限"},
        "search_aliases": "vung than long am than long dark dragon rift giam quy hoa khoa lua",
        "rules": [
            {
                "vi": "Tránh phụ thuộc thuần Cuồng Cốt khi trần Quỷ Hỏa bị cắt: ưu tiên Ẩn Niệm hoặc Hải Nguyệt Hỏa Ngọc cho chủ lực để giữ nguyên hệ số khuếch đại sát thương bất chấp số lửa hiện có.",
                "en": "Avoid relying solely on Kyokotsu when max Orbs are reduced: equip Possessor or Sea Moon Fire Jade on your carry for consistent multipliers regardless of current Orb count.",
                "zh": "鬼火上限被压缩时狂骨增伤收益下降，主C优先携带隐念或海月火玉即可保持稳定高倍率输出。",
            },
            {
                "vi": "Đặt Điếu Bình Hỏa trên Thần Vô Nguyệt (hoặc Lưu Quang Truy Nguyệt Thần) kết hợp 2 bộ Di Niệm Hỏa trên Phường Nguyện Duyên + Vân Gian giúp kỹ năng xoay vòng gần như 0 tốn lửa.",
                "en": "Pair Dangler on Kannazuki (or Luminary Oitsuki) with dual Wispzoa supports so your entire skill rotation runs near 0 net Orb cost.",
                "zh": "神无月（或流光追月神）携带钓瓶火配合双遗念火辅助，实现全程0～1火丝滑循环。",
            },
            {
                "vi": "Nếu dùng Khế Linh Hỏa Linh (3 Diệt), cả đội có dư Quỷ Hỏa ngay lượt đầu tiên mà không cần bất kỳ thức thần nào phải hy sinh bộ ngự 4 món để đeo Hỏa Linh.",
                "en": "Running an Azure Basan Bondling (3x Death) covers turn-1 Orbs without forcing any support to give up Wispzoa or Nuribotoke.",
                "zh": "携带火灵契灵（三灭）可省去式神身上的火灵位，让辅助全员穿戴遗念火或涂佛。",
            },
        ],
        "modes": [
            {
                "mode_key": "dragon_wispzoa_top",
                "badge": {"vi": "Khắc Chế Cứng • 0 Đứt Lửa", "en": "Hard Counter • Zero Orb Starve", "zh": "机制克制 · 永不断火"},
                "title": {
                    "vi": "Phương Án 1: Song Di Niệm Hỏa + Điếu Bình Hỏa (Bình Tướng Môn Ẩn Niệm)",
                    "en": "Tier 1: Dual Wispzoa + Dangler Cycle (Possessor Taira no Masakado)",
                    "zh": "方案一：双遗念火 + 钓瓶火减耗流（隐念平将门）",
                },
                "subtitle": {
                    "vi": "Không phụ thuộc số lửa dự trữ như Cuồng Cốt, nổ sát thương tối đa ngay trong vùng cấm lửa Thần Long",
                    "en": "Zero reliance on stored Orb count, delivering full burst even under Dark Dragon's Orb cap penalty",
                    "zh": "完全不受鬼火上限压缩影响，暗神龙首领与副将高分首选",
                },
                "stages": [
                    {
                        "stage_key": "dragon_chief_deputy",
                        "floor_badge": {"vi": "Thủ Lĩnh & Phó Tướng Thần Long", "en": "Dragon Chief & Deputy", "zh": "神龙首领 & 副将"},
                        "time_badge": {"vi": "90M–135M • Tự Động", "en": "90M–135M • Full Auto", "zh": "9000万～1.35亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Ẩn Niệm + Thổ Tri Thù tăng sát thương theo số lần đánh lên cùng mục tiêu, hoàn toàn không bị giảm sát thương khi trần Quỷ Hỏa bị ép thấp.",
                            "en": "Possessor + Tsuchigumo scales on consecutive hits rather than remaining Orbs, ignoring Dark Dragon's Orb cap debuff completely.",
                            "zh": "隐念+土蜘蛛按同目标受击次数叠满增伤，彻底无视暗神龙扣减鬼火上限的负面效果。",
                        },
                        "team": team_masakado_kannazuki_universal(
                            bvid="BV1xRNT67ERW",
                            author="阴阳师阵容菌",
                            code="|TA|472a93221224580a149e62609669cd26",
                        ),
                    },
                    {
                        "stage_key": "dragon_elite_fast",
                        "floor_badge": {"vi": "Tinh Anh Thần Long (Hải Nguyệt)", "en": "Dragon Elites (Sea Moon)", "zh": "神龙精英（海月速刷）"},
                        "time_badge": {"vi": "15s • 6M–11M", "en": "15s • 6M–11M", "zh": "15秒 · 600万～1100万"},
                        "mechanic_note": {
                            "vi": "Long Ngâm Linh Lộc + Thiên Chiếu đeo Hải Nguyệt Hỏa Ngọc dùng Nguyện Lực của Nhân Phiên thay cho Quỷ Hỏa thường nên xả đủ 2 chiêu lớn không lo thiếu lửa.",
                            "en": "Dragonchant Suzuka + Amaterasu consume Inaba Kaguya's Wish Power instead of standard Orbs, bypassing the reduced Orb cap.",
                            "zh": "SP铃鹿与天照优先消耗因幡辉夜姬提供的愿力施放海月大招，完美绕开鬼火上限限制。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                ],
            },
            {
                "mode_key": "dragon_senhime_classic",
                "badge": {"vi": "Ổn Định Dễ Chơi • Global", "en": "Reliable Staple • Global", "zh": "千姬供火 · 稳健挂机"},
                "title": {
                    "vi": "Phương Án 2: Chùy Thiên Cơ + Nguyện Lực Nhân Phiên + Thiên Chiếu Hải Nguyệt",
                    "en": "Tier 2: Senhime Conch + Inaba Wish Orbs + Sea Moon Amaterasu",
                    "zh": "方案二：千姬锤子 + 因幡愿力 + 海月天照稳定流",
                },
                "subtitle": {
                    "vi": "Kết hợp đồng thời Chùy Thiên Cơ và Nguyện Lực Nhân Phiên để nuôi Thiên Chiếu Hải Nguyệt xuyên suốt trận",
                    "en": "Combines Senhime's tide stacks with Inaba's Wish Power so Sea Moon Amaterasu never misses a cast",
                    "zh": "千姬潮声回火叠加因幡愿力池，保障海月天照全程满火力输出",
                },
                "stages": [
                    {
                        "stage_key": "dragon_ama_all",
                        "floor_badge": {"vi": "Toàn Bộ Mục Tiêu Vùng Thần Long", "en": "All Dark Dragon Targets", "zh": "神龙全目标通用"},
                        "time_badge": {"vi": "75M–105M • Tự Động", "en": "75M–105M • Full Auto", "zh": "7500万～1.05亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Nguyện Lực của Nhân Phiên Huy Dạ Cơ là thanh tài nguyên riêng biệt (tối đa 8 điểm), giúp Thiên Chiếu luôn tung đại chiêu 4 lửa dễ dàng.",
                            "en": "Inaba Kaguya's Wish Power uses an independent 8-stack pool unaffected by Dark Dragon's normal Orb cap.",
                            "zh": "因幡辉夜姬的愿力属于独立资源条，不受鬼火上限削减影响，海月天照稳定满伤。",
                        },
                        "team": team_amaterasu_4realm_classic(bvid="BV1TaRdB3Ekd", author="快乐陈小包"),
                    },
                ],
            },
        ],
    },
    # 3. DARK HAKUZOSU FOX REALM (白藏主暗域)
    {
        "key": "fox",
        "order": 3,
        "kind": "realm",
        "boss_cn": "梦山白藏主",
        "boss_heroid": 595,
        "boss_avatar": "/cdn-img/shishen/595.png",
        "est_time": {"vi": "Giảm Đòn Đầu", "en": "1st-Hit Shield", "zh": "首段伤害衰减"},
        "short_name": {"vi": "Vùng Bạch Hồ", "en": "Dark Fox", "zh": "暗白藏主区域"},
        "title": {
            "vi": "Vùng Ám Bạch Tạng Chủ — Khắc Chế Giảm Thương Đòn Đầu & Nổ Chuỗi Đa Đoạn (Global)",
            "en": "Dark Fox Rift — Bypassing First-Hit Mitigation with Multi-Hit & Indirect Chains (Global)",
            "zh": "暗白藏主区域 — 突破首段减伤与后续增伤爆发阵容（国际服）",
        },
        "desc": {
            "vi": "Quái và Thủ Lĩnh Vùng Bạch Hồ giảm mạnh sát thương của nhịp đánh đầu tiên nhưng lại nhận thêm sát thương ở các đoạn kế tiếp. Các chủ lực đa đoạn kèm độc Thổ Tri Thù (Cát Diệp, Thiên Chiếu) hoặc nổ ấn gián tiếp (Không Tướng Diện Linh Khí + Thực Linh) sẽ đạt sát thương đột biến.",
            "en": "Dark Fox enemies heavily dampen the first hit of each action while taking amplified damage on subsequent hits. Multi-hit carries with Tsuchigumo (Kuzunoha, Amaterasu) and indirect Feast chains (Void Menreiki + Shokurei) exploit this for massive records.",
            "zh": "暗白藏主区域具有“首段伤害大幅衰减、后续段数伤害递增”的特殊机制；采用多段连击配土蜘蛛（葛叶、天照）或空面+食灵间伤套娃体系可打出爆炸输出。",
        },
        "gimmick_tag": {"vi": "Giảm Đòn Đầu • Tăng Đòn Sau", "en": "1st-Hit Dampen • Multi-Hit Boost", "zh": "首段减伤 · 后续递增"},
        "search_aliases": "vung bach ho am bach tang chu ho ly dark fox hakuzosu rift giam sat thuong don dau",
        "rules": [
            {
                "vi": "Tuyệt đối tránh dùng tướng dồn sát thương đơn đoạn duy nhất (1 hit): đòn 1 hit sẽ bị lớp hộ thuẫn Bạch Hồ cắt giảm nặng nề.",
                "en": "Never run single-hit 1-shot carries in Dark Fox: single-hit nukes lose most of their damage to the first-hit mitigation barrier.",
                "zh": "切忌使用单段核爆主C攻打白藏主区域，单段伤害会被首段减伤机制大幅吞没。",
            },
            {
                "vi": "Luôn kẹp bộ 2 món Thổ Tri Thù trên chủ lực đa đoạn (Cát Diệp, Thiên Chiếu, Tẫn Thiên): các nhịp đánh sau vừa được khuếch đại vừa tích đầy độc nổ Thổ Tri Thù cuối lượt.",
                "en": "Always pair 2-piece Tsuchigumo on multi-hit carries (Kuzunoha, Amaterasu, SP Tamamo) so ramped follow-up hits stack massive Tsuchigumo poison.",
                "zh": "多段主C务必携带土蜘蛛两件套，吃满后续段数增伤的同时叠出巨额土蜘蛛毒伤。",
            },
            {
                "vi": "Khi đánh Thủ Lĩnh Bạch Hồ đơn mục tiêu, hệ Không Tướng Diện Linh Khí + Thực Linh + Tiểu Tụ Chi Thủ bỏ qua hoàn toàn nhược điểm đòn đầu và nổ mốc 100M–170M rất dễ.",
                "en": "Against the Dark Fox Chief Boss, Void Menreiki + Shokurei + Kosode no Te bypasses first-hit dampening via delayed indirect mask & feast detonations for 100M–170M.",
                "zh": "攻坚白藏主首领时，空面+食灵+小袖的延迟记录爆发完全不受首段衰减限制，轻松破亿。",
            },
        ],
        "modes": [
            {
                "mode_key": "fox_kuzunoha_multihit",
                "badge": {"vi": "Kỷ Lục 170M • Tự Động", "en": "170M Record • Full Auto", "zh": "1.7亿纪录 · 全自动"},
                "title": {
                    "vi": "Phương Án 1: Cát Diệp Hải Nguyệt / Ẩn Niệm + Thổ Tri Thù Xuyên Giáp Bạch Hồ",
                    "en": "Tier 1: Kuzunoha Sea Moon / Possessor + Tsuchigumo Multi-Stage Ramp",
                    "zh": "方案一：葛叶海月 / 隐念 + 土蜘蛛多段递增流",
                },
                "subtitle": {
                    "vi": "Tận dụng trọn vẹn nội tại tăng sát thương các nhịp sau của Vùng Bạch Hồ để lập kỷ lục 170M sát thương",
                    "en": "Exploits Dark Fox's follow-up hit amplification for 170M full-auto Deputy & Chief clears",
                    "zh": "完美契合白藏主后续段数增伤机制，3分钟实战高达1.7亿伤害",
                },
                "stages": [
                    {
                        "stage_key": "fox_chief_deputy",
                        "floor_badge": {"vi": "Thủ Lĩnh & Phó Tướng Bạch Hồ", "en": "Fox Chief & Deputy", "zh": "白藏主首领 & 副将"},
                        "time_badge": {"vi": "120M–170M / 3 phút", "en": "120M–170M / 3m", "zh": "1.2亿～1.7亿 / 3分钟"},
                        "mechanic_note": {
                            "vi": "Mỗi chuỗi hồ hỏa liên kích của Cát Diệp càng về cuối càng được Vùng Bạch Hồ cộng dồn sát thương, kéo độc Thổ Tri Thù nổ cực lớn.",
                            "en": "Kuzunoha's multi-hit foxfire flurries ramp harder with every hit inside Dark Fox, feeding huge Tsuchigumo detonations.",
                            "zh": "葛叶多段狐火连击吃满白藏主后续增伤加成，配合土蜘蛛毒伤轻松单吃困难副将与首领。",
                        },
                        "team": team_kuzunoha_solo_carry(
                            bvid="BV16kADzqEbZ",
                            author="真的亏麻了_",
                            code="|TA|0d83ad5f68548b56e37fd18ab997ac64",
                        ),
                    },
                    {
                        "stage_key": "fox_elite_multihit",
                        "floor_badge": {"vi": "Tinh Anh Bạch Hồ (Đa Đoạn 13s)", "en": "Fox Elites (13s Multi-Hit)", "zh": "白藏主精英（13秒多段）"},
                        "time_badge": {"vi": "13s–18s • 6M–12M", "en": "13s–18s • 6M–12M", "zh": "13～18秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Long Ngâm Linh Lộc xả mưa tiễn đa đoạn phá nát lớp giảm thương đòn đầu ngay ở hit thứ 1, mở đường cho các hit sau và Thiên Chiếu quét sạch.",
                            "en": "Dragonchant Suzuka's multi-hit volley strips the first-hit dampener instantly on hit 1 so hits 2+ and Amaterasu deal full amplified burst.",
                            "zh": "龙吟铃鹿御前首段破除减伤层，后续多段与天照追击吃满增伤瞬间清场。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(),
                    },
                ],
            },
            {
                "mode_key": "fox_indirect_doll",
                "badge": {"vi": "Đơn Thể Kinh Điển • 100M+", "en": "Classic Boss Nuker • 100M+", "zh": "经典套娃 · 首领破亿"},
                "title": {
                    "vi": "Phương Án 2: Không Tướng Diện Linh Khí + Thực Linh + Tiểu Tụ Chi Thủ (0% Crit)",
                    "en": "Tier 2: Void Menreiki + Shokurei + Kosode no Te Indirect Nuke (0% CRIT)",
                    "zh": "方案二：空相面灵气 + 食灵 + 小袖之手零暴套娃流",
                },
                "subtitle": {
                    "vi": "Sát thương gián tiếp nổ theo chuỗi ghi nhận của Mặt Nạ & Bữa Tiệc, không cần thức thần 2026",
                    "en": "Delayed indirect Mask & Feast explosions bypass 1st-hit mitigation with zero 2026 units required",
                    "zh": "依靠一线目与飨食延迟结算炸穿白藏主首领，无需任何新式神",
                },
                "stages": [
                    {
                        "stage_key": "fox_menreiki_chief",
                        "floor_badge": {"vi": "Thủ Lĩnh Bạch Hồ (Đánh Dấu Đỏ)", "en": "Fox Chief Boss (Red Mark)", "zh": "白藏主首领（红标主怪）"},
                        "time_badge": {"vi": "100M+ / 2p50s", "en": "100M+ / 2m50s", "zh": "1亿+ / 2分50秒"},
                        "mechanic_note": {
                            "vi": "Bấm dấu đỏ vào Thủ Lĩnh Bạch Hồ để Tiểu Tụ Chi Thủ nối kim chỉ và Đế Thích Thiên cắm Kim Liên chuẩn xác 100%.",
                            "en": "Place a Red Mark on the Dark Fox Chief Boss so Kosode no Te's needle and Taishakuten's Golden Lotus lock onto the boss.",
                            "zh": "开局红标白藏主首领，确保小袖连线与帝释天金莲精准挂在主怪身上。",
                        },
                        "team": team_sp_menreiki_indirect_boss(
                            bvid="BV1Vb4y1u7CP",
                            author="小野GC",
                            code="|TA|234ba200048667b3437c2e4711927ca6",
                            use_kosode=True,
                        ),
                    },
                ],
            },
        ],
    },
    # 4. DARK LEOPARD REALM (黑豹暗域)
    {
        "key": "leopard",
        "order": 4,
        "kind": "realm",
        "boss_cn": "入殓师",
        "boss_heroid": 321,
        "boss_avatar": "/cdn-img/shishen/321.png",
        "est_time": {"vi": "Phản Kích & Băng", "en": "Counter & Freeze", "zh": "高频反击 · 冰冻"},
        "short_name": {"vi": "Vùng Hắc Báo", "en": "Dark Leopard", "zh": "暗黑豹区域"},
        "title": {
            "vi": "Vùng Ám Hắc Báo — Khắc Chế Phản Kích Liên Hoàn & Quái Phụ Khống Chế (Global)",
            "en": "Dark Leopard Rift — Shutting Down Counterattacks & Crowd-Control Adds (Global)",
            "zh": "暗黑豹区域 — 封锁高频反击与控制小怪高分阵容（国际服）",
        },
        "desc": {
            "vi": "Vùng Hắc Báo nổi tiếng khó chịu với cơ chế phản kích liên tục làm trôi thời gian kèm các Phó Tướng/Tinh Anh như Nhập Liễm Sư, Tuyết Đồng Tử gây đóng băng ngược. Khống chế cứng quái phụ ngay đầu trận (Thanh Cơ Tuyết U Hồn hoặc Y Tà Na Mỹ Nguyên Hưng Tự tốc cao) kèm Thận Khí Lâu là chìa khóa.",
            "en": "Dark Leopard punishes unprotected teams with relentless counter-animations and freezing Deputies/Elites (Okuribito, Yuki Doji). Lock down adds before they move using Snow Spirit Kiyohime or high-SPD Bell-Haunt Izanami plus Shinkirou 2-piece shields.",
            "zh": "暗黑豹区域带有高频反击机制，且入殓师、雪童子等副将/精英极易反手冰冻控场拖慢节奏；通过高速雪幽魂清姬或元兴寺那美先手控死小怪，配合蜃气楼两件套即可稳如泰山。",
        },
        "gimmick_tag": {"vi": "Phản Kích & Đóng Băng Ngược", "en": "Counterattacks & Enemy Freeze", "zh": "高频反击 · 敌方冰冻"},
        "search_aliases": "vung hac bao am hac bao bao den dark leopard panther nhap liem su phan kich",
        "rules": [
            {
                "vi": "Khóa chết quái phụ trước tốc 135: Quái Tinh Anh (như Khiêu Khiêu Ca Ca / Tuyết Đồng Tử) ở Hắc Báo có tốc ~135, nên khống chế của ta (Thanh Cơ / Y Tà Na Mỹ) bắt buộc có Tốc > 190 để đi trước và khóa cứng chúng.",
                "en": "Outspeed 135-SPD Leopard adds: Elite/Deputy minions act around 135 SPD, so keep Kiyohime or Izanami > 190 SPD to freeze or petrify them before they ever counter.",
                "zh": "快过135速黑豹小怪：精英跳跳哥哥与副将随从速度约135，清姬或伊邪那美保持190+高速即可先手控死免受反击干扰。",
            },
            {
                "vi": "Lưu ý riêng cho Phó Tướng Hắc Báo: Phó Tướng Hắc Báo có nhiều hiệu ứng khống chế, KHÔNG nên mang đội Không Tướng Diện Linh Khí không có giải khống vào Phó Tướng này—hãy dùng hệ Tuyết Ngự Tiền đóng băng hoặc hệ Thiên Chiếu/Bình Tướng Môn có Y Tà Na Mỹ.",
                "en": "Dark Leopard Deputy warning: Avoid running cleanseless SP Menreiki teams against the Leopard Deputy's heavy CC—use Yuki Gozen Freeze or Izanami + Amaterasu/Masakado instead.",
                "zh": "黑豹副将避坑：黑豹副将控制极多，传统无驱散空面队容易被控断节奏，优先使用雪御前冰冻队或带元兴寺那美的天照/平将门体系。",
            },
            {
                "vi": "Trang bị bộ 2 món Thận Khí Lâu cho hỗ trợ chủ chốt (Thần Vô Nguyệt) để miễn nhiễm hoàn toàn nhịp đóng băng/choáng bất ngờ từ Thủ Lĩnh.",
                "en": "Equip 2-piece Shinkirou on key supports (Kannazuki) to block stray Boss freeze/stun procs automatically.",
                "zh": "关键辅助携带蜃气楼两件套，完美抵挡首领偶发的控制技能。",
            },
        ],
        "modes": [
            {
                "mode_key": "leopard_yuki_freeze",
                "badge": {"vi": "Đóng Băng Tuyệt Đối • 80M/100s", "en": "Total Freeze Lock • 80M/100s", "zh": "冰封零反击 · 100秒8000万"},
                "title": {
                    "vi": "Phương Án 1: Tuyết Ngự Tiền + Thanh Cơ Tuyết U Hồn + Sửu Thời Chi Nữ",
                    "en": "Tier 1: Yuki Gozen + Snow Spirit Kiyohime + Ushi no Toki Freeze Nuke",
                    "zh": "方案一：雪御前 + 雪幽魂清姬 + 丑时之女冰封核爆流",
                },
                "subtitle": {
                    "vi": "Đóng băng cứng toàn bộ quái Hắc Báo (0 phản kích tốn giờ) đồng thời kích nổ sát thương phá băng cực đại",
                    "en": "Freezes every Leopard minion solid (zero time-wasting counter animations) while triggering massive ice-shatter damage",
                    "zh": "全场小怪冰封零反击零耗时，精英18秒1300万、首领100秒8000万",
                },
                "stages": [
                    {
                        "stage_key": "leopard_yuki_all",
                        "floor_badge": {"vi": "Tinh Anh (18s) • Phó Tướng • Thủ Lĩnh", "en": "Elite (18s) • Deputy • Chief", "zh": "精英(18秒) · 副将 · 首领"},
                        "time_badge": {"vi": "18s 13M • 100s 80M", "en": "18s 13M • 100s 80M", "zh": "18秒1300万 · 100秒8000万"},
                        "mechanic_note": {
                            "vi": "Quái phụ bị Thanh Cơ đóng băng cứng sẽ đứng im 100% không thể nhảy phản kích, tiết kiệm hàng chục giây hoạt ảnh ở Vùng Hắc Báo.",
                            "en": "Frozen Leopard minions cannot trigger counterattack animations, saving dozens of seconds across the encounter.",
                            "zh": "被清姬雪幽魂冻住的黑豹小怪无法触发反击动画，大幅节省通关时间并拉满雪御前输出。",
                        },
                        "team": team_yuki_gozen_freeze_burst(),
                    },
                ],
            },
            {
                "mode_key": "leopard_izanami_auto",
                "badge": {"vi": "Tự Động 100% • Bền Bỉ", "en": "100% Full Auto • Rock-Solid", "zh": "全自动控场 · 稳健通吃"},
                "title": {
                    "vi": "Phương Án 2: Y Tà Na Mỹ Tốc > 195 Khóa Quái + Thiên Chiếu / Bình Tướng Môn Dọn Sạch",
                    "en": "Tier 2: >195 SPD Izanami Control + Amaterasu / Masakado Auto Sweep",
                    "zh": "方案二：高速元兴寺那美控场 + 天照 / 平将门全自动清场",
                },
                "subtitle": {
                    "vi": "Không cần bấm chuyển dấu đỏ Rối rơm, treo Tự Động 100% quét bay quái phản kích trước khi chúng kịp cử động",
                    "en": "Zero manual Straw Doll targeting—100% Full Auto deletes counter-mobs before they ever act",
                    "zh": "无需手动切草人红标，全程挂机压制黑豹反击怪",
                },
                "stages": [
                    {
                        "stage_key": "leopard_ama_auto",
                        "floor_badge": {"vi": "Tự Động Quốc Dân (Thiên Chiếu)", "en": "Universal Auto (Amaterasu)", "zh": "国民全自动（天照）"},
                        "time_badge": {"vi": "75M–110M • Tự Động", "en": "75M–110M • Full Auto", "zh": "7500万～1.1亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Y Tà Na Mỹ tốc > 192 áp Hủy Diệt & khống chế Nguyên Hưng Tự ngay đầu trận, Thiên Chiếu quét bốc hơi toàn bộ quái phụ Hắc Báo trong 1–2 nhịp.",
                            "en": "Izanami (>192 SPD) lands AoE CC + DEF shred on turn 1 while Amaterasu deletes every counter-minion in 1–2 sweeps.",
                            "zh": "192+速伊邪那美先手控住全场随从，天照一至两轮群攻直接清空反击小怪。",
                        },
                        "team": team_amaterasu_4realm_classic(bvid="BV1uhzSBXEtH", author="yys雪子"),
                    },
                    {
                        "stage_key": "leopard_masakado_auto",
                        "floor_badge": {"vi": "Tự Động Đỉnh Cao (Bình Tướng Môn)", "en": "Top Meta Auto (Masakado)", "zh": "顶配全自动（平将门）"},
                        "time_badge": {"vi": "90M–140M • Tự Động", "en": "90M–140M • Full Auto", "zh": "9000万～1.4亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Thần Vô Nguyệt mang sẵn 2 món Thận Khí Lâu bảo đảm chuỗi hồi lửa không bao giờ bị Phó Tướng Hắc Báo đóng băng.",
                            "en": "Kannazuki's 2-piece Shinkirou shield prevents Leopard Deputies from ever interrupting your Orb engine.",
                            "zh": "神无月自带蜃气楼两件套防冰冻，平将门高爆发迅速清光反击随从。",
                        },
                        "team": team_masakado_kannazuki_universal(),
                    },
                ],
            },
        ],
    },
    # 5. DARK PEACOCK REALM (孔雀暗域)
    {
        "key": "peacock",
        "order": 5,
        "kind": "realm",
        "boss_cn": "孔雀明王",
        "boss_heroid": 550,
        "boss_avatar": "/cdn-img/shishen/550.png",
        "est_time": {"vi": "Xóa Buff Có Lợi", "en": "Buff Dispel", "zh": "驱散增益转化"},
        "short_name": {"vi": "Vùng Khổng Tước", "en": "Dark Peacock", "zh": "暗孔雀区域"},
        "title": {
            "vi": "Vùng Ám Khổng Tước — Khắc Chế Cơ Chế Xóa Buff Có Lợi & Chuyển Hóa (Global)",
            "en": "Dark Peacock Rift — Countering Beneficial Buff Dispel & Conversion (Global)",
            "zh": "暗孔雀区域 — 应对增益驱散机制与结界特攻阵容（国际服）",
        },
        "desc": {
            "vi": "Khu vực Ám Khổng Tước liên tục xua đuổi các trạng thái Buff thông thường trên người phe ta. Sử dụng các thức thần tăng sức mạnh qua Kết Giới, Ấn Ký hoặc Nội Tại không thể xóa (Khổng Tước Minh Vương, Thiên Chiếu, Long Ngâm Linh Lộc, Vân Gian Bất Kiến Nhạc, Nhân Phiên) giúp giữ 100% sát thương.",
            "en": "Dark Peacock strips conventional removable buffs from your allies. Counter effortlessly with unstrippable Realms, Imprints, and Passives (Kujaku-Myoo, Amaterasu, Dragonchant Suzuka, Cloudpeak Fukengaku, Inaba Kaguya).",
            "zh": "暗孔雀区域会频繁驱散我方常规增益状态；依靠不可驱散的结界、印记与被动增伤体系（孔雀明王、天照、龙吟铃鹿、云间不见岳、因幡）即可保持100%满火力。",
        },
        "gimmick_tag": {"vi": "Xóa Buff Thường • Cần Kết Giới", "en": "Strips Buffs • Use Realms", "zh": "驱散常规Buff · 结界免疫"},
        "search_aliases": "vung khong tuoc am khong tuoc dark peacock kujaku rift xoa buff",
        "rules": [
            {
                "vi": "Ưu tiên Kết Giới & Ấn không thể xóa: Kết giới Khổng Tước Vũ, Nguyện Lực Nhân Phiên, núi Bất Kiến Nhạc và Phù Chú • Diệt / Kim Liên gắn bên phía kẻ địch hoàn toàn miễn nhiễm với đòn xóa buff của Khổng Tước.",
                "en": "Use unstrippable Realms & enemy-side debuffs: Plumage Realm, Inaba Wish Power, Fukengaku's mountain aura, and Seimei's Amulet: Death on enemies cannot be dispelled by Dark Peacock.",
                "zh": "优先结界与敌方易伤乘区：孔雀结界、因幡愿力、不见岳山行结界以及挂在敌方身上的符咒·灭均不会被孔雀驱散。",
            },
            {
                "vi": "Mẹo đắp ngự Khổng Tước Minh Vương siêu lời chỉ số: Chỉ cần đắp ~60% Chí Mạng trên bảng ngự hồn (tự lên 100% Chí Mạng khi mở Kết Giới), giúp dồn tới 300%–330% ST Chí Mạng rất nhẹ nhàng.",
                "en": "Kujaku-Myoo 60% CRIT shortcut: Build only ~60% CRIT Rate on her Soul sheet (her Realm grants the remaining +40% CRIT), freeing massive rolls for 300%–330% CRIT DMG.",
                "zh": "孔雀明王60%暴击省词条技巧：展开结界自带最高40%暴击提升，面板仅需60%暴击即可满暴，轻松堆出300%+高爆伤。",
            },
            {
                "vi": "Ở các Hội Top dọn Tinh Anh Khổng Tước dưới 15 giây, cặp Long Ngâm Linh Lộc Ngự Tiền + Thiên Chiếu xuyên phá mọi lớp phòng ngự mà không cần tích buff dài dòng.",
                "en": "In fast Guilds clearing Peacock Elites under 15s, Dragonchant Suzuka + Amaterasu delivers instant raw multiplier damage with zero ramp-up buffs to strip.",
                "zh": "顺位寮15秒内速抢孔雀精英时，龙吟铃鹿+天照无需暖机叠Buff，开局直接打满面板爆发。",
            },
        ],
        "modes": [
            {
                "mode_key": "peacock_kujaku_realm",
                "badge": {"vi": "Đặc Công Khổng Tước • 60% Crit", "en": "Peacock Specialist • 60% CRIT", "zh": "孔雀特攻 · 60%暴击满伤"},
                "title": {
                    "vi": "Phương Án 1: Khổng Tước Minh Vương (60% Chí Mạng) + Nguyên Lại Quang + Kết Giới Bất Hoại",
                    "en": "Tier 1: Kujaku-Myoo (60% CRIT Build) + Minamoto no Yorimitsu Unstrippable Realm",
                    "zh": "方案一：孔雀明王（60%暴击）+ 源赖光不可驱散结界流",
                },
                "subtitle": {
                    "vi": "Kết giới lông vũ không thể bị xóa, mưa sát thương đa đoạn dọn sạch cả quái phụ lẫn Thủ Lĩnh Khổng Tước",
                    "en": "Unstrippable Plumage Realm unleashes multi-hit feather storms across adds and the Peacock Chief Boss",
                    "zh": "结界增益免疫驱散，多段翎羽清杂与攻坚兼备",
                },
                "stages": [
                    {
                        "stage_key": "peacock_kujaku_all",
                        "floor_badge": {"vi": "Thủ Lĩnh • Phó Tướng • Tinh Anh", "en": "Chief • Deputy • Elite", "zh": "孔雀首领 · 副将 · 精英"},
                        "time_badge": {"vi": "80M–115M • Dễ Đắp Ngự", "en": "80M–115M • Easy Build", "zh": "8000万～1.15亿 · 易成型"},
                        "mechanic_note": {
                            "vi": "Y Tà Na Mỹ khóa cứng quái nhỏ giúp bộ Minh Ốc (+45% sát thương lên mục tiêu bị khống chế) kích hoạt trọn vẹn trên toàn bộ quái vệ tinh.",
                            "en": "Izanami immobilizes adds so House Imp (+45% DMG vs controlled foes) activates across the wave while Tsuchigumo melts the Boss.",
                            "zh": "伊邪那美控住随从触发鸣屋高额增伤，配合土蜘蛛毒伤快速压低首领血线。",
                        },
                        "team": team_kujaku_peacock_specialist(),
                    },
                ],
            },
            {
                "mode_key": "peacock_burst_2026",
                "badge": {"vi": "Tốc Chiến Hội Top • 2026", "en": "Top-Guild Blitz • 2026", "zh": "顺位寮抢伤 · 2026主流"},
                "title": {
                    "vi": "Phương Án 2: Long Ngâm Linh Lộc 13s Cướp Tinh Anh & Bình Tướng Môn Công Phá Thủ Lĩnh",
                    "en": "Tier 2: 13s Dragonchant Suzuka Elite Blitz & Taira no Masakado Boss Cleave",
                    "zh": "方案二：龙吟铃鹿13秒抢精英 & 平将门首领全自动攻坚",
                },
                "subtitle": {
                    "vi": "Sử dụng toàn bộ sát thương trực diện từ Ấn kết giới không thể bị Vùng Khổng Tước xóa bỏ",
                    "en": "Pure unstrippable field & passive multipliers that ignore Dark Peacock's buff dispel",
                    "zh": "全程依托不可驱散印记与结界输出，无视孔雀驱散机制",
                },
                "stages": [
                    {
                        "stage_key": "peacock_suzuka_elite",
                        "floor_badge": {"vi": "Tinh Anh Khổng Tước (13s–18s)", "en": "Peacock Elites (13s–18s)", "zh": "孔雀精英（13～18秒抢伤）"},
                        "time_badge": {"vi": "13s–18s • 6M–12M", "en": "13s–18s • 6M–12M", "zh": "13～18秒 · 600万～1200万"},
                        "mechanic_note": {
                            "vi": "Hai chủ lực đa đoạn bậc S (Long Ngâm Linh Lộc + Thiên Chiếu) dội sát thương dứt điểm ngay lượt đầu tiên trước khi quái kịp xóa buff.",
                            "en": "Dual S-tier AoE carries (Dragonchant Suzuka + Amaterasu) unload full burst on Turn 1 before enemies can dispel anything.",
                            "zh": "SP铃鹿+天照开局首轮直接倾泻全部多段爆发，小怪来不及驱散即被清场。",
                        },
                        "team": team_suzuka_amaterasu_elite_13s(bvid="BV1BhyRz1Eze", author="魷魚的葉洄老師"),
                    },
                    {
                        "stage_key": "peacock_masakado_chief",
                        "floor_badge": {"vi": "Thủ Lĩnh & Phó Tướng Khổng Tước", "en": "Peacock Chief & Deputy", "zh": "孔雀首领 & 副将"},
                        "time_badge": {"vi": "85M–135M • Tự Động", "en": "85M–135M • Full Auto", "zh": "8500万～1.35亿 · 全自动"},
                        "mechanic_note": {
                            "vi": "Ấn kết duyên của Phường Nguyện Duyên, núi Vân Gian Bất Kiến Nhạc và Phù Chú • Diệt đều không thể bị xóa, giữ trọn 100% sát thương cho Bình Tướng Môn.",
                            "en": "Bondweaver's bond mark, Cloudpeak's mountain field, and Seimei's Amulet: Death are all unstrippable, preserving 100% of Masakado's output.",
                            "zh": "SP缘结缘印记、云间不见岳结界与晴明灭均不可驱散，平将门全程满额输出。",
                        },
                        "team": team_masakado_kannazuki_universal(),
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
    json.dump(RIFT_REGIONS, f, ensure_ascii=False)
    f.write(";\n")

total_modes = sum(len(r["modes"]) for r in RIFT_REGIONS)
total_stages = sum(len(m["stages"]) for r in RIFT_REGIONS for m in r["modes"])
print(
    f"[OK] Built {len(RIFT_REGIONS)} Rift Boss regions | {total_modes} presets | {total_stages} target stages -> {OUT_JS_PATH} & {OUT_JSON_PATH}"
)
