# -*- coding: utf-8 -*-
"""
Builds and strictly validates the Onmyoji Global Saturday Boss Defense Compendium (10:00 – 23:00 Saturday EST):
  1. defense_universal : 1-Team Full Auto & 6-Shikigami Zero-Conflict All-3-Bosses Guide
  2. plunderer_defense : Boss 1 — Plunderer Imp / Minh Giới Tiểu Quỷ (70% Anti-AoE Split & 30% True Body)
  3. tesso_defense     : Boss 2 — Coin Spirit / Tham Lam Thiết Thử (Buffed SP Suzuka 79s 24.74M & Kujaku 60% CRIT)
  4. nian_defense      : Boss 3 — Hungry Nian Beast / Đói Khát Niên Thú (60s Susanoo Blitz & Anti-Freeze SP Kinnara)

100% Global-Server Ready, Pure 3-Language VI / EN / ZH into:
  - public/boss_defense_data.js        (window.ONMYOJI_BOSS_DEFENSE)
  - public/data/boss_defense_i18n.json (for MongoDB Atlas `boss_defense` collection & REST API)
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_DIR = os.path.join(ROOT, "public")
HUB_PATH = os.path.join(PUBLIC_DIR, "data", "hub_i18n.json")

with open(HUB_PATH, encoding="utf-8") as f:
    HUB = json.load(f)

HERO_BY_CN = {h["name"]["zh"]: h for h in HUB["shikigami"]}

# Strict Global-Server Released Shikigami Allowlist for Saturday Boss Defense
GLOBAL_RELEASED_ALLOWLIST = {
    "龙吟铃鹿御前",
    "天照",
    "卑弥呼",
    "食灵",
    "思金神",
    "因幡辉夜姬",
    "伊邪那美",
    "孔雀明王",
    "八岐大蛇",
    "鬼王酒吞童子",
    "丑时之女",
    "祸津神",
    "须佐之男",
    "不见岳",
    "云间不见岳",
    "纺愿缘结神",
    "瑶音紧那罗",
    "晨晖惠比寿",
    "平将门",
    "神无月",
    "千姬",
    "鲸汐千姬",
    "空相面灵气",
    "帝释天",
    "心狩鬼女红叶",
    "葛叶",
}

for ck in GLOBAL_RELEASED_ALLOWLIST:
    assert ck in HERO_BY_CN, f"Missing Shikigami in hub_i18n.json: {ck}"

S = {
    "shadow": "/local-assets/soul_icons/shadow.png",
    "odokuro": "/local-assets/soul_icons/odokuro.png",
    "azure": "/local-assets/soul_icons/azure_basan.png",
    "sea_moon": "/local-assets/soul_icons/sea_moon.png",
    "possessor": "/local-assets/soul_icons/possessor.png",
    "kyokotsu": "/local-assets/soul_icons/kyokotsu.png",
    "songstress": "/local-assets/soul_icons/songstress.png",
    "tomb_guard": "/local-assets/soul_icons/tomb_guard.png",
    "wispzoa": "/local-assets/soul_icons/wispzoa.png",
    "nuribotoke": "/local-assets/soul_icons/nuribotoke.png",
    "tsuchigumo": "/local-assets/soul_icons/tsuchigumo.png",
    "shinkirou": "/local-assets/soul_icons/shinkirou.png",
    "merrow": "/local-assets/soul_icons/merrow.png",
    "abura_akago": "/local-assets/soul_icons/abura_akago.png",
    "prosperity_arrow": "/local-assets/soul_icons/prosperity_arrow.png",
    "dangler": "/local-assets/soul_icons/dangler.png",
    "ame_no_habakiri": "/cdn-img/suit/300095.png",
    "one_leaf": "/cdn-img/suit/300055.png",
}

for s_key, s_url in S.items():
    disk_p = os.path.join(PUBLIC_DIR, s_url.lstrip("/").replace("/", os.sep))
    assert os.path.isfile(disk_p), f"Missing soul icon file on disk: {s_key} -> {disk_p}"

CHAMPIONS = {
    "yorimitsu_shred": {
        "key": "yorimitsu",
        "spd": 142,
        "avatar_url": "/assets/champions/ingame_skills/O5a.jpg",
        "name": {"vi": "Nguyên Lại Quang", "en": "Minamoto no Yorimitsu", "zh": "源赖光"},
        "role_tag": {
            "vi": "Tốc 142 • Khóa Quỷ Thần Chi Sách (-175 Thủ Quái Boss Defense)",
            "en": "SPD 142 • Lock Weaponized Demon (-175 Boss Defense DEF)",
            "zh": "142速 · 锁定鬼神之策（退治怪176防直接减175防）",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O5skill4.png",
                "name": {"vi": "Quỷ Thần Chi Sách", "en": "Weaponized Demon", "zh": "鬼神之策"},
                "kind": {"vi": "Khóa kỹ năng • -175 Thủ", "en": "Lock Skill • -175 DEF", "zh": "锁定施放 · 减防协战"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O5skill5.png",
                "name": {"vi": "Huyết Chi Khế", "en": "Blood Pact", "zh": "血之契"},
                "kind": {"vi": "Tăng ST Chí Mạng", "en": "+CRIT DMG Boost", "zh": "爆发暴伤强化"},
            },
        ],
        "unequip_skill": {
            "icon_url": "/assets/champions/ingame_skills/O5skill7.png",
            "name": {"vi": "Kiếm Chi Lũy", "en": "Fortress of Blades", "zh": "剑之垒"},
            "kind": {"vi": "Tháo bỏ để không tốn hoạt ảnh", "en": "Unequip to Save Animation", "zh": "务必卸下避免浪费动画"},
        },
    },
    "kagura_storm": {
        "key": "kagura",
        "spd": 128,
        "avatar_url": "/assets/champions/ingame_skills/O2a.jpg",
        "name": {"vi": "Thần Nhạc", "en": "Kagura", "zh": "神乐"},
        "role_tag": {
            "vi": "Tốc 128 • Khóa Thông Linh Tật Phong (Nhường Lượt Kép Cho Chủ Lực)",
            "en": "SPD 128 • Lock Channel: Storm (Extra Turn + ATK for Carry)",
            "zh": "128速 · 锁定通灵·疾风（拉主C连轰两轮）",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O2skill7.png",
                "name": {"vi": "Thông Linh • Tật Phong", "en": "Channel: Storm", "zh": "通灵·疾风"},
                "kind": {"vi": "Khóa kỹ năng • Nhường lượt", "en": "Lock Skill • Extra Turn", "zh": "锁定施放 · 立即再动"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O2skill5.png",
                "name": {"vi": "Triệu Hồi • Luyện Ngục", "en": "Summon: Purgatory", "zh": "召唤·炼狱"},
                "kind": {"vi": "Phụ trợ sát thương", "en": "Sub AoE Skill", "zh": "副技能"},
            },
        ],
    },
    "seimei_star_death": {
        "key": "seimei",
        "spd": 128,
        "avatar_url": "/assets/champions/ingame_skills/O1a.jpg",
        "name": {"vi": "An Bội Tình Minh", "en": "Abe no Seimei", "zh": "安倍晴明"},
        "role_tag": {
            "vi": "Tốc 128 • Tinh & Diệt Tối Đa Sát Thương Dài Hơi",
            "en": "SPD 128 • Star & Death Sustained Boss Multiplier",
            "zh": "128速 · 言灵·星与符咒·灭双乘区增伤",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O1skill8.png",
                "name": {"vi": "Ngôn Linh • Tinh", "en": "Spell: Star", "zh": "言灵·星"},
                "kind": {"vi": "+30% ST Toàn Đội", "en": "+30% Team DMG", "zh": "全队30%增伤"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O1skill5.png",
                "name": {"vi": "Phù Chú • Diệt", "en": "Amulet: Death", "zh": "符咒·灭"},
                "kind": {"vi": "+30% ST Địch Nhận", "en": "+30% Enemy DMG Taken", "zh": "敌方30%易伤"},
            },
        ],
    },
}

BONDLINGS = {
    "moon_rabbit_pull": {
        "icon_url": "/local-assets/bondling_icons/moon_rabbit.png",
        "name": {
            "vi": "Khế Linh Nguyệt Ma Thố (+30 Tốc & Kéo 20% Thanh Tốc)",
            "en": "Moon Rabbit Bondling (+30 SPD & +20% Move Bar Pull)",
            "zh": "月魔兔契灵（开局+30速 & 回合后拉条20%）",
        },
        "imprint_note": {
            "vi": "Tiên cơ tăng 30 Tốc cho Âm Dương Sư / Nguyên Lại Quang và kéo 20% thanh hành động cho chủ lực phía sau (Thiên Chiếu / Tu Tá), giúp vượt mặt Thiết Thử & Niên Thú hoàn hảo",
            "en": "Grants +30 SPD to your Onmyoji / Yorimitsu and pulls the next ally's Move Bar by 20% after acting, letting low-SPD Amaterasu / Susanoo outspeed Boss Defense waves",
            "zh": "先机提升阴阳师/源赖光30点速度并在行动后拉起前端友方20%行动条，让底速高攻天照与须佐无缝超车铁鼠与年兽",
        },
    },
    "tomb_guard_storm": {
        "icon_url": "/local-assets/bondling_icons/tomb_guard.png",
        "name": {
            "vi": "Khế Linh Trấn Mộ Thú (3 Tật Phong / 3 Diệt)",
            "en": "Tomb Guard Bondling (3x Storm / 3x Death)",
            "zh": "镇墓兽契灵（三疾风 / 三灭）",
        },
        "imprint_note": {
            "vi": "Ấn 3 Tật Phong cộng thêm Tấn Công lớn mỗi khi Thần Nhạc nhường lượt cho Tu Tá / Thiên Chiếu, tối ưu cả 3 Boss Thứ Bảy",
            "en": "3x Channel: Storm imprints stack bonus ATK whenever Kagura grants an extra turn to Susanoo or Amaterasu across all 3 Saturday Defense bosses",
            "zh": "三疾风词缀大幅强化神乐拉主C再动时的攻击加成，一套契灵通吃周六退治三大首领",
        },
    },
    "ibaraki_burst": {
        "icon_url": "/local-assets/bondling_icons/ibaraki_ball.png",
        "name": {
            "vi": "Khế Linh Tư Cầu (Tốc Kích Không Tốn Hoạt Ảnh)",
            "en": "Ibaraki Ball Bondling (Zero-Animation Burst)",
            "zh": "茨球契灵（零多余动画单点抢伤）",
        },
        "imprint_note": {
            "vi": "Không tiêu tốn giây hoạt ảnh thừa, tối ưu cho các Hội đông thành viên hạ Boss trong 60–80 giây",
            "en": "Zero wasted animation frames—ideal for competitive active Guilds where bosses melt within 60–80 seconds",
            "zh": "不占用额外出手动画，专为60～80秒速杀首领的活跃顺位寮抢伤定制",
        },
    },
}

AUTHOR_TRANSLATIONS = {
    "惰落珈百璃": {
        "vi": "Đọa Lạc Già Bách Ly (Bilibili)",
        "en": "Duoluo Jiabaili (Bilibili)",
        "zh": "惰落珈百璃",
    },
    "术介爱喝茶": {
        "vi": "Thuật Giới Ái Hát Trà (Bilibili)",
        "en": "Shujie Ai Hecha (Bilibili)",
        "zh": "术介爱喝茶",
    },
    "快乐陈小包": {
        "vi": "Khoái Lạc Trần Tiểu Bao (Bilibili)",
        "en": "Kuaile Chen Xiaobao (Bilibili)",
        "zh": "快乐陈小包",
    },
    "小野GC": {
        "vi": "Tiểu Dã GC (Bilibili)",
        "en": "Xiaoye GC (Bilibili)",
        "zh": "小野GC",
    },
    "冬天猫yys": {
        "vi": "Đông Thiên Miêu YYS (Bilibili)",
        "en": "Dongtian Mao YYS (Bilibili)",
        "zh": "冬天猫yys",
    },
    "阿毛酱": {
        "vi": "A Mao Tương (Bilibili)",
        "en": "Amao Jiang (Bilibili)",
        "zh": "阿毛酱",
    },
}


def U(slot_num, cn_key, four_keys, two_keys, souls_i18n, stats_i18n, lock_i18n, note_i18n, is_green_mark=False):
    assert cn_key in GLOBAL_RELEASED_ALLOWLIST, f"CN-only or unverified hero blocked: {cn_key}"
    h = HERO_BY_CN[cn_key]
    four_icons = ["BROKEN" if k == "BROKEN" else S[k] for k in four_keys]
    two_icons = ["BROKEN" if k == "BROKEN" else S[k] for k in two_keys]
    return {
        "slot_num": slot_num,
        "heroid": h["heroid"],
        "cn_key": cn_key,
        "avatar_url": h["avatar_url"],
        "name": h["name"],
        "is_green_mark": is_green_mark,
        "four_icons": four_icons,
        "two_icons": two_icons,
        "souls": souls_i18n,
        "stats": stats_i18n,
        "skill_lock": lock_i18n,
        "note": note_i18n,
    }


REGIONS = [
    # =========================================================================
    # 1. 1-TEAM / 6-HERO ALL-3-BOSSES UNIVERSAL (Thứ 7: 10:00 – 23:00 EST)
    # =========================================================================
    {
        "key": "defense_universal",
        "order": 1,
        "kind": "universal",
        "boss_cn": "平将门",
        "boss_heroid": 0,
        "boss_avatar": "/assets/icons/boss_defense_icon.png",
        "est_time": {
            "vi": "Thứ 7: 10:00 – 23:00 Máy Chủ",
            "en": "Saturday: 10:00 – 23:00 EST",
            "zh": "周六 10:00 – 23:00 开放",
        },
        "short_name": {
            "vi": "1 Đội Đánh Cả 3 Boss",
            "en": "All-3-Bosses Universal",
            "zh": "三首领通用一套",
        },
        "title": {
            "vi": "Boss Defense (Thứ 7: 10:00 – 23:00) — Giáo Án 1 Đội / 6 Tướng Đánh Thông Cả 3 Boss Không Đổi Ngự (Global)",
            "en": "Boss Defense (Saturday 10:00 – 23:00 EST) — Zero-Swap Full Auto & 6-Hero All-3-Bosses Guide (Global)",
            "zh": "阴阳寮首领退治（周六 10:00 – 23:00）— 一套到底全自动挂机2200万 & 6式神通吃三首领（国际服适配）",
        },
        "desc": {
            "vi": "Mở vào Thứ 7 hàng tuần (10:00 – 23:00 giờ máy chủ EST, tức 22:00 tối Thứ 7 – 11:00 trưa Chủ Nhật giờ VN theo lịch Hội Trưởng hẹn). Khi 3 đợt Minh Giới Tiểu Quỷ • Thiết Thử • Niên Thú ra liên tiếp không kịp đổi ngự, đây là các phương án thông cả 3 Boss mượt nhất trên máy chủ Global!",
            "en": "Available every Saturday (10:00 – 23:00 Server Time EST, started at your Guild Officer's scheduled slot). Since Plunderer Imp, Coin Spirit, and Nian Beast spawn back-to-back, these presets let you conquer all 3 waves with zero Soul swapping on Global!",
            "zh": "每周六 10:00 – 23:00 美东时间由会长预约开启。针对冥界小鬼、铁鼠、年兽三关连打节奏，提供国际服100%可用的单队全自动到底方案与6式神单位置秒切方案！",
        },
        "gimmick_tag": {
            "vi": "Thứ 7 (10:00–23:00) • Thông Cả 3 Boss",
            "en": "Sat 10:00–23:00 • All 3 Bosses",
            "zh": "周六退治三关连打 · 免换御魂",
        },
        "search_aliases": "boss defense boss defender thu 7 saturday 10:00 23:00 thu linh thoai tri 3 boss hoi universal black ghost greedy tesso hungry nen binh tuong mon than vo nguyet thien chieu tu ta",
        "rules": [
            {
                "vi": "Khung giờ Boss Defense trên Global: Mở Thứ 7 từ 10:00 đến 23:00 Giờ Máy Chủ EST (tương ứng 22:00 tối Thứ 7 đến 11:00 trưa Chủ Nhật Giờ Việt Nam, bắt đầu đúng giờ Hội Trưởng / Phó Hội đã cài đặt).",
                "en": "Global Boss Defense window: Saturdays from 10:00 to 23:00 Server Time EST (22:00 Saturday to 11:00 Sunday Vietnam Time, launching at the exact hour scheduled by your Guild Leader or Officers).",
                "zh": "国际服首领退治开放窗口：每周六服务器时间 10:00 至 23:00 美东（越南时间周六22:00至周日11:00，具体开战整点由寮管理预约设定）。",
            },
            {
                "vi": "Cảnh báo quan trọng ở ải Minh Giới Tiểu Quỷ (70% máu tách 5 Hắc Bao Tử): Nếu Hội đánh chậm và Tiểu Quỷ kịp tách 5 Hắc Bao Tử, hãy tạm chuyển chủ lực diện rộng sang Đánh Thường hoặc dùng đội Đơn Điểm để tránh kích hoạt hồi máu ngược của Hắc Bao Tử!",
                "en": "Critical rule on Plunderer Imp's 70% HP split (5 Black Buns): Never spam AoE skills into the 5 Black Buns or they will heal the boss—switch your AoE carry to Basic Attack during the split or swap to Susanoo!",
                "zh": "冥界小鬼70%血量分裂（5只黑包子）防回血铁律：遇到黑包子群切忌施放群体AOE技能触发回血，可临时切普攻或单点逐个击破！",
            },
            {
                "vi": "Công thức tốc độ hệ 6 tướng (Y Tà Na Mỹ > 2× Tốc Chủ Lực): Chỉ cần Y Tà Na Mỹ đạt >260.1 tốc thì Thiên Chiếu (đánh Thiết Thử) và Tu Tá Chi Nam (đánh Tiểu Quỷ & Niên Thú) ở mốc 127 tốc sẽ tự được kéo vượt lên trên Thần Nhạc 128 tốc để ăn trọn Tật Phong!",
                "en": "2x-Speed Izanami formula for the 6-hero combo: At >260.1 SPD Izanami, a 127 SPD Amaterasu (Coin Spirit) or Susanoo (Imp & Nian) gets pulled ahead of 128 SPD Kagura automatically for Channel: Storm!",
                "zh": "6式神双切配速公式：只要一速散件那美达到 >260.1 速，127速的镇土天照与须佐即可自动超车128速神乐完美衔接疾风再动！",
            },
        ],
        "modes": [
            {
                "mode_key": "def_univ_masakado",
                "badge": {
                    "vi": "1 Đội Duy Nhất 2026 • Treo Máy 100%",
                    "en": "2026 1-Team All 3 Waves • 100% Auto",
                    "zh": "2026一套挂机到底 · 2200万+",
                },
                "title": {
                    "vi": "Phương Án 1: Bình Tướng Môn × Thần Vô Nguyệt (Hoặc Thiên Chiếu Quốc Dân) — 1 Đội Thông Trọn 3 Boss",
                    "en": "Tier 1: Taira no Masakado × Kannazuki (Or Classic Amaterasu) — Single-Team Auto All 3 Bosses",
                    "zh": "方案一：平将门 × 神无月（或国民海月天照）— 一套阵容自动挂穿三首领",
                },
                "subtitle": {
                    "vi": "Dùng nguyên bộ ngự Hiệp Gian Ám Vực / Phùng Ma, vào Boss Defense bấm Auto nhận trọn rương thưởng hạng cao",
                    "en": "Reuses your exact Rift Shadows / Encounter preset—enter Boss Defense on Full Auto for effortless top loot boxes",
                    "zh": "直接复用狭间暗域/逢魔预设，无需准备独立退治御魂即可稳定拿满高档寮奖励",
                },
                "stages": [
                    {
                        "stage_key": "def_univ_masakado_auto",
                        "floor_badge": {
                            "vi": "Đỉnh Cao 2026 (Bình Tướng Môn)",
                            "en": "2026 Meta (Taira no Masakado)",
                            "zh": "2026顶配（平将门全自动）",
                        },
                        "time_badge": {
                            "vi": "22M–26M+ • Không Đổi Đội",
                            "en": "22M–26M+ • Zero Team Swap",
                            "zh": "2200万+ · 零换阵",
                        },
                        "mechanic_note": {
                            "vi": "Thần Vô Nguyệt + Phường Nguyện Duyên cung cấp Nguyện Lực và kéo lượt liên hoàn giúp Bình Tướng Môn nổ sát thương cực mạnh ở cả ải đông quái lẫn ải 1 Boss.",
                            "en": "Kannazuki + Bondweaver Enmusubi fuel nonstop Wish Power and turn-advance so Masakado shreds both multi-mob Coin Spirit and single-target Nian/Imp waves.",
                            "zh": "神无月与纺愿缘结神双核供火拉条，让平将门在群体铁鼠与单体年兽/小鬼关卡均能首轮爆发。",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Nhàn Nhất Global • 22M–26M+",
                                "en": "Easiest Global Auto • 22M–26M+",
                                "zh": "最省心挂机 · 2200万+",
                            },
                            "title": {
                                "vi": "Bình Tướng Môn + Thần Vô Nguyệt + Y Tà Na Mỹ + Phường Nguyện Duyên + Vân Gian Bất Kiến Nhạc",
                                "en": "Taira no Masakado + Kannazuki + Izanami + Bondweaver Enmusubi + Cloudpeak Fukengaku",
                                "zh": "平将门 + 神无月 + 伊邪那美 + 纺愿缘结神 + 云间不见岳",
                            },
                            "lineup_code": "|TA|10a27133ef4178ffbdeab7a3bf572507",
                            "bvid": "BV1f2jH6MEyL",
                            "video_url": "https://www.bilibili.com/video/BV1f2jH6MEyL",
                            "author": "快乐陈小包",
                            "speed_axis": {
                                "vi": "Y Tà Na Mỹ (>200) > Thần Vô Nguyệt (~195) > Phường Nguyện Duyên (>168) > Vân Gian Bất Kiến Nhạc (>145) > Tình Minh (128) > Bình Tướng Môn (>120, Công cao nhất)",
                                "en": "Izanami (>200) > Kannazuki (~195) > Bondweaver Enmusubi (>168) > Cloudpeak Fukengaku (>145) > Seimei (128) > Taira no Masakado (>120, Highest ATK)",
                                "zh": "伊邪那美 (>200速) > 神无月 (~195速) > 纺愿缘结神 (>168速) > 云间不见岳 (>145速) > 晴明 (128) > 平将门 (>120速，一攻)",
                            },
                            "champion_setup": CHAMPIONS["seimei_star_death"],
                            "bondling_setup": BONDLINGS["tomb_guard_storm"],
                            "members": [
                                U(
                                    1,
                                    "伊邪那美",
                                    ["azure"],
                                    ["shinkirou"],
                                    {"vi": "Hỏa Linh + Thận Khí Lâu", "en": "Azure Basan + Shinkirou", "zh": "火灵 + 蜃气楼"},
                                    {"vi": "Tốc / CX / Máu", "en": "SPD / HIT / HP", "zh": "速 / 命 / 生"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 200: phá giáp toàn sân và tự động gắn Hủy Diệt cho Bình Tướng Môn", "en": "SPD > 200: AoE DEF shred + auto Destruction on Highest-ATK Masakado", "zh": "速度 > 200，群体破防并先机赋予平将门毁灭"},
                                ),
                                U(
                                    2,
                                    "神无月",
                                    ["wispzoa"],
                                    ["shinkirou"],
                                    {"vi": "Di Niệm Hỏa + Thận Khí Lâu", "en": "Wispzoa + Shinkirou", "zh": "遗念火 + 蜃气楼"},
                                    {"vi": "Tốc / Máu / Máu", "en": "SPD / HP / HP", "zh": "速 / 生 / 生"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc ~195: mở kết giới Nguyện Hữu Phúc Lạc khuếch đại mạnh sát thương chủ lực", "en": "SPD ~195: deploys Blessing Realm to supercharge Masakado's output", "zh": "约195速展开福乐结界提供高额增伤"},
                                ),
                                U(
                                    3,
                                    "纺愿缘结神",
                                    ["nuribotoke"],
                                    ["shinkirou"],
                                    {"vi": "Đồ Phật + Thận Khí Lâu", "en": "Nuribotoke + Shinkirou", "zh": "涂佛 + 蜃气楼"},
                                    {"vi": "Tốc / Máu / STCM", "en": "SPD / HP / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 168, 100% Chí Mạng, ~275% STCM: tự động kết duyên kéo Bình Tướng Môn", "en": "SPD > 168, 100% CRIT, ~275% CRIT DMG: auto-pulls Masakado", "zh": "满暴约275%爆伤，自动拉条最高攻平将门"},
                                ),
                                U(
                                    4,
                                    "云间不见岳",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm / Ngự Lẻ Thủ", "en": "Merrow / Broken DEF", "zh": "共潜 / 散件防御"},
                                    {"vi": "Tốc / Thủ / Thủ", "en": "SPD / DEF / DEF", "zh": "速 / 防 / 防"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 145: Cộng Tiềm giúp miễn nhiễm băng/choáng của Niên Thú & Tiểu Quỷ", "en": "SPD > 145: Merrow cleanses Nian & Imp CC automatically on Full Auto", "zh": "携带共潜自动驱散年兽与小鬼控制，挂机更稳"},
                                ),
                                U(
                                    5,
                                    "平将门",
                                    ["possessor"],
                                    ["odokuro"],
                                    {"vi": "Ẩn Niệm / Hải Nguyệt + Hoang Khô Lâu", "en": "Possessor / Sea Moon + Odokuro", "zh": "隐念 / 海月火玉 + 荒骷髅"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "100% Chí Mạng, Công cao nhất đội (chưa có Bình Tướng Môn hãy chọn tab Thiên Chiếu bên cạnh!)", "en": "100% CRIT, Highest ATK on team (switch to the Amaterasu tab next to this if needed!)", "zh": "满暴全队一攻（无平将门可切旁边天照通用版！）"},
                                    is_green_mark=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Dùng trực tiếp mã đội hình chung của Hiệp Gian Ám Vực, không cần chỉnh sửa bất kỳ viên Ngự Hồn nào.",
                                    "Vào Boss Defense tối Thứ 7 bật Tự Động xuyên suốt cả 3 đợt Minh Giới Tiểu Quỷ → Thiết Thử → Niên Thú (nếu gặp 5 Hắc Bao Tử của Tiểu Quỷ chỉ cần tạm bấm Đánh Thường).",
                                ],
                                "en": [
                                    "Load the exact same lineup code from Rift Shadows with zero Soul changes.",
                                    "Enter Saturday Boss Defense on Full Auto across Plunderer Imp, Coin Spirit, and Nian Beast (briefly toggle Basic ATK if Plunderer Imp's 5 Black Buns appear).",
                                ],
                                "zh": [
                                    "直接套用狭间暗域同款阵容码，无需更换任何御魂。",
                                    "进场开启全自动即可挂穿三关（若小鬼分裂出5只黑包子，临时切普攻防回血即可）。",
                                ],
                            },
                        },
                    },
                    {
                        "stage_key": "def_univ_amaterasu_classic",
                        "floor_badge": {
                            "vi": "Quốc Dân Global (Thiên Chiếu Không Cần Tướng 2026)",
                            "en": "Global Staple (Amaterasu — No 2026 Units)",
                            "zh": "国民通用版（天照免2026新卡）",
                        },
                        "time_badge": {
                            "vi": "18M–23M+ • Dùng Chung Ngự Phùng Ma",
                            "en": "18M–23M+ • Reuses Encounter Souls",
                            "zh": "1800万～2300万 · 复用逢魔御魂",
                        },
                        "mechanic_note": {
                            "vi": "Không yêu cầu bất kỳ thức thần 2026 nào: dùng đúng bộ 5 tướng Phùng Ma quốc dân Thiên Chiếu + Thiên Cơ + Phường Nguyện Duyên + Y Tà Na Mỹ + Nhân Phiên có Cộng Tiềm chống đóng băng!",
                            "en": "Zero 2026 releases required: runs your everyday Global Encounter team (Amaterasu + Senhime + SP Enmusubi + Izanami + Merrow Inaba Kaguya) across all 3 waves!",
                            "zh": "零2026新式神门槛：直接采用日常逢魔天照+千姬+纺愿缘+那美+共潜因幡五人组即可稳拿满档奖励！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Không Cần Tướng Mới • 18M–23M+",
                                "en": "Zero New Units • 18M–23M+",
                                "zh": "国民易凑 · 1800万～2300万",
                            },
                            "title": {
                                "vi": "Thiên Chiếu + Thiên Cơ + Phường Nguyện Duyên + Y Tà Na Mỹ + Nhân Phiên Huy Dạ Cơ",
                                "en": "Amaterasu + Senhime + Bondweaver Enmusubi + Izanami + Inaba Kaguya",
                                "zh": "天照 + 千姬 + 纺愿缘结神 + 伊邪那美 + 因幡辉夜姬",
                            },
                            "lineup_code": "",
                            "bvid": "BV1NH4y1f71y",
                            "video_url": "https://www.bilibili.com/video/BV1NH4y1f71y",
                            "author": "冬天猫yys",
                            "speed_axis": {
                                "vi": "Thiên Cơ (>195) > Y Tà Na Mỹ (>185) > Phường Nguyện Duyên (>170) > Nhân Phiên (>140, Cộng Tiềm) > Tình Minh (128) > Thiên Chiếu (>120, Công cao nhất)",
                                "en": "Senhime (>195) > Izanami (>185) > Bondweaver Enmusubi (>170) > Inaba (>140, Merrow) > Seimei (128) > Amaterasu (>120, Highest ATK)",
                                "zh": "千姬 (>195速) > 伊邪那美 (>185速) > 纺愿缘结神 (>170速) > 因幡 (>140速，共潜) > 晴明 (128) > 天照 (>120速，一攻)",
                            },
                            "champion_setup": CHAMPIONS["seimei_star_death"],
                            "bondling_setup": BONDLINGS["tomb_guard_storm"],
                            "members": [
                                U(
                                    1,
                                    "千姬",
                                    ["nuribotoke"],
                                    ["shinkirou"],
                                    {"vi": "Đồ Phật + Thận Khí Lâu", "en": "Nuribotoke + Shinkirou", "zh": "涂佛 + 蜃气楼"},
                                    {"vi": "Tốc / Công / Công", "en": "SPD / ATK / ATK", "zh": "速 / 攻 / 攻"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 195: cắm Chùy cấp lửa ổn định và cộng tới +75% sát thương", "en": "SPD > 195: plants Conch for steady Orbs and up to +75% DMG", "zh": "速度 > 195，插锤供火叠满增伤"},
                                ),
                                U(
                                    2,
                                    "伊邪那美",
                                    ["azure"],
                                    ["shinkirou"],
                                    {"vi": "Hỏa Linh + Thận Khí Lâu", "en": "Azure Basan + Shinkirou", "zh": "火灵 + 蜃气楼"},
                                    {"vi": "Tốc / CX / Máu", "en": "SPD / HIT / HP", "zh": "速 / 命 / 生"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 185: trừ giáp toàn sân và gắn Hủy Diệt lên Thiên Chiếu", "en": "SPD > 185: AoE DEF shred + auto Destruction on Amaterasu", "zh": "速度 > 185，群体破防并赋予天照毁灭"},
                                ),
                                U(
                                    3,
                                    "纺愿缘结神",
                                    ["wispzoa"],
                                    ["shinkirou"],
                                    {"vi": "Di Niệm Hỏa + Thận Khí Lâu", "en": "Wispzoa + Shinkirou", "zh": "遗念火 + 蜃气楼"},
                                    {"vi": "Tốc / Máu / STCM", "en": "SPD / HP / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 170, 100% Chí Mạng, ~275% STCM: kéo Thiên Chiếu ra đòn kép", "en": "SPD > 170, 100% CRIT, ~275% CRIT DMG: pulls Amaterasu for double turns", "zh": "满暴275%爆伤，拉条最高攻天照再动"},
                                ),
                                U(
                                    4,
                                    "因幡辉夜姬",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm", "en": "Merrow", "zh": "共潜"},
                                    {"vi": "Tốc / Máu / STCM", "en": "SPD / HP / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc > 140, tối đa STCM: Cộng Tiềm tự giải băng/choáng của Niên Thú", "en": "SPD > 140, max CRIT DMG: Merrow dispels Nian Beast's freeze/stun", "zh": "携带共潜自动驱散年兽冰冻眩晕并分享爆伤"},
                                ),
                                U(
                                    5,
                                    "天照",
                                    ["kyokotsu"],
                                    ["songstress"],
                                    {"vi": "Cuồng Cốt / Hải Nguyệt + Ca Kỹ", "en": "Kyokotsu / Sea Moon + Songstress", "zh": "狂骨 / 海月火玉 + 鬼灵歌伎"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "100% Chí Mạng, Tấn Công cao nhất toàn đội", "en": "100% CRIT, Highest ATK on team", "zh": "满暴全队第一高攻"},
                                    is_green_mark=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Chọn nguyên đội Thiên Chiếu dùng hàng ngày, đặt Dấu Xanh vào Thiên Chiếu và bật Tự Động.",
                                    "Riêng khi Minh Giới Tiểu Quỷ tách 5 Hắc Bao Tử ở 70% máu, tạm đổi Thiên Chiếu sang Đánh Thường đến khi hết phân thân rồi bật lại Yêu Thuật.",
                                ],
                                "en": [
                                    "Load your everyday Amaterasu preset, Green-Mark Amaterasu, and run Full Auto.",
                                    "Only if Plunderer Imp splits into 5 Black Buns at 70% HP, toggle Amaterasu to Basic Attack until the split clears, then resume Auto Skill.",
                                ],
                                "zh": [
                                    "启用日常天照预设，绿标天照全程自动挂机。",
                                    "仅当冥界小鬼70%血分裂5只黑包子时临时将天照切为普攻，清完分身后切回妖术即可。",
                                ],
                            },
                        },
                    },
                ],
            },
            {
                "mode_key": "def_univ_6hero_swap",
                "badge": {
                    "vi": "6 Tướng Kinh Điển • 1 Lượt 7M+ ST",
                    "en": "6-Hero Zero-Conflict • 7M+/Round",
                    "zh": "经典6式神零冲突 · 一轮700万+",
                },
                "title": {
                    "vi": "Phương Án 2: Tổ Hợp 6 Tướng Thần Huy Huệ Bỉ Thọ × Y Tà Na Mỹ (Thiết Thử Dùng Thiên Chiếu / Tiểu Quỷ & Niên Thú Đổi Tu Tá)",
                    "en": "Tier 2: 6-Hero Dawnlight Ebisu × Izanami Core (Amaterasu on Rat / Swap Susanoo on Imp & Nian)",
                    "zh": "方案二：晨晖惠比寿 × 260速那美 6式神组合（铁鼠上天照 / 小鬼年兽换须佐）",
                },
                "subtitle": {
                    "vi": "4 hỗ trợ giữ nguyên 100%, chỉ đổi đúng 1 ô chủ lực giữa Thiên Chiếu và Tu Tá Chi Nam — không đụng 1 viên ngự nào!",
                    "en": "4 supports stay 100% untouched—simply swap 1 carry slot between Amaterasu and Susanoo with zero Soul conflict!",
                    "zh": "四名辅助固定不动，仅在铁鼠与年兽小鬼间切换天照/须佐一个输出位，御魂零冲突且一轮狂轰700万+！",
                },
                "stages": [
                    {
                        "stage_key": "def_univ_ebisu_6hero",
                        "floor_badge": {
                            "vi": "Khung 6 Tướng Đổi 1 Ô Chủ Lực",
                            "en": "6-Hero 1-Slot Carry Swap",
                            "zh": "6式神单C切换核心阵",
                        },
                        "time_badge": {
                            "vi": "7M+/Vòng • Đua Top 1–3 Hội",
                            "en": "7M+/Cycle • Top 1–3 Rush",
                            "zh": "单轮700万+ · 抢寮前三",
                        },
                        "mechanic_note": {
                            "vi": "Y Tà Na Mỹ >260.1 tốc (Công đứng thứ 2 sau Chủ Lực) kéo Chủ Lực 127 tốc vượt qua Thần Nhạc 128 tốc để nhận tiếp Thông Linh • Tật Phong bắn 2 hiệp liên hoàn!",
                            "en": ">260.1 SPD Izanami (#2 ATK behind your carry) pulls your 127 SPD Amaterasu/Susanoo ahead of 128 SPD Kagura for an instant Channel: Storm double turn!",
                            "zh": ">260.1速一速那美（全队二攻）直接把127速的镇土天照/须佐拉过128速神乐，无缝吃疾风连轰两轮！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Không Đụng Ngự • 20M–25M+",
                                "en": "Zero Soul Clash • 20M–25M+",
                                "zh": "零冲突冲榜 · 2000万～2500万",
                            },
                            "title": {
                                "vi": "Y Tà Na Mỹ (>260.1) + Thần Huy Huệ Bỉ Thọ + Thiên Chiếu (hoặc Tu Tá Chi Nam) + Nhân Phiên + Quỷ Vương Tửu Thôn",
                                "en": "Izanami (>260.1) + Dawnlight Ebisu + Amaterasu (or Susanoo) + Inaba Kaguya + Demoniac Shuten",
                                "zh": "伊邪那美 (>260.1) + 晨晖惠比寿 + 天照（小鬼年兽换须佐） + 因幡辉夜姬 + 鬼王酒吞童子",
                            },
                            "lineup_code": "",
                            "bvid": "BV1gHtKecEGs",
                            "video_url": "https://www.bilibili.com/video/BV1gHtKecEGs",
                            "author": "惰落珈百璃",
                            "speed_axis": {
                                "vi": "Y Tà Na Mỹ (>260.1, Công số 2) > Thần Huy Huệ Bỉ Thọ (>157.4) > Thiên Chiếu / Tu Tá (127, Công số 1) > Thần Nhạc (128, Tật Phong) > Nhân Phiên (<126) > Quỷ Vương Tửu Thôn (<126)",
                                "en": "Izanami (>260.1, #2 ATK) > Dawnlight Ebisu (>157.4) > Amaterasu / Susanoo (127, #1 ATK) > Kagura (128, Storm) > Inaba (<126) > SP Shuten (<126)",
                                "zh": "伊邪那美 (>260.1速，二攻) > 晨晖惠比寿 (>157.4速) > 天照/须佐 (127速，一攻) > 神乐 (128疾风) > 因幡 (<126速) > 鬼吞 (<126速)",
                            },
                            "champion_setup": CHAMPIONS["kagura_storm"],
                            "bondling_setup": BONDLINGS["tomb_guard_storm"],
                            "members": [
                                U(
                                    1,
                                    "伊邪那美",
                                    ["BROKEN"],
                                    ["shinkirou"],
                                    {"vi": "Ngự Lẻ Tốc + Thận Khí Lâu", "en": "Broken SPD + Shinkirou", "zh": "散件一速 + 蜃气楼"},
                                    {"vi": "Tốc / Công / Công", "en": "SPD / ATK / ATK", "zh": "速 / 攻 / 攻"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc > 260.1 (>2 lần tốc Chủ Lực), Tấn Công cao thứ 2 toàn đội", "en": "SPD > 260.1 (>2x Carry SPD), #2 Highest ATK on team", "zh": "速度 > 260.1，攻击全队第二，锁定二技能拉主C"},
                                ),
                                U(
                                    2,
                                    "晨晖惠比寿",
                                    ["nuribotoke"],
                                    ["tsuchigumo"],
                                    {"vi": "Đồ Phật + Thổ Tri Thù", "en": "Nuribotoke + Tsuchigumo", "zh": "涂佛 + 土蜘蛛"},
                                    {"vi": "Tốc / Công / CM", "en": "SPD / ATK / CRIT", "zh": "速 / 攻 / 暴"},
                                    {"vi": "Khóa Đánh thường cả trận", "en": "Lock Basic Attack", "zh": "全程锁定普攻"},
                                    {"vi": "Tốc > 157.4, kỹ năng 2 đạt cấp 4+: tiên cơ cắm cờ tăng ST, vào trận khóa Đánh Thường kích Đồ Phật", "en": "SPD > 157.4, Skill 2 Lv.4+: passive banner buffs carry while Basic ATK maintains Nuribotoke", "zh": "速度 > 157.4，二技能≥4级，全程锁普攻触发涂佛与土蜘蛛"},
                                ),
                                U(
                                    3,
                                    "天照",
                                    ["tomb_guard"],
                                    ["tsuchigumo"],
                                    {"vi": "Trấn Mộ Thú + Thổ Tri Thù", "en": "Tomb Guard + Tsuchigumo", "zh": "镇墓兽 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động (Đổi sang Tu Tá ở Tiểu Quỷ/Niên Thú)", "en": "Auto (Swap to Susanoo on Imp/Nian)", "zh": "全程妖术（小鬼年兽换镇土须佐）"},
                                    {"vi": "Tốc ≥ 127, 100% CM, Công số 1: ải Thiết Thử dùng Thiên Chiếu; ải Tiểu Quỷ & Niên Thú đổi ô này sang Tu Tá Chi Nam (cùng kiểu ngự Trấn Mộ Thú + Thổ Tri Thù)!", "en": "SPD ≥ 127, 100% CRIT, #1 ATK: run Amaterasu on Coin Spirit, and swap this exact slot to Susanoo on Imp & Nian!", "zh": "速度 ≥ 127，满暴一攻：铁鼠上天照，冥界小鬼与年兽把此位置换成127速镇土须佐即可！"},
                                    is_green_mark=True,
                                ),
                                U(
                                    4,
                                    "因幡辉夜姬",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ ST Chí Mạng", "en": "Broken CRIT DMG", "zh": "散件极限爆伤"},
                                    {"vi": "Máu / Máu / STCM", "en": "HP / HP / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc < 126, tối đa ST Chí Mạng", "en": "SPD < 126, max CRIT DMG", "zh": "速度 < 126，极限爆伤"},
                                ),
                                U(
                                    5,
                                    "鬼王酒吞童子",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Máu / Máu / Máu", "en": "HP / HP / HP", "zh": "生 / 生 / 生"},
                                    {"vi": "Khóa Đánh thường cả trận", "en": "Lock Basic Attack", "zh": "全程锁定普攻"},
                                    {"vi": "Tốc < 126, khóa Đánh Thường để không tốn hoạt ảnh gầm mà vẫn giữ nội tại tăng ST khi đốt máu", "en": "SPD < 126, lock Basic Attack to skip long skill animations while providing passive DMG bonus", "zh": "速度 < 126，全程锁普攻省去大招动画"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Lưu sẵn 2 đội hình dùng chung 4 hỗ trợ: Đội A gắn Thiên Chiếu (đánh Thiết Thử), Đội B gắn Tu Tá Chi Nam (đánh Minh Giới Tiểu Quỷ & Niên Thú).",
                                    "Khóa Kỹ năng 2 cho Y Tà Na Mỹ, khóa Tật Phong cho Thần Nhạc, khóa Đánh Thường cho Huệ Bỉ Thọ SP & Tửu Thôn SP; đặt Dấu Xanh lên Chủ Lực và chấm Đỏ vào Boss chính.",
                                ],
                                "en": [
                                    "Save 2 presets sharing the exact same 4 supports: Preset A with Amaterasu (Coin Spirit) and Preset B with Susanoo (Plunderer Imp & Nian Beast).",
                                    "Lock Izanami on Skill 2, Kagura on Channel: Storm, and SP Ebisu + SP Shuten on Basic Attack; Green-Mark your carry and Red-Mark the boss.",
                                ],
                                "zh": [
                                    "预先保存两套共用四辅助的预设：铁鼠选天照，冥界小鬼与年兽选须佐之男。",
                                    "那美锁二技能、神乐锁疾风、SP惠比寿与鬼吞全程锁普攻，绿标主C红标BOSS即可一轮轰出700万+。",
                                ],
                            },
                        },
                    }
                ],
            },
        ],
    },
    # =========================================================================
    # 2. BOSS 1: PLUNDERER IMP / MINH GIỚI TIỂU QUỶ (冥界小鬼 · 黑白包子)
    # =========================================================================
    {
        "key": "plunderer_defense",
        "order": 2,
        "kind": "boss",
        "boss_cn": "冥界小鬼",
        "boss_heroid": 0,
        "boss_avatar": "/assets/boss_defense/black_ghost.png",
        "est_time": {
            "vi": "Thứ 7 (10:00–23:00) • Boss Tiểu Quỷ",
            "en": "Sat Boss Defense • Black Ghost",
            "zh": "周六首领退治 · 冥界小鬼",
        },
        "short_name": {
            "vi": "Minh Giới Tiểu Quỷ (Hắc Bạch Bao Tử)",
            "en": "Black Ghost",
            "zh": "退治：冥界小鬼（包子）",
        },
        "title": {
            "vi": "Boss Defense: Minh Giới Tiểu Quỷ (Hắc Bạch Bao Tử) — Đội Đơn Điểm Chống Hồi Máu 70% & Điểm Sát 30% (Global)",
            "en": "Boss Defense: Black Ghost — Zero-AoE Anti-Heal & Single-Target Burst Guide (Global)",
            "zh": "阴阳寮首领退治：冥界小鬼（黑白包子）— 禁群攻防回血与单体高爆冲榜攻略（国际服适配）",
        },
        "desc": {
            "vi": "Chính là con Boss biểu tượng trên thẻ gỗ Boss Defense Thứ Bảy! Minh Giới Tiểu Quỷ có 2 mốc biến hình chí mạng ở 70% máu (Phân Thân 5 Hắc Bao Tử — đánh AoE sẽ bị hồi máu ngược!) và 30% máu (Liễu Loạn 5 Bạch Bao Tử — tìm 1 bản thể thật). Dùng đội 100% Đơn Điểm dưới đây sẽ diệt gọn không bao giờ lo bóp hồi máu cho Boss!",
            "en": "The iconic dark-bun spirit pictured right on Global's Saturday Boss Defense plaque! Plunderer Imp triggers two notorious mechanics at 70% HP (5 Black Buns that HEAL the boss if hit by AoE!) and 30% HP (5 White Buns hiding 1 true body). These 100% single-target teams melt it safely with zero backfire!",
            "zh": "正是周六首领退治木牌封面上的经典黑包子首领！冥界小鬼在70%血量分裂5只黑包子（受群攻会疯狂回血）、30%血量幻化5只白包子（需找真身）。采用下方纯单体爆发阵容即可彻底杜绝群攻回血稳登榜首！",
        },
        "gimmick_tag": {
            "vi": "70% Cấm AoE Hồi Máu • 30% Tìm Bản Thể",
            "en": "70% No-AoE Split • 30% True Body",
            "zh": "70%分身禁群攻 · 30%真身点杀",
        },
        "search_aliases": "boss defense boss defender black ghost minh gioi tieu quy plunderer imp hac bao tu bach bao tu banh bao den trang cam aoe hoi mau cat diep tu ta không tuong dien",
        "rules": [
            {
                "vi": "Mốc 70% Máu — Phân Thân (5 Hắc Bao Tử): Tuyệt đối KHÔNG dùng kỹ năng diện rộng (AOE)! Hễ đánh AoE trúng 5 Hắc Bao Tử sẽ kích hoạt hồi máu ngược cho Boss. Dùng đội Đơn Điểm (Tu Tá / Cát Diệp / Không Tướng Diện) bắn lần lượt từng con (thường thống nhất từ trái sang phải).",
                "en": "70% HP Split — 5 Black Buns: NEVER cast AoE skills here! Hitting all 5 Black Buns triggers massive boss healing. Run pure single-target carries (Susanoo / Kuzunoha / Void Menreiki) and focus-fire one bun at a time from left to right.",
                "zh": "70%血量「分身」（5只黑包子）：切记关闭一切全体AOE技能！群攻打中黑包子会触发巨额回血，务必用须佐/葛叶/空面纯单体按从左往右顺序逐只点杀。",
            },
            {
                "vi": "Mốc 30% Máu — Liễu Loạn (5 Bạch Bao Tử): Chỉ có đúng 1 Bạch Bao Tử là bản thể thật (nhận diện qua biểu cảm sơ hở hoặc con duy nhất tụt máu thật / theo báo điểm kênh Hội), chấm Dấu Đỏ vào đúng con thật để kết liễu ngay!",
                "en": "30% HP Dazzle — 5 White Buns: Only 1 White Bun is the true boss body (spot its telltale animation or watch Guild chat callout) and Red-Mark that single target to finish the stage instantly!",
                "zh": "30%血量「缭乱」（5只白包子）：场中仅1只为本体真身，辨别破绽或配合寮友报点红标真身单点即可光速通关。",
            },
            {
                "vi": "Mẹo thoát chờ 30 giây vào lại: Nếu chẳng may mang nhầm đội AoE hoặc bị khống chế chết chủ lực, bấm Thoát ra ngoài đợi đúng 30 giây rồi vào lại với đội Đơn Điểm — tổng điểm đã đánh trước đó vẫn được cộng dồn nguyên vẹn!",
                "en": "30-second re-entry trick: If you accidentally queued an AoE team or got CC-wiped, exit battle, wait 30 seconds cooldown, and re-enter with your single-target preset—all prior damage stays counted!",
                "zh": "30秒重进补救机制：若误带群攻阵容或意外减员，可主动退出战斗等待30秒冷却后换单体队重进，此前累计伤害完全保留不影响拿满奖励。",
            },
        ],
        "modes": [
            {
                "mode_key": "imp_single_target_top",
                "badge": {
                    "vi": "Đơn Điểm Tuyệt Đối • Không Kích Hồi Máu",
                    "en": "100% Single-Target • Zero Split Heal",
                    "zh": "纯单点零群攻 · 绝不回血",
                },
                "title": {
                    "vi": "Phương Án 1: Tu Tá Chi Nam × Họa Tân Thần (Hội Đông) & Cát Diệp Hải Nguyệt Đơn Điểm 2026",
                    "en": "Tier 1: Susanoo × Magatsuhi Fast Burst & 2026 Kuzunoha Single-Target Precision",
                    "zh": "方案一：须佐之男 × 祸津神双拉疾风 & 2026葛叶纯单体点杀流",
                },
                "subtitle": {
                    "vi": "100% sát thương dồn vào 1 mục tiêu chấm Đỏ — xuyên thẳng qua cả 2 đợt Hắc Bao Tử & Bạch Bao Tử cực gọn",
                    "en": "100% concentrated single-target hits onto your Red-Marked target—Slices cleanly through both Black & White Bun phases",
                    "zh": "所有伤害100%集中于红标单体目标，完美克制黑白包子分裂机制",
                },
                "stages": [
                    {
                        "stage_key": "imp_susanoo_habakiri",
                        "floor_badge": {
                            "vi": "Hội Đông <2 Phút (Tu Tá Thiên Uy Kép)",
                            "en": "Fast Guilds <2m (Double-Turn Susanoo)",
                            "zh": "快寮<2分钟（疾风双轮须佐）",
                        },
                        "time_badge": {
                            "vi": "70s–90s • Top 1 Đơn Điểm",
                            "en": "70s–90s • #1 Single-Target",
                            "zh": "70～90秒 · 单点登顶",
                        },
                        "mechanic_note": {
                            "vi": "Sửu Thời (197) nối Người Rơm + Họa Tân Thần (196, Đạo Hà Tuệ Tiễn) kéo Thần Nhạc vượt tốc Boss, giúp Tu Tá (>150.3) giật liền 12 tia sét Thiên Uy đơn mục tiêu mà không chạm vào các Bao Tử bên cạnh!",
                            "en": "197 SPD Ushi + 196 SPD Magatsuhi (Prosperity Arrow) pull Kagura ahead of the boss so >150.3 SPD Susanoo fires 12 concentrated lightning bolts without ever splashing side Buns!",
                            "zh": "197速丑女+196速祸津神（稻荷穗箭）拉起神乐超车，须佐连轰两轮12道单体天威雷击，零溅射完美防回血！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Khắc Tinh Bao Tử • Top 1 Hội",
                                "en": "Bun Counter • Rank #1",
                                "zh": "包子克星 · 顺位第一",
                            },
                            "title": {
                                "vi": "Sửu Thời Chi Nữ + Họa Tân Thần + Tu Tá Chi Nam + Nhân Phiên Huy Dạ + Bất Kiến Nhạc",
                                "en": "Ushi no Toki + Magatsuhi + Susanoo + Inaba Kaguya + Fukengaku",
                                "zh": "丑时之女 + 祸津神 + 须佐之男 + 因幡辉夜姬 + 不见岳",
                            },
                            "lineup_code": "|TA|c827366144191df88d2d4733e41d1593",
                            "bvid": "BV1qiu36SEAR",
                            "video_url": "https://www.bilibili.com/video/BV1qiu36SEAR",
                            "author": "惰落珈百璃",
                            "speed_axis": {
                                "vi": "Sửu Thời (197) > Họa Tân Thần (196, Đạo Hà Tuệ Tiễn) > Tu Tá Chi Nam (>150.3) > Thần Nhạc (128 + Nguyệt Ma Thố) > Nhân Phiên (<128) > Bất Kiến Nhạc (<128)",
                                "en": "Ushi (197) > Magatsuhi (196, Prosperity Arrow) > Susanoo (>150.3) > Kagura (128 + Moon Rabbit) > Inaba (<128) > Fukengaku (<128)",
                                "zh": "丑时之女 (197速) > 祸津神 (196速，稻荷穗箭) > 须佐之男 (>150.3速) > 神乐 (128+月魔兔) > 因幡 (<128速) > 不见岳 (<128速)",
                            },
                            "champion_setup": CHAMPIONS["kagura_storm"],
                            "bondling_setup": BONDLINGS["moon_rabbit_pull"],
                            "members": [
                                U(
                                    1,
                                    "丑时之女",
                                    ["one_leaf"],
                                    ["odokuro"],
                                    {"vi": "Phiến Diệp / Ẩn Niệm + Hoang Khô Lâu", "en": "One-Leaf / Possessor + Odokuro", "zh": "片叶 / 隐念 + 荒骷髅"},
                                    {"vi": "Tốc / CX / Máu", "en": "SPD / HIT / HP", "zh": "速 / 命 / 生"},
                                    {"vi": "Tự động (Cắm Người Rơm)", "en": "Auto (Link Straw Doll)", "zh": "全程妖术连草人"},
                                    {"vi": "Tốc 196.5–198, Chính Xác cao nối Người Rơm vào Tiểu Quỷ / Bao Tử mục tiêu", "en": "SPD 196.5–198, high Effect HIT to link Straw Doll onto focused target", "zh": "卡196.5～198速高命中连草人"},
                                ),
                                U(
                                    2,
                                    "祸津神",
                                    ["abura_akago"],
                                    ["prosperity_arrow"],
                                    {"vi": "Du Xích Tử / Đồ Phật + Đạo Hà Tuệ Tiễn", "en": "Abura-akago / Nuribotoke + Prosperity Arrow", "zh": "油赤子 / 涂佛 + 稻荷穗箭"},
                                    {"vi": "Tốc / Máu / Máu", "en": "SPD / HP / HP", "zh": "速 / 生 / 生"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc ~196: bọc khiên tăng ST không gây AoE và kích Đạo Hà Tuệ Tiễn kéo Thần Nhạc", "en": "SPD ~196: non-damaging shield buff + Prosperity Arrow pull for Kagura", "zh": "零群伤护盾增伤并触发稻荷穗箭拉神乐"},
                                ),
                                U(
                                    3,
                                    "须佐之男",
                                    ["one_leaf"],
                                    ["ame_no_habakiri"],
                                    {"vi": "Phiến Diệp / Ẩn Niệm + Thiên Vũ Vũ Trảm", "en": "One-Leaf / Possessor + Ame-no-Habakiri", "zh": "片叶 / 隐念 + 天羽羽斩"},
                                    {"vi": "Tốc / Công / STCM", "en": "SPD / ATK / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Tự động (6 Tia Đơn Điểm)", "en": "Auto (6-Hit Single-Target)", "zh": "全程妖术（纯单体天威）"},
                                    {"vi": "Tốc > 150.3, 100% Chí Mạng: 100% đơn mục tiêu không bao giờ đánh lan trúng Hắc Bao Tử phụ!", "en": "SPD > 150.3, 100% CRIT: pure single-target strikes never trigger Black Bun AoE healing!", "zh": "纯单体6段雷击绝不误触旁边黑包子回血"},
                                    is_green_mark=True,
                                ),
                                U(
                                    4,
                                    "因幡辉夜姬",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Máu / Máu / STCM", "en": "HP / HP / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc < 128, khóa Kỹ năng 2 suốt trận để không bao giờ ra đòn diện rộng!", "en": "SPD < 128, keep locked on Skill 2 so she never casts an AoE attack!", "zh": "全程锁二技能避免任何群攻动作"},
                                ),
                                U(
                                    5,
                                    "不见岳",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ Thuần Thủ", "en": "Broken Max DEF", "zh": "散件极限防御"},
                                    {"vi": "Thủ / Thủ / Thủ", "en": "DEF / DEF / DEF", "zh": "防 / 防 / 防"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc < 128, cực đại Phòng Thủ cộng Tấn Công (chiêu 3 không gây sát thương)", "en": "SPD < 128, max DEF pedestal (Skill 3 deals zero damage)", "zh": "尾速极限防御（三技能无伤害不触发包子回血）"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Khóa Tật Phong cho Thần Nhạc, khóa Kỹ năng 2 cho Nhân Phiên; đặt Dấu Xanh vào Tu Tá Chi Nam và chấm Đỏ vào Người Rơm / Boss chính.",
                                    "Khi Tiểu Quỷ xuống 70% máu tách 5 Hắc Bao Tử: chấm Đỏ lần lượt từng con từ trái qua phải; xuống 30% máu tách 5 Bạch Bao Tử: chấm Đỏ đúng bản thể thật để dứt điểm!",
                                ],
                                "en": [
                                    "Lock Kagura on Storm and Inaba on Skill 2; Green-Mark Susanoo and Red-Mark the Straw Doll / main Boss.",
                                    "At 70% HP (5 Black Buns), Red-Mark each bun one by one from left to right; at 30% HP (5 White Buns), Red-Mark the single true body to finish!",
                                ],
                                "zh": [
                                    "神乐锁疾风、因幡锁二技能；开局绿标须佐，红标草人或首领本体。",
                                    "70%血出5只黑包子时按从左往右依次红标点杀；30%血出5只白包子时红标真身瞬间秒杀！",
                                ],
                            },
                        },
                    },
                    {
                        "stage_key": "imp_sp_menreiki_zero_aoe",
                        "floor_badge": {
                            "vi": "0% Chí Mạng • Treo Auto 100% Đơn Điểm (Không Tướng Diện)",
                            "en": "0% CRIT • Hands-Free Single-Target (Void Menreiki)",
                            "zh": "零暴纯单点挂机（空相面灵气间伤队）",
                        },
                        "time_badge": {
                            "vi": "20M–28M+ • Không Cần Chí Mạng",
                            "en": "20M–28M+ • 0% CRIT Needed",
                            "zh": "2000万～2800万 · 零暴易凑",
                        },
                        "mechanic_note": {
                            "vi": "Toàn bộ 5 thức thần trong đội này đều đánh đơn mục tiêu 100% (Tâm Thú Hồng Diệp khóa Đánh Thường bào 0 Giáp + Mặt nạ Không Tướng Diện + Bữa tiệc Thực Linh nổ đơn điểm), treo Auto xuyên qua 5 Hắc Bao Tử cực an toàn!",
                            "en": "Every single unit in this 5-hero squad is 100% single-target (Basic-ATK SP Momiji shreds DEF to 0 while Void Menreiki + Shokurei detonate single-target indirect crits), making 70% Black Bun splits completely foolproof!",
                            "zh": "全队5人均为100%纯单体机制（SP红叶锁普攻扒光防御+空面一线目+食灵单点飨食），即使全自动挂机打进黑包子阶段也绝不触发群攻回血！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "0% Crit An Toàn Tuyệt Đối • 20M+",
                                "en": "Foolproof 0% CRIT • 20M+",
                                "zh": "纯单体零回血 · 2000万+",
                            },
                            "title": {
                                "vi": "Không Tướng Diện Linh Khí + Thực Linh + Đế Thích Thiên + Tâm Thú Hồng Diệp + Kình Tịch Thiên Cơ",
                                "en": "Void Menreiki + Shokurei + Taishakuten + Heartseeker Momiji + Senhime Resurgent",
                                "zh": "空相面灵气 + 食灵 + 帝释天 + 心狩鬼女红叶 + 鲸汐千姬",
                            },
                            "lineup_code": "|TA|fc2a7c56a22792e400ac73215b887484",
                            "bvid": "BV1Vb4y1u7CP",
                            "video_url": "https://www.bilibili.com/video/BV1Vb4y1u7CP",
                            "author": "小野GC",
                            "speed_axis": {
                                "vi": "Tâm Thú Hồng Diệp (>186) > Không Tướng Diện (>180, STCM cao nhất) > Thực Linh (>176) > Kình Tịch Thiên Cơ (~150) > Đế Thích Thiên (~140) > Tình Minh (128)",
                                "en": "Heartseeker Momiji (>186) > Void Menreiki (>180, Highest CDMG) > Shokurei (>176) > Senhime Resurgent (~150) > Taishakuten (~140) > Seimei (128)",
                                "zh": "心狩鬼女红叶 (>186速) > 空相面灵气 (>180速，最高爆伤) > 食灵 (>176速) > 鲸汐千姬 (~150速) > 帝释天 (~140速) > 晴明 (128)",
                            },
                            "champion_setup": CHAMPIONS["seimei_star_death"],
                            "bondling_setup": BONDLINGS["tomb_guard_storm"],
                            "members": [
                                U(
                                    1,
                                    "心狩鬼女红叶",
                                    ["dangler"],
                                    ["tsuchigumo"],
                                    {"vi": "Điếu Bình Hỏa + Thổ Tri Thù", "en": "Dangler + Tsuchigumo", "zh": "钓瓶火 + 土蜘蛛"},
                                    {"vi": "Tốc / Công / Công", "en": "SPD / ATK / ATK", "zh": "速 / 攻 / 攻"},
                                    {"vi": "Khóa Đánh thường cả trận", "en": "Lock Basic Attack", "zh": "全程锁定普攻"},
                                    {"vi": "Tốc > 186, khóa Đánh Thường bào sạch Giáp Boss về 0 và kích Điếu Bình Hỏa cấp lửa", "en": "SPD > 186, lock Basic ATK to strip Boss DEF to 0 and proc Dangler", "zh": "全程锁普攻削零防御且绝不群攻"},
                                ),
                                U(
                                    2,
                                    "空相面灵气",
                                    ["sea_moon"],
                                    ["shinkirou"],
                                    {"vi": "Hải Nguyệt Hỏa Ngọc + Thận Khí Lâu", "en": "Sea Moon + Shinkirou", "zh": "海月火玉 + 蜃气楼"},
                                    {"vi": "Tốc / Công / STCM (0% CM)", "en": "SPD / ATK / CRIT DMG (0% CRIT)", "zh": "速 / 攻 / 暴伤（零暴）"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 180, 0% Chí Mạng, ST Chí Mạng CAO NHẤT ĐỘI (>330%) để Thực Linh tự động đút cơm", "en": "SPD > 180, 0% CRIT needed, HIGHEST TEAM CRIT DMG (>330%) for auto Shokurei feed", "zh": "零暴极限堆全队最高爆伤让食灵自动定向喂饭"},
                                    is_green_mark=True,
                                ),
                                U(
                                    3,
                                    "食灵",
                                    ["wispzoa"],
                                    ["shinkirou"],
                                    {"vi": "Di Niệm Hỏa + Thận Khí Lâu", "en": "Wispzoa + Shinkirou", "zh": "遗念火 + 蜃气楼"},
                                    {"vi": "Tốc / Công / Công", "en": "SPD / ATK / ATK", "zh": "速 / 攻 / 攻"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 176 ngay sau Diện SP, thuần Tấn Công nâng trần ghi nhận bữa tiệc", "en": "SPD > 176 right behind SP Menreiki, triple ATK", "zh": "紧随空面出手，高攻拉满飨食上限"},
                                ),
                                U(
                                    4,
                                    "鲸汐千姬",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ Công & STCM", "en": "Broken ATK & CRIT DMG", "zh": "散件高攻高爆伤"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc ~150, khuếch đại sát thương gián tiếp (giữ STCM thấp hơn Diện SP)", "en": "SPD ~150, amplifies indirect DMG (keep CDMG below SP Menreiki)", "zh": "放大间伤（爆伤须低于空面）"},
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["azure"],
                                    ["shinkirou"],
                                    {"vi": "Hỏa Linh + Thận Khí Lâu", "en": "Azure Basan + Shinkirou", "zh": "火灵 + 蜃气楼"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc ~140, khóa Kỹ năng 2 cắm Kim Liên đơn mục tiêu (không xả đại chiêu AoE!)", "en": "SPD ~140, lock Skill 2 so Golden Lotus stays 100% single-target (no Skill 3 AoE!)", "zh": "锁定二技能挂金莲避免施放三技能群攻！"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Khóa Đánh Thường cho Tâm Thú Hồng Diệp và khóa Kỹ năng 2 cho Đế Thích Thiên để đội hình trở thành 100% đơn điểm.",
                                    "Giữ ST Chí Mạng của Không Tướng Diện cao nhất đội, vào trận chỉ cần bấm Dấu Đỏ vào Tiểu Quỷ / Bao Tử mục tiêu.",
                                ],
                                "en": [
                                    "Lock SP Momiji on Basic Attack and Taishakuten on Skill 2 so the entire team deals 100% single-target damage.",
                                    "With Void Menreiki at highest team CRIT DMG, simply Red-Mark Plunderer Imp or the priority Bun.",
                                ],
                                "zh": [
                                    "SP红叶锁普攻、帝释天锁二技能，确保全队零AOE动作。",
                                    "空面保持最高爆伤自动吃食灵喂饭，全程红标集火目标即可稳破两千万。",
                                ],
                            },
                        },
                    },
                ],
            }
        ],
    },
    # =========================================================================
    # 3. BOSS 2: COIN SPIRIT / IRON RAT (贪婪的铁鼠)
    # =========================================================================
    {
        "key": "tesso_defense",
        "order": 3,
        "kind": "boss",
        "boss_cn": "铁鼠",
        "boss_heroid": 0,
        "boss_avatar": "/assets/boss_defense/greedy_tesso.png",
        "est_time": {
            "vi": "Thứ 7 (10:00–23:00) • Boss Thiết Thử",
            "en": "Sat Boss Defense • Greedy Tesso",
            "zh": "周六首领退治 · 贪婪的铁鼠",
        },
        "short_name": {
            "vi": "Thiết Thử Tham Tài",
            "en": "Greedy Tesso",
            "zh": "退治：贪婪的铁鼠",
        },
        "title": {
            "vi": "Boss Defense: Thiết Thử Tham Tài — Long Ngâm Linh Lộc Mới Nhất 79s 24.7M & Khổng Tước 60% Chí Mạng (Global)",
            "en": "Boss Defense: Greedy Tesso — Buffed SP Suzuka 79s 24.74M & 60%-CRIT Kujaku Guide (Global)",
            "zh": "阴阳寮首领退治：贪婪的铁鼠 — 改版SP铃鹿79秒2474万与60暴孔雀攻略（国际服适配）",
        },
        "desc": {
            "vi": "Toàn bộ quái trong ải Thiết Thử có đúng 176 Phòng Thủ — vừa khít với kỹ năng Quỷ Thần Chi Sách của Anh Kiệt Nguyên Lại Quang (-175 Phòng Thủ = lột sạch giáp về 1!). Kết hợp Long Ngâm Linh Lộc bản tăng sức mạnh + Thiên Chiếu + Ti Di Hô đạt kỷ lục 24.74 triệu sát thương chỉ trong 79 giây trên Global!",
            "en": "Every mob in Coin Spirit has exactly 176 DEF—matching Minamoto no Yorimitsu's Weaponized Demon (-175 DEF = virtually 0 DEF!). Pairing buffed Dragonchant Suzuka with Amaterasu and Himiko shatters records at 24.74M damage in 79 seconds using 100% Global-available units!",
            "zh": "铁鼠关卡全员防御恰好为176点，配合国际服英杰源赖光「鬼神之策」减防175点直接近似裸防！衔接加强版龙吟铃鹿御前、天照与卑弥呼双大招，79秒狂砍2474万登顶顺位寮！",
        },
        "gimmick_tag": {
            "vi": "Quái 176 Thủ • Linh Lộc Mới 79s 24.7M",
            "en": "176 DEF Adds • SP Suzuka 79s 24.7M",
            "zh": "176防裸甲 · SP铃鹿79秒2474万",
        },
        "search_aliases": "boss defense boss defender greedy tesso thiet thu tesso coin spirit iron rat long ngam linh loc sp suzuka thien chieu ti di ho khong tuoc minh vuong",
        "rules": [
            {
                "vi": "Giải mã con số 176 Phòng Thủ của Thiết Thử: Toàn bộ quái ải Thiết Thử có đúng 176 Thủ, còn Quỷ Thần Chi Sách cấp tối đa của Nguyên Lại Quang trừ thẳng 175 Thủ! Nhớ tháo bỏ kỹ năng bị động Kiếm Chi Lũy của Nguyên Lại Quang để không tốn hoạt ảnh chém phụ.",
                "en": "Why Yorimitsu breaks Coin Spirit wide open: Coin Spirit mobs have 176 DEF and max Weaponized Demon shreds 175 DEF! Unequip Yorimitsu's Fortress of Blades passive so Spirit Soldier slashes never waste seconds.",
                "zh": "176防破甲原理：铁鼠与小怪防御恰为176点，满技能源赖光锁「鬼神之策」直接减防175点！务必卸下「剑之垒」避免多余动画。",
            },
            {
                "vi": "Chuỗi kéo tốc kép (Đạo Hà Tuệ Tiễn + Nguyệt Ma Thố): Long Ngâm Linh Lộc (>150 tốc) đánh thường kích Đồ Phật + Đạo Hà Tuệ Tiễn kéo Nguyên Lại Quang (142 tốc) vượt lên trước Thiết Thử; ngay sau đó Nguyệt Ma Thố kéo tiếp Thiên Chiếu lên xả 2 đại chiêu liên hoàn cùng Ti Di Hô!",
                "en": "Double Move-Bar relay (Prosperity Arrow + Moon Rabbit): >150 SPD SP Suzuka procs Prosperity Arrow to pull 142 SPD Yorimitsu ahead of Coin Spirit; Yorimitsu's turn then procs Moon Rabbit (+20% Move Bar) to pull base-SPD Amaterasu!",
                "zh": "双拉条超车链：>150速SP铃鹿触发稻荷穗箭拉起142速源赖光超车铁鼠，源赖光行动后月魔兔再拉起底速天照衔接卑弥呼连轰两炮！",
            },
            {
                "vi": "Nếu Hội đánh vừa/chậm (≥2.5 phút) hoặc chưa có Linh Lộc SP: Chuyển sang Phương Án 2 dùng Khổng Tước Minh Vương (bảng chỉ số chỉ cần 60% Chí Mạng nhờ kết giới tự cộng +40% CM) quạt mưa lông vũ cực nhàn 20M–25M+!",
                "en": "In 2.5+ minute Guilds or without SP Suzuka: Switch to Tier 2 featuring Kujaku-Myoo (needs only 60% CRIT on her stat sheet thanks to +40% CRIT from Plumage Realm) for 20M–25M+ sustained AoE!",
                "zh": "若寮击杀耗时≥2分半或无SP铃鹿：切换方案二采用仅需60%暴击的镇墓兽孔雀明王，长线群攻轻松破2000万+！",
            },
        ],
        "modes": [
            {
                "mode_key": "tesso_2026_suzuka",
                "badge": {
                    "vi": "Kỷ Lục Mới 2026 • 79s 24.74M ST",
                    "en": "2026 Record • 79s 24.74M DMG",
                    "zh": "2026最新纪录 · 79秒2474万",
                },
                "title": {
                    "vi": "Phương Án 1: Long Ngâm Linh Lộc × Thiên Chiếu × Ti Di Hô + Nguyên Lại Quang (-175 Thủ)",
                    "en": "Tier 1: Buffed Dragonchant Suzuka × Amaterasu × Himiko + Minamoto no Yorimitsu (-175 DEF)",
                    "zh": "方案一：加强版龙吟铃鹿御前 × 天照 × 卑弥呼 + 源赖光（79秒2474万）",
                },
                "subtitle": {
                    "vi": "Có sẵn cả bản Tư Kim Thần đỉnh cao lẫn bản Nhân Phiên Huy Dạ Cơ dùng chung không tốn thêm ngự",
                    "en": "Includes both the Omoikane ceiling variant and the shared Inaba Kaguya variant",
                    "zh": "同时提供思金神极限版与因幡辉夜姬共用平替版",
                },
                "stages": [
                    {
                        "stage_key": "tesso_omoikane_top",
                        "floor_badge": {
                            "vi": "Bản Đỉnh Cao (Có Tư Kim Thần)",
                            "en": "Top Ceiling (With Omoikane)",
                            "zh": "顶配登顶版（携带思金神）",
                        },
                        "time_badge": {
                            "vi": "79s • 24.74M ST",
                            "en": "79s • 24.74M DMG",
                            "zh": "79秒 · 2474万伤害",
                        },
                        "mechanic_note": {
                            "vi": "Tư Kim Thần mang Ẩn Niệm + Ca Kỹ thuần Công (giữ thấp hơn Công Ti Di Hô) giúp khuếch đại chuỗi đại chiêu kép của Thiên Chiếu × Ti Di Hô mà không tốn lượt thừa.",
                            "en": "Omoikane on triple-ATK Possessor + Songstress (kept below Himiko's ATK) amplifies Amaterasu × Himiko's double-ult chain with zero turn overhead.",
                            "zh": "思金神带攻攻攻隐念歌伎（总攻低于卑弥呼）最大化回合外增伤，助天照双大招爆发拉满。",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Kỷ Lục 2026 • 24.74M",
                                "en": "2026 Record • 24.74M",
                                "zh": "顺位登顶 · 79秒2474万",
                            },
                            "title": {
                                "vi": "Long Ngâm Linh Lộc + Thiên Chiếu + Ti Di Hô + Thực Linh + Tư Kim Thần",
                                "en": "Dragonchant Suzuka + Amaterasu + Himiko + Shokurei + Omoikane",
                                "zh": "龙吟铃鹿御前 + 天照 + 卑弥呼 + 食灵 + 思金神",
                            },
                            "lineup_code": "|TA|fbf8e92978a6badf89d58f9b296fa43a",
                            "bvid": "BV1qiu36SEAR",
                            "video_url": "https://www.bilibili.com/video/BV1qiu36SEAR",
                            "author": "惰落珈百璃",
                            "speed_axis": {
                                "vi": "Long Ngâm Linh Lộc (>150, STCM cao nhất) > Nguyên Lại Quang (142 + Nguyệt Ma Thố) > Thiên Chiếu (Công số 1) > Ti Di Hô (≥120, Công số 2) > Thực Linh > Tư Kim Thần",
                                "en": "Dragonchant Suzuka (>150, Highest CDMG) > Yorimitsu (142 + Moon Rabbit) > Amaterasu (#1 ATK) > Himiko (≥120, #2 ATK) > Shokurei > Omoikane",
                                "zh": "龙吟铃鹿御前 (>150速，最高爆伤) > 源赖光 (142速+月魔兔) > 天照 (一攻) > 卑弥呼 (≥120速，二攻) > 食灵 > 思金神",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu_shred"],
                            "bondling_setup": BONDLINGS["moon_rabbit_pull"],
                            "members": [
                                U(
                                    1,
                                    "龙吟铃鹿御前",
                                    ["nuribotoke"],
                                    ["prosperity_arrow"],
                                    {"vi": "Đồ Phật + Đạo Hà Tuệ Tiễn", "en": "Nuribotoke + Prosperity Arrow", "zh": "涂佛 + 稻荷穗箭"},
                                    {"vi": "Tốc / Công / STCM", "en": "SPD / ATK / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Đánh thường lượt đầu / Tự động", "en": "Basic ATK Opener / Auto", "zh": "普攻小怪触发协战易伤"},
                                    {"vi": "Tốc > 150, STCM cao nhất toàn đội để hút hiệp chiến Thực Linh và kéo Nguyên Lại Quang vượt tốc", "en": "SPD > 150, Highest CRIT DMG on team to draw Shokurei assist & pull Yorimitsu", "zh": "速度 > 150，最高爆伤吃食灵协战并触发稻荷穗箭"},
                                ),
                                U(
                                    2,
                                    "天照",
                                    ["one_leaf"],
                                    ["odokuro"],
                                    {"vi": "Phiến Diệp / Phá Thế + Hoang Khô Lâu", "en": "One-Leaf / Shadow + Odokuro", "zh": "片叶 / 破势 + 荒骷髅"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "100% Chí Mạng, Tấn Công số 1 toàn đội: nổ 2 phát đại chiêu liên tiếp nhờ dây kéo lượt Ti Di Hô", "en": "100% CRIT, #1 Highest ATK on team: double-nukes via Himiko reset", "zh": "满暴一攻，连线卑弥呼瞬间轰出双轮神圣裁决"},
                                    is_green_mark=True,
                                ),
                                U(
                                    3,
                                    "卑弥呼",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc ≥ 120, Tấn Công cao thứ 2 toàn đội để nhận liên kết của Thiên Chiếu", "en": "SPD ≥ 120, #2 Highest ATK on team so Amaterasu pulls her", "zh": "速度 ≥ 120，全队二攻锁定二技能拉天照"},
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["abura_akago"],
                                    [],
                                    {"vi": "Du Xích Tử / Di Niệm Hỏa", "en": "Abura-akago / Wispzoa", "zh": "油赤子 / 遗念火"},
                                    {"vi": "Công / Công / CM", "en": "ATK / ATK / CRIT", "zh": "攻 / 攻 / 暴"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "100% Chí Mạng, gọi Linh Lộc hiệp chiến phủ ấn tăng ST toàn sân", "en": "100% CRIT, triggers SP Suzuka co-op AoE vulnerability", "zh": "满暴协同SP铃鹿开局铺满全体易伤"},
                                ),
                                U(
                                    5,
                                    "思金神",
                                    ["possessor"],
                                    ["songstress"],
                                    {"vi": "Ẩn Niệm + Quỷ Linh Ca Kỹ", "en": "Possessor + Songstress", "zh": "隐念 + 鬼灵歌伎"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Thuần Công (giữ thấp hơn Công Ti Di Hô; thiếu Tư Kim Thần hãy chuyển sang tab Nhân Phiên!)", "en": "Triple ATK below Himiko (switch to Inaba tab if you lack Omoikane!)", "zh": "攻攻攻低于卑弥呼（无思金神切因幡版）"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Tháo kỹ năng Kiếm Chi Lũy khỏi Nguyên Lại Quang, khóa Quỷ Thần Chi Sách (-175 Thủ) và mang Khế Linh Nguyệt Ma Thố; khóa Kỹ năng 2 cho Ti Di Hô.",
                                    "Vào trận chấm Đỏ vào 1 quái nhỏ Thiết Thử bên cạnh để kích hiệp chiến phủ ấn dễ tổn thương trước khi Thiên Chiếu nổ 2 đại chiêu 24.74M!",
                                ],
                                "en": [
                                    "Unequip Fortress of Blades on Yorimitsu, lock Weaponized Demon (-175 DEF) with Moon Rabbit Bondling, and lock Himiko on Skill 2.",
                                    "Red-Mark a side Coin Spirit mob on entry to proc AoE vulnerability before Amaterasu double-nukes for 24.74M!",
                                ],
                                "zh": [
                                    "卸下源赖光剑之垒，锁鬼神之策带月魔兔；卑弥呼锁二技能。",
                                    "进场红标旁边小怪触发协战易伤，随后源赖光减防、天照双大招79秒斩获2474万！",
                                ],
                            },
                        },
                    },
                    {
                        "stage_key": "tesso_inaba_flex",
                        "floor_badge": {
                            "vi": "Bản Phổ Biến (Nhân Phiên Thay Tư Kim Thần)",
                            "en": "Shared-Inaba Variant (No Omoikane Needed)",
                            "zh": "通用平替版（因幡替代思金神）",
                        },
                        "time_badge": {
                            "vi": "80s • 22M–24M ST",
                            "en": "80s • 22M–24M DMG",
                            "zh": "80秒 · 2200万+伤害",
                        },
                        "mechanic_note": {
                            "vi": "Thay Tư Kim Thần bằng chính Nhân Phiên Huy Dạ Cơ đang dùng ở đội Tiểu Quỷ / Niên Thú — tiết kiệm 1 bộ ngự mà vẫn nổ 22M–24M sát thương!",
                            "en": "Replaces Omoikane with the exact same Inaba Kaguya from your Imp/Nian preset—clearing 22M–24M in 80 seconds!",
                            "zh": "直接复用年兽/小鬼队的同一个因幡辉夜姬替代思金神，80秒同样轰出2200万+！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Dùng Chung Nhân Phiên • 22M–24M",
                                "en": "Shared Inaba • 22M–24M",
                                "zh": "共用因幡 · 2200万～2400万",
                            },
                            "title": {
                                "vi": "Long Ngâm Linh Lộc + Thiên Chiếu + Ti Di Hô + Thực Linh + Nhân Phiên Huy Dạ Cơ",
                                "en": "Dragonchant Suzuka + Amaterasu + Himiko + Shokurei + Inaba Kaguya",
                                "zh": "龙吟铃鹿御前 + 天照 + 卑弥呼 + 食灵 + 因幡辉夜姬",
                            },
                            "lineup_code": "|TA|45f6a702857631df04a3ec9b14988dc1",
                            "bvid": "BV1CP4H6PEVW",
                            "video_url": "https://www.bilibili.com/video/BV1CP4H6PEVW",
                            "author": "术介爱喝茶",
                            "speed_axis": {
                                "vi": "Long Ngâm Linh Lộc (>150, STCM cao nhất) > Nguyên Lại Quang (142 + Nguyệt Ma Thố) > Thiên Chiếu (Công số 1) > Ti Di Hô (≥120, Công số 2) > Thực Linh > Nhân Phiên",
                                "en": "Dragonchant Suzuka (>150, Highest CDMG) > Yorimitsu (142 + Moon Rabbit) > Amaterasu (#1 ATK) > Himiko (≥120, #2 ATK) > Shokurei > Inaba",
                                "zh": "龙吟铃鹿 (>150速，最高爆伤) > 源赖光 (142速+月魔兔) > 天照 (一攻) > 卑弥呼 (≥120速，二攻) > 食灵 > 因幡辉夜姬",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu_shred"],
                            "bondling_setup": BONDLINGS["moon_rabbit_pull"],
                            "members": [
                                U(
                                    1,
                                    "龙吟铃鹿御前",
                                    ["nuribotoke"],
                                    ["prosperity_arrow"],
                                    {"vi": "Đồ Phật + Đạo Hà Tuệ Tiễn", "en": "Nuribotoke + Prosperity Arrow", "zh": "涂佛 + 稻荷穗箭"},
                                    {"vi": "Tốc / Công / STCM", "en": "SPD / ATK / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "普攻小怪 / 妖术"},
                                    {"vi": "Tốc > 150, ST Chí Mạng cao nhất đội (cao hơn Nhân Phiên)", "en": "SPD > 150, highest total CRIT DMG on team", "zh": "速度 > 150，面板爆伤全队第一"},
                                ),
                                U(
                                    2,
                                    "天照",
                                    ["one_leaf"],
                                    ["odokuro"],
                                    {"vi": "Phiến Diệp / Ẩn Niệm + Hoang Khô Lâu", "en": "One-Leaf / Possessor + Odokuro", "zh": "片叶 / 隐念 + 荒骷髅"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "100% Chí Mạng, Tấn Công cao nhất toàn đội", "en": "100% CRIT, #1 Highest ATK on team", "zh": "满暴全队一攻"},
                                    is_green_mark=True,
                                ),
                                U(
                                    3,
                                    "卑弥呼",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc ≥ 120, Tấn Công cao thứ 2 toàn đội", "en": "SPD ≥ 120, #2 Highest ATK on team", "zh": "速度 ≥ 120，全队二攻锁二技能"},
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["abura_akago"],
                                    [],
                                    {"vi": "Du Xích Tử / Di Niệm Hỏa", "en": "Abura-akago / Wispzoa", "zh": "油赤子 / 遗念火"},
                                    {"vi": "Công / Công / CM", "en": "ATK / ATK / CRIT", "zh": "攻 / 攻 / 暴"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "100% Chí Mạng, tăng sát thương hiệp chiến", "en": "100% CRIT, co-op vulnerability engine", "zh": "满暴协同铃鹿上易伤"},
                                ),
                                U(
                                    5,
                                    "因幡辉夜姬",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ ST Chí Mạng", "en": "Broken CRIT DMG", "zh": "散件高爆伤"},
                                    {"vi": "Máu / Máu / STCM", "en": "HP / HP / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc < 120, STCM thấp hơn Linh Lộc một chút để không cướp hiệp chiến Thực Linh", "en": "SPD < 120, keep CDMG slightly below SP Suzuka", "zh": "底速锁二技能，爆伤略低于SP铃鹿"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Khóa Kỹ năng 2 cho Ti Di Hô và Nhân Phiên Huy Dạ Cơ; Nguyên Lại Quang khóa Quỷ Thần Chi Sách.",
                                    "Chấm Đỏ vào quái nhỏ Thiết Thử bên cạnh ngay khi vào trận để kích chuỗi kéo lượt + đại chiêu kép.",
                                ],
                                "en": [
                                    "Lock Skill 2 on both Himiko and Inaba Kaguya; lock Yorimitsu on Weaponized Demon.",
                                    "Red-Mark a side Coin Spirit mob on entry to trigger the double Amaterasu nuke chain.",
                                ],
                                "zh": [
                                    "卑弥呼与因幡均锁二技能，源赖光锁鬼神之策卸剑之垒。",
                                    "开局红标小铁鼠即可自动完成超车双大招爆发。",
                                ],
                            },
                        },
                    },
                ],
            },
            {
                "mode_key": "tesso_kujaku_mid",
                "badge": {
                    "vi": "Hội Vừa ≥2.5 Phút • Khổng Tước 60% CM",
                    "en": "Mid/Chill Guilds ≥2.5m • 60% CRIT Kujaku",
                    "zh": "中慢寮≥2分半 · 60暴孔雀明王",
                },
                "title": {
                    "vi": "Phương Án 2: Khổng Tước Minh Vương (Chỉ Cần 60% Chí Mạng) × Y Tà Na Mỹ × Bát Kỳ Đại Xà",
                    "en": "Tier 2: Kujaku-Myoo (Only 60% CRIT Needed) × Izanami × Orochi Sustained Barrage",
                    "zh": "方案二：孔雀明王（仅需60%暴击镇土）× 伊邪那美 × 八岐大蛇长线冲榜",
                },
                "subtitle": {
                    "vi": "Không cần Linh Lộc SP hay Ti Di Hô: bảng ngự chỉ cần 60% Chí Mạng dồn 320%+ STCM quét mưa lông vũ cực rát",
                    "en": "Zero SP Suzuka or Himiko required: 60%-CRIT stat sheet stacks 320%+ CRIT DMG for massive multi-hit feather volleys",
                    "zh": "无需SP铃鹿与卑弥呼：60%暴击面板即可满暴倾泻320%+爆伤群体羽刃",
                },
                "stages": [
                    {
                        "stage_key": "tesso_kujaku_stage",
                        "floor_badge": {
                            "vi": "Hội Đánh ≥2.5 Phút (Khổng Tước)",
                            "en": "≥2.5 Min Guilds (Kujaku-Myoo)",
                            "zh": "慢寮高分（镇土孔雀）",
                        },
                        "time_badge": {
                            "vi": "20M–25M+ • Chỉ Cần 60% CM",
                            "en": "20M–25M+ • Only 60% CRIT",
                            "zh": "2000万+ · 仅需60%暴击",
                        },
                        "mechanic_note": {
                            "vi": "Quỷ Vương Tửu Thôn đốt máu giúp Khổng Tước hưởng trọn Trấn Mộ Thú + Thổ Tri Thù, kết hợp kết giới tự cộng +40% Chí Mạng!",
                            "en": "SP Shuten's HP burn powers Tomb Guard + Tsuchigumo on Kujaku-Myoo while Plumage Realm supplies +40% CRIT!",
                            "zh": "鬼吞烧血完美触发孔雀镇墓兽增伤，开屏自带40%暴击轻松满暴！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Chỉ Cần 60% CM • 20M–25M+",
                                "en": "60% CRIT Build • 20M–25M+",
                                "zh": "60暴高爆伤 · 2000万+",
                            },
                            "title": {
                                "vi": "Y Tà Na Mỹ + Khổng Tước Minh Vương + Bát Kỳ Đại Xà + Quỷ Vương Tửu Thôn + Nhân Phiên Huy Dạ",
                                "en": "Izanami + Kujaku-Myoo + Orochi + Demoniac Shuten Doji + Inaba Kaguya",
                                "zh": "伊邪那美 + 孔雀明王 + 八岐大蛇 + 鬼王酒吞童子 + 因幡辉夜姬",
                            },
                            "lineup_code": "",
                            "bvid": "BV1PuNSeUEu7",
                            "video_url": "https://www.bilibili.com/video/BV1PuNSeUEu7",
                            "author": "惰落珈百璃",
                            "speed_axis": {
                                "vi": "Y Tà Na Mỹ (>267) > Khổng Tước Minh Vương (>160, Công cao nhất) > Bát Kỳ Đại Xà (>157) > Quỷ Vương Tửu Thôn (>150) > Nhân Phiên (>134) > Tình Minh (128)",
                                "en": "Izanami (>267) > Kujaku-Myoo (>160, Highest ATK) > Orochi (>157) > Demoniac Shuten (>150) > Inaba (>134) > Seimei (128)",
                                "zh": "伊邪那美 (>267速) > 孔雀明王 (>160速，一攻) > 八岐大蛇 (>157速) > 鬼王酒吞 (>150速) > 因幡 (>134速) > 晴明 (128)",
                            },
                            "champion_setup": CHAMPIONS["seimei_star_death"],
                            "bondling_setup": BONDLINGS["tomb_guard_storm"],
                            "members": [
                                U(
                                    1,
                                    "伊邪那美",
                                    ["BROKEN"],
                                    ["shinkirou"],
                                    {"vi": "Ngự Lẻ Tốc + Thận Khí Lâu", "en": "Broken SPD + Shinkirou", "zh": "散件一速 + 蜃气楼"},
                                    {"vi": "Tốc / Công / Công", "en": "SPD / ATK / ATK", "zh": "速 / 攻 / 攻"},
                                    {"vi": "2 lần chiêu 2 rồi Tự động", "en": "2x Skill 2, then Auto", "zh": "放2次二技能后切妖术"},
                                    {"vi": "Tốc > 267: phá giáp toàn sân và gắn Hủy Diệt cho Khổng Tước", "en": "SPD > 267: blankets wave in DEF shred and feeds Destruction to Kujaku", "zh": "速度 > 267，先机给孔雀挂毁灭并群体破防"},
                                ),
                                U(
                                    2,
                                    "孔雀明王",
                                    ["tomb_guard"],
                                    ["tsuchigumo"],
                                    {"vi": "Trấn Mộ Thú + Thổ Tri Thù", "en": "Tomb Guard + Tsuchigumo", "zh": "镇墓兽 + 土蜘蛛"},
                                    {"vi": "Công / CX / STCM (60% CM)", "en": "ATK / HIT / CRIT DMG (60% CRIT)", "zh": "攻 / 命或攻 / 暴伤（60%暴）"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 160, Công cao nhất đội, chỉ cần 60% Chí Mạng, dồn STCM 320%+", "en": "SPD > 160, Highest ATK, only 60% CRIT needed with 320%+ CRIT DMG", "zh": "速度 > 160，全队一攻，60%暴击即可满暴"},
                                    is_green_mark=True,
                                ),
                                U(
                                    3,
                                    "八岐大蛇",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Tốc / Công / Công", "en": "SPD / ATK / ATK", "zh": "速 / 攻 / 攻"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc > 157 (ngay sau Khổng Tước): nhường lượt 0 lửa liên tiếp cho Khổng Tước", "en": "SPD > 157 (right behind Kujaku): grants 0-Orb bonus turn to Kujaku", "zh": "紧跟孔雀锁定二技能拉0火再动"},
                                ),
                                U(
                                    4,
                                    "鬼王酒吞童子",
                                    ["wispzoa"],
                                    [],
                                    {"vi": "Di Niệm Hỏa", "en": "Wispzoa", "zh": "遗念火"},
                                    {"vi": "Tốc / Công / Máu", "en": "SPD / ATK / HP", "zh": "速 / 攻 / 生"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 150: đốt máu đồng đội kích hoạt mạnh Trấn Mộ Thú trên Khổng Tước", "en": "SPD > 150: burns ally HP to supercharge Tomb Guard", "zh": "烧血放大孔雀镇墓兽与自身被动增伤"},
                                ),
                                U(
                                    5,
                                    "因幡辉夜姬",
                                    ["nuribotoke"],
                                    [],
                                    {"vi": "Đồ Phật", "en": "Nuribotoke", "zh": "涂佛"},
                                    {"vi": "Tốc / Máu / STCM", "en": "SPD / HP / CRIT DMG", "zh": "速 / 生 / 暴伤"},
                                    {"vi": "Đánh thường 1 lần rồi khóa chiêu 2", "en": "1x Basic ATK, then Lock Skill 2", "zh": "普攻一次后锁二技能"},
                                    {"vi": "Tốc > 134 (>50% tốc Y Tà Na Mỹ), tối đa ST Chí Mạng", "en": "SPD > 134 (>50% of Izanami's SPD), max CRIT DMG", "zh": "速度 > 134，极限爆伤"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Đặt Dấu Xanh vào Khổng Tước Minh Vương; Bát Kỳ Đại Xà khóa Kỹ năng 2 suốt trận.",
                                    "Tình Minh dán Phù Chú • Diệt 1 lần rồi khóa Ngôn Linh • Tinh tới cuối trận.",
                                ],
                                "en": [
                                    "Place Green Mark on Kujaku-Myoo and keep Orochi locked on Skill 2.",
                                    "Have Seimei apply Amulet: Death once, then lock Spell: Star.",
                                ],
                                "zh": [
                                    "绿标孔雀明王，八岐大蛇全程锁二技能拉孔雀。",
                                    "晴明贴一次灭后锁星即可轻松破2000万。",
                                ],
                            },
                        },
                    }
                ],
            },
        ],
    },
    # =========================================================================
    # 4. BOSS 3: HUNGRY NIAN BEAST (饥饿的年兽)
    # =========================================================================
    {
        "key": "nian_defense",
        "order": 4,
        "kind": "boss",
        "boss_cn": "年兽",
        "boss_heroid": 0,
        "boss_avatar": "/assets/boss_defense/hungry_nen.png",
        "est_time": {
            "vi": "Thứ 7 (10:00–23:00) • Boss Niên Thú",
            "en": "Sat Boss Defense • Hungry Nen",
            "zh": "周六首领退治 · 饥饿的年兽",
        },
        "short_name": {
            "vi": "Niên Thú Tham Ăn",
            "en": "Hungry Nen",
            "zh": "退治：饥饿的年兽",
        },
        "title": {
            "vi": "Boss Defense: Niên Thú Tham Ăn — Tu Tá Tốc Kích 60s & Dao Âm Khẩn Na La Miễn Đóng Băng 28M+ (Global)",
            "en": "Boss Defense: Hungry Nen — 60s Susanoo Blitz & Anti-Freeze Melodic Kinnara 28M+ Guide (Global)",
            "zh": "阴阳寮首领退治：饥饿的年兽 — 60秒须佐极速抢伤与双共潜瑶音紧那罗2800万攻略（国际服适配）",
        },
        "desc": {
            "vi": "Niên Thú sở hữu hiệu ứng phun băng biến Người Tuyết / Choáng kèm giai đoạn gọi 6 loại Bánh Bao đòi ăn. Ở Hội đông kết thúc trong 60 giây, Tu Tá Chi Nam + Nguyên Lại Quang giật 3M+ mỗi 10 giây; ở Hội đánh ≥2.5 phút, Song Cộng Tiềm + Dao Âm Khẩn Na La miễn nhiễm băng giá càn quét 20M–28M+!",
            "en": "Hungry Nian Beast combines snowman freeze/stun debuffs with a Baozi-feeding vulnerability phase. In 60-second fast Guilds, Susanoo + Yorimitsu burst 3M+ every 10s; in ≥2.5m Guilds, Dual-Merrow + Melodic Kinnara shrugs off every freeze to deal 20M–28M+!",
            "zh": "饥饿的年兽兼具冰冻雪人控制与点名吃包子破防机制。60秒快寮采用须佐+源赖光每10秒狂抢300万+；≥2分半寮采用双共潜百抗辅助护航SP瑶音紧那罗稳砍2000万～2800万+！",
        },
        "gimmick_tag": {
            "vi": "Gọi Bánh Bao +100% ST • Phun Băng Choáng",
            "en": "Baozi Stun +100% DMG • Freeze CC",
            "zh": "喂对包子双倍易伤 · 冰冻控制",
        },
        "search_aliases": "boss defense boss defender hungry nen nien thu nian beast banh bao baozi dong bang nguoi tuyet tu ta chi nam dao am khan na la sp kinnara",
        "rules": [
            {
                "vi": "Mẹo đút đúng Bánh Bao Niên Thú thèm ăn (+100% Sát Thương): Khi Niên Thú gục xuống gọi 6 loại Bánh Bao và hiện bong bóng thoại thèm ăn món nào, hãy chấm Đỏ diệt đúng chiếc Bánh Bao đó — Niên Thú sẽ bị nghẹn choáng và nhận gấp đôi sát thương!",
                "en": "Feeding Nian's craved Baozi (+100% DMG Taken): When Nian spawns 6 Baozi types and announces which flavor it craves in its speech bubble, Red-Mark that exact Baozi to stun Nian into massive bonus damage!",
                "zh": "点名喂包子双倍易伤机制：年兽召唤6种包子并冒出对话气泡想吃某种包子时，第一时间红标击破对应包子即可令年兽眩晕并承受高额易伤！",
            },
            {
                "vi": "Khắc chế phun băng biến Người Tuyết không gián đoạn sát thương: Trang bị 2 bộ Cộng Tiềm (trên Phường Nguyện Duyên và Nhân Phiên đạt >100% Kháng) giúp tự giải sạch đóng băng cho chủ lực ngay trong lượt.",
                "en": "Zero-downtime anti-Snowman tech: Equipping dual Merrow sets (on 100%+ Effect RES SP Enmusubi and Inaba Kaguya) automatically cleanses Nian's freeze before your carry loses a turn.",
                "zh": "防雪人冰冻断节奏技巧：给纺愿缘结神与因幡双双配备百抗共潜，自动驱散冰冻眩晕保障主C不断档。",
            },
            {
                "vi": "Hội siêu tốc <70 giây không cần chờ ngự Đạo Hà Tuệ Tiễn: Dùng thẳng Nguyên Lại Quang 142 tốc + Sửu Thời + Tu Tá Chi Nam + Long Ngâm Linh Lộc cướp ngay 3M–5M sát thương trước khi Niên Thú kịp gọi Bánh Bao!",
                "en": "For <70s speed-clear Guilds: Run 142 SPD Yorimitsu + Ushi + Susanoo + SP Suzuka on standard Shadow/Possessor souls to front-load 3M–5M every 10s before Nian even reaches the Baozi phase!",
                "zh": "70秒内速通顺位寮：直接上142速源赖光+丑女+须佐+SP铃鹿常规破势/隐念套，在进包子阶段前即可抢满前排伤害！",
            },
        ],
        "modes": [
            {
                "mode_key": "nian_hyperfast_60s_mode",
                "badge": {
                    "vi": "Hội Đông 60s–90s • Tu Tá Tốc Kích",
                    "en": "60s–90s Fast Guilds • Susanoo Blitz",
                    "zh": "60～90秒快寮 · 须佐极速抢伤",
                },
                "title": {
                    "vi": "Phương Án 1: Tu Tá Chi Nam × Long Ngâm Linh Lộc + Nguyên Lại Quang (Ngự Phổ Thông 10s 3M+)",
                    "en": "Tier 1: Susanoo × Dragonchant Suzuka + Yorimitsu (Standard Souls — 3M+ Every 10s)",
                    "zh": "方案一：须佐之男 × 龙吟铃鹿御前 + 源赖光（常规御魂10秒300万+）",
                },
                "subtitle": {
                    "vi": "Không yêu cầu bộ Đạo Hà Tuệ Tiễn mới — lắp Phá Thế / Ẩn Niệm có sẵn là vào cướp Top 1–3 ngay",
                    "en": "No Prosperity Arrow needed—uses standard Shadow / Possessor souls to lock in Top 1–3 fast-Guild finishes",
                    "zh": "无需稻荷穗箭，常规破势/隐念御魂即可在1分钟快寮稳抢前三",
                },
                "stages": [
                    {
                        "stage_key": "nian_hyperfast_60s",
                        "floor_badge": {
                            "vi": "Hội Siêu Tốc 60s (Ngự Phổ Thông)",
                            "en": "60s Hyper-Fast Guild (Standard Souls)",
                            "zh": "60秒极速大寮（常规御魂）",
                        },
                        "time_badge": {
                            "vi": "10s 3M+ • Dễ Ghép Ngự",
                            "en": "10s 3M+ • Easy Souls",
                            "zh": "10秒300万+ · 易成型",
                        },
                        "mechanic_note": {
                            "vi": "Nguyên Lại Quang 142 tốc trừ thẳng 175 Thủ + Long Ngâm Linh Lộc thuần Công bơm trần sát thương xuyên thủ cho Tu Tá Chi Nam giật Niên Thú bốc hơi!",
                            "en": "142 SPD Yorimitsu shreds 175 DEF while triple-ATK SP Suzuka supercharges Susanoo's 6-hit Divine Might into Ushi's Straw Doll!",
                            "zh": "142速源赖光减防175点配合三攻SP铃鹿高额加攻，让须佐天威单点刀刀满伤！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Ngự Phổ Thông • 10s 3M+",
                                "en": "Classic Souls • 10s 3M+",
                                "zh": "常规御魂 · 10秒300万+",
                            },
                            "title": {
                                "vi": "Sửu Thời Chi Nữ + Tu Tá Chi Nam + Long Ngâm Linh Lộc + Nhân Phiên Huy Dạ + Bất Kiến Nhạc",
                                "en": "Ushi no Toki + Susanoo + Dragonchant Suzuka + Inaba Kaguya + Fukengaku",
                                "zh": "丑时之女 + 须佐之男 + 龙吟铃鹿御前 + 因幡辉夜姬 + 不见岳",
                            },
                            "lineup_code": "",
                            "bvid": "BV1ZCDzYCEYa",
                            "video_url": "https://www.bilibili.com/video/BV1ZCDzYCEYa",
                            "author": "惰落珈百璃",
                            "speed_axis": {
                                "vi": "Sửu Thời (>165) > Tu Tá Chi Nam (>152) > Nguyên Lại Quang (142) > Long Ngâm Linh Lộc (>130) > Nhân Phiên (<128) > Bất Kiến Nhạc (<128)",
                                "en": "Ushi (>165) > Susanoo (>152) > Yorimitsu (142) > Dragonchant Suzuka (>130) > Inaba (<128) > Fukengaku (<128)",
                                "zh": "丑时之女 (>165速) > 须佐之男 (>152速) > 源赖光 (142) > 龙吟铃鹿 (>130速) > 因幡 (<128速) > 不见岳 (<128速)",
                            },
                            "champion_setup": CHAMPIONS["yorimitsu_shred"],
                            "bondling_setup": BONDLINGS["ibaraki_burst"],
                            "members": [
                                U(
                                    1,
                                    "丑时之女",
                                    ["possessor"],
                                    ["odokuro"],
                                    {"vi": "Ẩn Niệm + Hoang Khô Lâu", "en": "Possessor + Odokuro", "zh": "隐念 + 荒骷髅"},
                                    {"vi": "Tốc / CX / Máu", "en": "SPD / HIT / HP", "zh": "速 / 命 / 生"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 165, ưu tiên Chính Xác ~150% nối Người Rơm vào Niên Thú", "en": "SPD > 165, ~150% Effect HIT to link Straw Doll onto Nian", "zh": "速度 > 165，高命中连草人"},
                                ),
                                U(
                                    2,
                                    "须佐之男",
                                    ["shadow"],
                                    ["songstress"],
                                    {"vi": "Phá Thế / Ẩn Niệm + Ca Kỹ", "en": "Shadow / Possessor + Songstress", "zh": "破势 / 隐念 + 鬼灵歌伎"},
                                    {"vi": "Tốc / Công / STCM", "en": "SPD / ATK / CRIT DMG", "zh": "速 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 152, 100% Chí Mạng, tối đa Công × STCM", "en": "SPD > 152, 100% CRIT, max ATK × CRIT DMG", "zh": "速度 > 152，满暴输出"},
                                    is_green_mark=True,
                                ),
                                U(
                                    3,
                                    "龙吟铃鹿御前",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Tự động (Kỹ năng 2 cấp 5)", "en": "Auto (Skill 2 Lv.5)", "zh": "妖术（二技能满级）"},
                                    {"vi": "Thuần Công mở kết giới cộng Tấn Công lớn cho Tu Tá", "en": "Triple ATK to boost Susanoo's burst", "zh": "极限三攻增伤"},
                                ),
                                U(
                                    4,
                                    "因幡辉夜姬",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ ST Chí Mạng", "en": "Broken CRIT DMG", "zh": "散件极限爆伤"},
                                    {"vi": "Máu / Máu / STCM", "en": "HP / HP / CRIT DMG", "zh": "生 / 生 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc < 128, tối đa ST Chí Mạng", "en": "SPD < 128, max CRIT DMG", "zh": "尾速极限爆伤"},
                                ),
                                U(
                                    5,
                                    "不见岳",
                                    ["nuribotoke"],
                                    [],
                                    {"vi": "Đồ Phật / Ngự Lẻ Thủ", "en": "Nuribotoke / Broken DEF", "zh": "涂佛 / 散件防御"},
                                    {"vi": "Thủ / Thủ / Thủ", "en": "DEF / DEF / DEF", "zh": "防 / 防 / 防"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc < 128, cực đại Phòng Thủ", "en": "SPD < 128, max DEF", "zh": "尾速极限防御"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Đặt Dấu Xanh vào Tu Tá Chi Nam và chấm Đỏ vào Người Rơm ngay khi Sửu Thời cắm xuống.",
                                    "Nếu Niên Thú kịp gọi 6 Bánh Bao, chuyển chấm Đỏ sang đúng món Bánh Bao Niên Thú đòi ăn để làm choáng Boss.",
                                ],
                                "en": [
                                    "Green-Mark Susanoo and Red-Mark Ushi's Straw Doll immediately.",
                                    "If Nian spawns its 6 Baozi, Red-Mark the exact craved Baozi to stun the boss.",
                                ],
                                "zh": [
                                    "绿标须佐之男，出草人后红标草人。",
                                    "若进包子阶段则红标年兽点名想吃的包子触发眩晕易伤。",
                                ],
                            },
                        },
                    }
                ],
            },
            {
                "mode_key": "nian_sp_kinnara_mid",
                "badge": {
                    "vi": "Hội Vừa ≥2.5 Phút • Miễn Đóng Băng 28M+",
                    "en": "Mid/Chill Guilds ≥2.5m • Anti-Freeze 28M+",
                    "zh": "中慢寮≥2分半 · 双共潜2800万+",
                },
                "title": {
                    "vi": "Phương Án 2: Dao Âm Khẩn Na La × Song Cộng Tiềm (Miễn Nhiễm Người Tuyết 20M–28M+)",
                    "en": "Tier 2: Melodic Kinnara × Dual Merrow Anti-Freeze Sustain (20M–28M+)",
                    "zh": "方案二：瑶音紧那罗 × 双共潜百抗免控流（长线2000万～2800万+）",
                },
                "subtitle": {
                    "vi": "Giải pháp bền bỉ số 1 khi Hội đánh Niên Thú từ 2.5 – 5 phút, tự giải sạch hiệu ứng Đóng Băng / Choáng",
                    "en": "#1 sustained single-target carry for 2.5–5 minute Guild runs with automatic freeze & stun cleansing",
                    "zh": "2.5～5分钟寮战天花板，双共潜百抗自动净化年兽冰冻眩晕",
                },
                "stages": [
                    {
                        "stage_key": "nian_sp_kinnara_stage",
                        "floor_badge": {
                            "vi": "Song Cộng Tiềm Chống Băng (Khẩn Na La SP)",
                            "en": "Dual-Merrow Anti-Freeze (Melodic Kinnara)",
                            "zh": "双共潜免冻版（瑶音紧那罗）",
                        },
                        "time_badge": {
                            "vi": "20M–28M+ • Bất Tử Treo Auto",
                            "en": "20M–28M+ • Full-Auto Sustain",
                            "zh": "2000万～2800万 · 稳健挂机",
                        },
                        "mechanic_note": {
                            "vi": "Phường Nguyện Duyên và Nhân Phiên đều mang Cộng Tiềm + >100% Kháng giải sạch Băng/Choáng, giúp Dao Âm Khẩn Na La tích 5 âm luật tấu nhạc không ngắt quãng!",
                            "en": "100%+ RES Merrow on both SP Enmusubi and Inaba auto-cleanses Nian's freeze so Melodic Kinnara maintains nonstop 5-note bursts!",
                            "zh": "双百抗共潜辅助彻底免疫年兽冰冻，保驾SP紧那罗叠满五音高频输出！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Trần ST Hội Vừa • 20M–28M+",
                                "en": "Mid-Guild Ceiling • 20M–28M+",
                                "zh": "慢寮天花板 · 2800万+",
                            },
                            "title": {
                                "vi": "Bất Kiến Nhạc + Phường Nguyện Duyên + Dao Âm Khẩn Na La + Nhân Phiên Huy Dạ + Y Tà Na Mỹ",
                                "en": "Fukengaku + Bondweaver Enmusubi + Melodic Kinnara + Inaba Kaguya + Izanami",
                                "zh": "不见岳 + 纺愿缘结神 + 瑶音紧那罗 + 因幡辉夜姬 + 伊邪那美",
                            },
                            "lineup_code": "",
                            "bvid": "BV1PuNSeUEu7",
                            "video_url": "https://www.bilibili.com/video/BV1PuNSeUEu7",
                            "author": "惰落珈百璃",
                            "speed_axis": {
                                "vi": "Bất Kiến Nhạc (>185) > Phường Nguyện Duyên (>175) > Dao Âm Khẩn Na La (>135) > Tình Minh (128) > Nhân Phiên (<128) > Y Tà Na Mỹ (<128, Công số 1 >8824)",
                                "en": "Fukengaku (>185) > Bondweaver Enmusubi (>175) > Melodic Kinnara (>135) > Seimei (128) > Inaba (<128) > Izanami (<128, #1 ATK >8824)",
                                "zh": "不见岳 (>185速) > 纺愿缘结神 (>175速) > 瑶音紧那罗 (>135速) > 晴明 (128) > 因幡 (<128速) > 伊邪那美 (<128速，一攻>8824)",
                            },
                            "champion_setup": CHAMPIONS["seimei_star_death"],
                            "bondling_setup": BONDLINGS["tomb_guard_storm"],
                            "members": [
                                U(
                                    1,
                                    "不见岳",
                                    ["nuribotoke"],
                                    [],
                                    {"vi": "Đồ Phật", "en": "Nuribotoke", "zh": "涂佛"},
                                    {"vi": "Tốc / Thủ / Thủ", "en": "SPD / DEF / DEF", "zh": "速 / 防 / 防"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 185, dồn Phòng Thủ và tự đánh thường duy trì Đồ Phật +15% ST", "en": "SPD > 185, stacks DEF and maintains +15% Nuribotoke DMG", "zh": "速度 > 185，高防并维持涂佛"},
                                ),
                                U(
                                    2,
                                    "纺愿缘结神",
                                    ["merrow"],
                                    ["shinkirou"],
                                    {"vi": "Cộng Tiềm + Thận Khí Lâu", "en": "Merrow + Shinkirou", "zh": "共潜 + 蜃气楼"},
                                    {"vi": "Tốc / Kháng / CM", "en": "SPD / RES / CRIT", "zh": "速 / 抗 / 暴"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 175, 100% CM, Kháng cao giải băng và kéo lượt Khẩn Na La SP", "en": "SPD > 175, 100% CRIT, high Effect RES to cleanse freeze & pull SP Kinnara", "zh": "满暴高抗驱散冰冻并拉条SP紧那罗"},
                                ),
                                U(
                                    3,
                                    "瑶音紧那罗",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm / Hải Nguyệt + Thổ Tri Thù", "en": "Possessor / Sea Moon + Tsuchigumo", "zh": "隐念 / 海月火玉 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM", "en": "ATK / ATK / CRIT DMG", "zh": "攻 / 攻 / 暴伤"},
                                    {"vi": "Tự động", "en": "Auto", "zh": "全程妖术"},
                                    {"vi": "Tốc > 135, 100% Chí Mạng, giữ Tấn Công thấp hơn Y Tà Na Mỹ một chút (<8824)", "en": "SPD > 135, 100% CRIT, keep ATK slightly below Izanami", "zh": "速度 > 135，满暴高爆伤（攻击略低于那美）"},
                                    is_green_mark=True,
                                ),
                                U(
                                    4,
                                    "因幡辉夜姬",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm (>100% Kháng)", "en": "Merrow (100%+ RES)", "zh": "共潜（百抗高爆伤）"},
                                    {"vi": "Máu / Kháng / STCM", "en": "HP / RES / CRIT DMG", "zh": "生 / 抗 / 暴伤"},
                                    {"vi": "Khóa Kỹ năng 2", "en": "Lock Skill 2", "zh": "锁定二技能"},
                                    {"vi": "Tốc < 128, >100% Kháng + tối đa ST Chí Mạng", "en": "SPD < 128, 100%+ Effect RES + max CRIT DMG", "zh": "尾速百抗高爆伤锁二技能"},
                                ),
                                U(
                                    5,
                                    "伊邪那美",
                                    ["azure"],
                                    ["shinkirou"],
                                    {"vi": "Hỏa Linh / Di Niệm Hỏa + Thận Khí Lâu", "en": "Azure / Wispzoa + Shinkirou", "zh": "火灵 / 遗念火 + 蜃气楼"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Đặt đại chiêu rồi Đánh thường", "en": "Cast Skill 3, then Basic ATK", "zh": "挂凋零后锁普攻"},
                                    {"vi": "Tấn Công > 8824 (cao nhất đội để truyền Hủy Diệt chuẩn vào Khẩn Na La SP khi đặt Dấu Xanh)", "en": "ATK > 8824 (highest on team, transferring Destruction onto Green-Marked SP Kinnara)", "zh": "攻攻攻 > 8824，绿标紧那罗精准赋予毁灭"},
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Vào trận đặt Dấu Xanh lên Dao Âm Khẩn Na La; khóa Kỹ năng 2 cho Nhân Phiên và khóa Tinh cho Tình Minh.",
                                    "Sau khi Y Tà Na Mỹ phủ xong ấn Đọa Lạc lên Niên Thú thì khóa Đánh Thường cho Y Tà Na Mỹ để tối ưu thời gian.",
                                ],
                                "en": [
                                    "Green-Mark Melodic Kinnara on entry; lock Inaba on Skill 2 and Seimei on Spell: Star.",
                                    "Once Izanami lands her DEF shred, lock Izanami on Basic Attack so SP Kinnara gets maximum turns.",
                                ],
                                "zh": [
                                    "进场绿标瑶音紧那罗，因幡锁二技能、晴明锁星。",
                                    "那美开大破防后切锁普攻省动画，全程挂机突破2000万+。",
                                ],
                            },
                        },
                    }
                ],
            },
        ],
    },
]

HANZI_RE = re.compile(r"[\u4e00-\u9fff]")
VI_DIACRITIC_RE = re.compile(
    r"[àáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]",
    re.IGNORECASE,
)


def assert_lang_purity(obj, path="root"):
    if isinstance(obj, dict):
        if set(obj.keys()) == {"vi", "en", "zh"} and all(isinstance(v, str) for v in obj.values()):
            assert not HANZI_RE.search(obj["vi"]), f"Hanzi leak in VI at {path}: {obj['vi']}"
            assert not HANZI_RE.search(obj["en"]), f"Hanzi leak in EN at {path}: {obj['en']}"
            assert not VI_DIACRITIC_RE.search(obj["en"]), f"VI diacritic leak in EN at {path}: {obj['en']}"
            assert not VI_DIACRITIC_RE.search(obj["zh"]), f"VI diacritic leak in ZH at {path}: {obj['zh']}"
            return
        for k, v in obj.items():
            if k in ("cn_key", "boss_cn", "author"):
                continue
            assert_lang_purity(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, it in enumerate(obj):
            assert_lang_purity(it, f"{path}[{idx}]")


total_modes = 0
total_stages = 0
for reg in REGIONS:
    av_disk = os.path.join(PUBLIC_DIR, reg["boss_avatar"].lstrip("/").replace("/", os.sep))
    assert os.path.isfile(av_disk), f"Missing Boss Defense avatar: {av_disk}"
    for md in reg["modes"]:
        total_modes += 1
        for st in md["stages"]:
            total_stages += 1
            tm = st["team"]
            raw_author = tm.get("author") or ""
            if raw_author:
                assert raw_author in AUTHOR_TRANSLATIONS, f"Missing author_i18n translation for: {raw_author}"
                tm["author_i18n"] = AUTHOR_TRANSLATIONS[raw_author]
            for step_vi in tm["battle_steps"]["vi"]:
                assert not HANZI_RE.search(step_vi), f"Hanzi leak in battle_steps.vi: {step_vi}"
            for step_en in tm["battle_steps"]["en"]:
                assert not HANZI_RE.search(step_en), f"Hanzi leak in battle_steps.en: {step_en}"
                assert not VI_DIACRITIC_RE.search(step_en), f"VI leak in battle_steps.en: {step_en}"
            for step_zh in tm["battle_steps"]["zh"]:
                assert not VI_DIACRITIC_RE.search(step_zh), f"VI leak in battle_steps.zh: {step_zh}"

            ch = tm.get("champion_setup")
            if ch:
                ch_p = os.path.join(PUBLIC_DIR, ch["avatar_url"].lstrip("/").replace("/", os.sep))
                assert os.path.isfile(ch_p), f"Missing champion portrait: {ch_p}"
                for sk in ch.get("equipped_skills", []):
                    sk_p = os.path.join(PUBLIC_DIR, sk["icon_url"].lstrip("/").replace("/", os.sep))
                    assert os.path.isfile(sk_p), f"Missing champion skill icon: {sk_p}"
                if ch.get("unequip_skill"):
                    un_p = os.path.join(PUBLIC_DIR, ch["unequip_skill"]["icon_url"].lstrip("/").replace("/", os.sep))
                    assert os.path.isfile(un_p), f"Missing unequip skill icon: {un_p}"

            bd = tm.get("bondling_setup")
            if bd:
                bd_p = os.path.join(PUBLIC_DIR, bd["icon_url"].lstrip("/").replace("/", os.sep))
                assert os.path.isfile(bd_p), f"Missing bondling icon: {bd_p}"

PAYLOAD = {
    "version": "2026.1-global",
    "schedule": {
        "vi": "Thứ 7: 22:00 – 11:00 CN (10:00–23:00 Máy Chủ)",
        "en": "Saturday: 10:00 – 23:00 EST",
        "zh": "周六：10:00 – 23:00 美东",
    },
    "regions": REGIONS,
}

assert_lang_purity(PAYLOAD)

json_out_path = os.path.join(PUBLIC_DIR, "data", "boss_defense_i18n.json")
with open(json_out_path, "w", encoding="utf-8") as f:
    json.dump(PAYLOAD, f, ensure_ascii=False, indent=2)

js_out_path = os.path.join(PUBLIC_DIR, "boss_defense_data.js")
with open(js_out_path, "w", encoding="utf-8") as f:
    f.write("/* Auto-generated Global-Ready Saturday Boss Defense Compendium (VI / EN / ZH) */\n")
    f.write("window.ONMYOJI_BOSS_DEFENSE = ")
    json.dump(PAYLOAD, f, ensure_ascii=False, indent=2)
    f.write(";\n")

print(
    f"[OK] Built {len(REGIONS)} Boss Defense guides | {total_modes} presets | {total_stages} target stages -> {js_out_path}"
)

try:
    import apply_drive_vietsub_links
    apply_drive_vietsub_links.main()
except Exception:
    pass

import inject_boss_defense_video_theaters
inject_boss_defense_video_theaters.main()

