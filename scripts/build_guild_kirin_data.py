# -*- coding: utf-8 -*-
"""
Builds and strictly validates the Onmyoji Global Guild Kirin / Hunt (狩猎战 · 四大属性麒麟)
compendium (Nov–Dec 2026 Latest Meta, 4 Elemental Kirins ONLY — Universal Summary Removed,
100% Global-Server Live Roster, Pure 3-Language VI / EN / ZH) into:
  - public/guild_kirin_data.js        (window.ONMYOJI_GUILD_KIRIN)
  - public/data/guild_kirin_i18n.json (for MongoDB Atlas `guild_kirin` collection & REST API)
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC_DIR = os.path.join(ROOT, "public")
HUB_PATH = os.path.join(PUBLIC_DIR, "data", "hub_i18n.json")
REL_BASE = "https://github.com/18xjulyy/cam-nang-onmyoji/releases/download/gp-videos-v1"

with open(HUB_PATH, encoding="utf-8") as f:
    HUB = json.load(f)

HERO_BY_CN = {h["name"]["zh"]: h for h in HUB["shikigami"]}

# Verified Global-Server Live Shikigami Roster (as of Dec 2026 / Jan 2027, incl. Sakuya Dec 9, 2026)
GLOBAL_RELEASED_ALLOWLIST = {
    "神无月",
    "卑弥呼",
    "咲耶",
    "食灵",
    "帝释天",
    "葛叶",
    "蝎女",
}

for ck in GLOBAL_RELEASED_ALLOWLIST:
    assert ck in HERO_BY_CN, f"Missing Shikigami in hub_i18n.json: {ck}"

S = {
    "fortune_cat": "/local-assets/soul_icons/fortune_cat.png",
    "azure": "/local-assets/soul_icons/azure_basan.png",
    "tree_nymph": "/cdn-img/suit/300023.png",
    "sea_sprite": "/local-assets/soul_icons/sea_sprite.png",
    "kyokotsu": "/local-assets/soul_icons/kyokotsu.png",
    "tsuchigumo": "/local-assets/soul_icons/tsuchigumo.png",
    "odokuro": "/local-assets/soul_icons/odokuro.png",
    "namazu": "/local-assets/soul_icons/namazu.png",
    "shinkirou": "/local-assets/soul_icons/shinkirou.png",
    "one_leaf": "/cdn-img/suit/300055.png",
    "abura_akago": "/local-assets/soul_icons/abura_akago.png",
    "nuribotoke": "/local-assets/soul_icons/nuribotoke.png",
    "wispzoa": "/local-assets/soul_icons/wispzoa.png",
    "merrow": "/local-assets/soul_icons/merrow.png",
    "possessor": "/local-assets/soul_icons/possessor.png",
    "dangler": "/local-assets/soul_icons/dangler.png",
    "prosperity_arrow": "/local-assets/soul_icons/prosperity_arrow.png",
}

for s_key, s_url in S.items():
    disk_p = os.path.join(PUBLIC_DIR, s_url.lstrip("/").replace("/", os.sep))
    assert os.path.isfile(disk_p), f"Missing soul icon file on disk: {s_key} -> {disk_p}"

CHAMPIONS = {
    "fujiwara_kirin": {
        "key": "fujiwara",
        "spd": 142,
        "avatar_url": "/assets/champions/ingame_skills/O7a.jpg",
        "name": {"vi": "Fujiwara no Michinaga", "en": "Fujiwara no Michinaga", "zh": "藤原道长"},
        "role_tag": {
            "vi": "Tốc 142 • Cầm Nguyệt Tề Minh + Vịnh Thán Xảo Vận (Tháo Điều Luật Nhuận Tâm)",
            "en": "SPD 142 • Moontune Resonance + Elegant Chant (Unequip Harmonious Tuning)",
            "zh": "142速 · 琴月齐鸣 + 咏叹巧韵（务必卸载被动调律润心）",
        },
        "equipped_skills": [
            {
                "icon_url": "/assets/champions/ingame_skills/O7skill5.png",
                "name": {"vi": "Cầm Nguyệt Tề Minh", "en": "Moontune Resonance", "zh": "琴月齐鸣"},
                "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O7skill4.png",
                "name": {"vi": "Vịnh Thán Xảo Vận", "en": "Elegant Chant", "zh": "咏叹巧韵"},
                "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O7skill6.png",
                "name": {"vi": "Chư Luật Tinh Thông", "en": "Rhythm Mastery", "zh": "诸律精通"},
                "kind": {"vi": "Nội tại • Cấp 5", "en": "Passive • Lv.5", "zh": "被动 · Lv.5"},
            },
            {
                "icon_url": "/assets/champions/ingame_skills/O7skill8.png",
                "name": {"vi": "Dư Âm Nhập Mộng", "en": "Dream Echoes", "zh": "余音入梦"},
                "kind": {"vi": "Nội tại • Cấp 5", "en": "Passive • Lv.5", "zh": "被动 · Lv.5"},
            },
        ],
        "unequip_skill": {
            "icon_url": "/assets/champions/ingame_skills/O7skill7.png",
            "name": {"vi": "Điều Luật Nhuận Tâm", "en": "Harmonious Tuning", "zh": "调律润心"},
            "kind": {"vi": "Bắt buộc tháo bỏ", "en": "Must Unequip", "zh": "务必卸下"},
        },
    },
}

BONDLINGS = {
    "lunar_lepus_unison": {
        "icon_url": "/local-assets/bondling_icons/moon_rabbit.png",
        "name": {
            "vi": "Khế Linh Lunar Lepus (3 Tề Minh • Nhiều Xảo Vận)",
            "en": "Lunar Lepus Bondling (3x Unison • Multi-Chant)",
            "zh": "月魔兔契灵（三齐鸣多巧韵）",
        },
        "imprint_note": {
            "vi": "Mỗi ấn Cầm Nguyệt Tề Minh cộng +10% Công, mỗi ấn Xảo Vận cộng +3% Công; nhớ tháo nội tại Điều Luật Nhuận Tâm để Fujiwara mở Cầm Nguyệt sớm nhất",
            "en": "Each Moontune Resonance imprint adds +10% ATK and each Chant imprint adds +3% ATK; unequip Harmonious Tuning so Fujiwara deploys Moon Zither on curve",
            "zh": "优先选择三琴月齐鸣+多咏叹巧韵的月魔兔契灵，务必卸载被动技能“调律润心”以加快开出琴月加成",
        },
    },
    "tomb_guard_unison": {
        "icon_url": "/local-assets/bondling_icons/tomb_guard.png",
        "name": {
            "vi": "Khế Linh Tomb Guard (3 Tề Minh • Nhiều Xảo Vận)",
            "en": "Tomb Guard Bondling (3x Unison • Multi-Chant)",
            "zh": "镇墓兽契灵（三齐鸣多巧韵）",
        },
        "imprint_note": {
            "vi": "Chuyên trị Lôi Kỳ Lân: đòn sấm AoE của Lôi Kỳ Lân ép máu Fujiwara kích hoạt bùa tăng STCM Tomb Guard, kết hợp 3 ấn Tề Minh tối đa hóa sát thương",
            "en": "Tailored for Lightning Kirin: Lightning Kirin's AoE shocks drop Fujiwara's HP to trigger Tomb Guard CRIT DMG amplification alongside 3x Unison imprints",
            "zh": "雷麒麟专属契灵：利用雷麒麟群体雷击压低血线触发镇墓兽高额暴伤，搭配三齐鸣多巧韵术印",
        },
    },
}


def U(
    slot_num,
    cn_key,
    four_keys,
    two_keys,
    souls_i18n,
    stats_i18n,
    lock_i18n,
    note_i18n,
    is_green_mark=False,
    is_coop_slot=False,
):
    assert cn_key in GLOBAL_RELEASED_ALLOWLIST, f"Unverified hero blocked: {cn_key}"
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
        "is_coop_slot": is_coop_slot,
        "four_icons": four_icons,
        "two_icons": two_icons,
        "souls": souls_i18n,
        "stats": stats_i18n,
        "skill_lock": lock_i18n,
        "note": note_i18n,
    }


def streams_for(bvid: str) -> dict:
    return {
        "1080p": f"{REL_BASE}/{bvid}_1080p.mp4",
        "720p": f"{REL_BASE}/{bvid}_720p.mp4",
    }


REGIONS = [
    # =========================================================================
    # 1. MONDAY — FIRE KIRIN (Hỏa Kỳ Lân)
    # =========================================================================
    {
        "key": "fire",
        "order": 1,
        "kind": "elemental",
        "day_index": 0,
        "boss_cn": "葛叶",
        "boss_heroid": HERO_BY_CN["葛叶"]["heroid"],
        "boss_avatar": "/assets/kirin/kirin_fire4.png",
        "est_time": {
            "vi": "Thứ 2 Máy Chủ (Sáng T3 VN)",
            "en": "Monday 19:00–21:00 EST",
            "zh": "周一 19:00–21:00 美东",
        },
        "short_name": {
            "vi": "Thứ 2: Hỏa Kỳ Lân",
            "en": "Mon: Fire Kirin",
            "zh": "周一：火麒麟",
        },
        "title": {
            "vi": "Hỏa Kỳ Lân (Thứ 2 Máy Chủ / Sáng Thứ 3 VN) — Giáo Án Mới Nhất T11–T12/2026: Kuzunoha × Sakuya (5+1 Hiệp Chiến)",
            "en": "Fire Kirin (Monday EST) — Latest Nov–Dec 2026 Meta: Kuzunoha × Sakuya (5+1 Co-op)",
            "zh": "火麒麟（周一狩猎战）— 2026年11–12月最新葛叶 × 咲耶 5+1协战高分攻略",
        },
        "desc": {
            "vi": "Cập nhật mới nhất tháng 11–12/2026 sau khi Sakuya ra mắt Global và Kuzunoha điều chỉnh cơ chế Hợp Thủ: bản Treo Tự Động 100% đạt 340M–500M+ chỉ với 1 chạm, kèm quy trình Đua Top 3 Tăng Tốc vượt mốc 450M–650M+.",
            "en": "Updated Nov–Dec 2026 meta featuring Global-live Sakuya and post-adjustment Kuzunoha: includes a 1-click 100% Full-Auto 340M–500M+ preset plus the 3-Speed Co-Guard Rank #1 rotation for 450M–650M+.",
            "zh": "2026年11–12月最新火麒麟攻略（适配咲耶上线与葛叶平衡调整后新轴）：涵盖点开始即全自动挂机3.4亿～5亿+阵容与3加速冲榜4.5亿+流程。",
        },
        "gimmick_tag": {
            "vi": "Tự Động 340M–500M+ • Đua Top 3 Tăng Tốc",
            "en": "Full Auto 340M–500M+ • 3-Speed Rank #1",
            "zh": "全自动3.4亿～5亿+ · 3加速冲榜",
        },
        "search_aliases": "fire kirin hoa ky lan thu 2 monday kuzunoha sakuya himiko kannazuki shokurei taishakuten fujiwara",
        "rules": [
            {
                "vi": "Mượn ô thứ 6 trong mục Hiệp Chiến Kỳ Lân: Đội hình ra sân gồm 5 thức thần của bạn + 1 thức thần mượn từ thành viên Hội (thiếu hỗ trợ nào mượn hỗ trợ đó, đủ hết thì mượn Kuzunoha chỉ số cao nhất Hội).",
                "en": "Always fill the 6th Guild Co-op Borrow slot: Enter the Kirin lobby -> Co-op Assist to borrow whichever unit you lack, or borrow your Guild's highest-stat Kuzunoha carry.",
                "zh": "麒麟第6个式神务必从麒麟界面→「协战」向寮友借用：缺哪个辅助借哪个，全齐则借寮内最高面板葛叶。",
            },
            {
                "vi": "Ưu tiên Ngự Hồn Tiểu Kỳ Lân (mốc 70% • 40% máu): Cuồng Cốt > Phá Thế > Võng Thiết > bộ 2 Chí Mạng/Công. Lưu ý Châm Nữ là Ngự Hồn âm sát thương vì làm loạn thứ tự Ẩn Niệm khiến đoạn cuối của Kuzunoha hụt 60% khuếch đại!",
                "en": "Mini-Kirin Soul priority (70% • 40% HP splits): Kyokotsu > Shadow > Claws > CRIT/ATK 2pc. Avoid Seductress Mini-Kirins — extra Seductress procs disrupt Possessor's hit order and cost Kuzunoha's final hit its 60% boost!",
                "zh": "小麒麟御魂优先级：狂骨＞破势＞网切＞暴击/攻击两件套；注意针女是负收益御魂，会打乱隐念顺序导致葛叶最后一段吃不到60%加成！",
            },
            {
                "vi": "Chỉ cần lắp 85% Chí Mạng cho Kuzunoha: Chỉ cần hạ 1 Tiểu Kỳ Lân mang bộ 2 Chí Mạng (trừ Châm Nữ) ở đợt tách đầu tiên là Kuzunoha tự tròn 100% Chí Mạng, dồn toàn bộ dòng phụ sang STCM (chưa có Sakuya có thể thay bằng Sasori kỹ năng 5-1-5).",
                "en": "85% CRIT Kuzunoha tech: Absorbing any CRIT-set Mini-Kirin grants +15% CRIT to cap at 100% CRIT, freeing substats for maximum CRIT DMG (if lacking Sakuya, substitute 5-1-5 skill Sasori).",
                "zh": "隐土葛叶面板仅需85%暴击，吃到任意一个暴击御魂小麒麟即可满暴；没有咲耶可替换为速攻生蝎女（需满3不满2技能）。",
            },
        ],
        "modes": [
            {
                "mode_key": "fire_full_auto",
                "badge": {
                    "vi": "Treo Tự Động 100% • 14/12/2026",
                    "en": "100% Full Auto • Dec 14, 2026",
                    "zh": "全自动挂机 · 2026-12-14最新",
                },
                "title": {
                    "vi": "Phương Án 1: Treo Tự Động 100% Kuzunoha × Sakuya 120 Tốc (Đơn Cuồng Cốt 340M–500M+)",
                    "en": "Option 1: 100% Full-Auto Kuzunoha × 120-SPD Sakuya (340M–500M+ Hands-Free)",
                    "zh": "方案一：全自动挂机 葛叶 × 120速火灵咲耶（单狂骨3.4亿、上限5亿+）",
                },
                "subtitle": {
                    "vi": "Nhập mã đội hình đã khóa sẵn kỹ năng, bấm Bắt Đầu là treo máy 100% từ đầu tới cuối dùng chung được cho cả Hỏa & Thủy Kỳ Lân",
                    "en": "Lineup code pre-configures all skill locks — press Start for 100% hands-free Full Auto reusable across both Fire and Water Kirin",
                    "zh": "阵容码已预设全部技能锁定，点战斗开始即可全程挂机，水火麒麟直接通用",
                },
                "stages": [
                    {
                        "stage_key": "fire_auto_340m",
                        "floor_badge": {
                            "vi": "Treo Máy 1 Chạm (Dùng Chung Hỏa & Thủy)",
                            "en": "1-Click Full Auto (Fire & Water Shared)",
                            "zh": "水火通用全自动挂机版",
                        },
                        "time_badge": {
                            "vi": "340M–500M+ • 3.5 Phút",
                            "en": "340M–500M+ • 3.5 Mins",
                            "zh": "3.4亿～5亿+ · 零操作",
                        },
                        "mechanic_note": {
                            "vi": "Sakuya giữ nguyên tốc gốc 120 mang Hỏa Linh; Himiko bắt buộc mang thuần Điệu Bình Hỏa (Thủ >750, không ghép Lung Xa) để dùng chung mượt sang cả Thủy Kỳ Lân. Giây 82 Fujiwara tự mở Cầm Nguyệt đẩy sát thương vọt qua 340M+!",
                            "en": "Keep Sakuya at base 120 SPD on Azure Basan; build Himiko on pure Tsurubebi (DEF >750, no Oboroguruma 2pc) so the exact preset works on Water Kirin too. Fujiwara opens Moon Zither at ~82s for a 340M+ finish!",
                            "zh": "咲耶卡120原速带火灵，卑弥呼带纯钓瓶火（防御>750、不带胧车以便水火通用），约82秒自动开出琴月加成轻松破3.4亿！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Tự Động 100% • 340M–500M+",
                                "en": "100% Full Auto • 340M–500M+",
                                "zh": "全自动挂机 · 3.4亿～5亿+",
                            },
                            "title": {
                                "vi": "Kannazuki + Himiko + Sakuya + Shokurei + Taishakuten + Kuzunoha (5+1 Hiệp Chiến)",
                                "en": "Kannazuki + Himiko + Sakuya + Shokurei + Taishakuten + Kuzunoha (5+1 Co-op)",
                                "zh": "神无月 + 卑弥呼 + 咲耶 + 食灵 + 帝释天 + 葛叶（5+1寮友协战）",
                            },
                            "lineup_code": "|TA|e4b3234d8367ceb2edf57e5b1d96d440",
                            "bvid": "BV17pC9zuEj8",
                            "video_url": "https://www.bilibili.com/video/BV17pC9zuEj8",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV17pC9zuEj8",
                            "video_streams": streams_for("BV17pC9zuEj8"),
                            "author": "惰落珈百璃",
                            "author_i18n": {
                                "vi": "Đọa Lạc Già Bách Ly • 14/12/2026",
                                "en": "Duoluo Jiabaili • 2026-12-14",
                                "zh": "惰落珈百璃 · 2026-12-14",
                            },
                            "speed_axis": {
                                "vi": "Kannazuki (>241) > Himiko (>240) > Fujiwara (142) > Sakuya (120 cố định) > Shokurei (>=119) > Taishakuten (>=111) > Kuzunoha (Tốc tùy ý)",
                                "en": "Kannazuki (>241) > Himiko (>240) > Fujiwara (142) > Sakuya (fixed 120) > Shokurei (>=119) > Taishakuten (>=111) > Kuzunoha (Any SPD)",
                                "zh": "神无月 (>241) > 卑弥呼 (>240) > 藤原道长 (142) > 咲耶 (固定120速) > 食灵 (≥119) > 帝释天 (≥111) > 葛叶 (速度随意)",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["lunar_lepus_unison"],
                            "members": [
                                U(
                                    1,
                                    "神无月",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm (Bộ 4)", "en": "Merrow / Co-Potential (4pc)", "zh": "共潜四件套"},
                                    {"vi": "Tốc / Kháng / Máu", "en": "SPD / RES / HP", "zh": "速 / 抗 / 生"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc >241 (thiếu tốc có thể hạ xuống 230/220 cùng Himiko), ưu tiên Kháng Hiệu Ứng để giải trừ thiêu đốt ổn định",
                                        "en": "SPD >241 (can scale down to 230/220 alongside Himiko), stack Effect RES to dispel burn debuffs",
                                        "zh": "速度>241（速度不够可与卑同步降至230/220速），堆效果抵抗防减益干扰",
                                    },
                                ),
                                U(
                                    2,
                                    "卑弥呼",
                                    ["dangler"],
                                    [],
                                    {"vi": "Thuần Điệu Bình Hỏa (Không Lung Xa)", "en": "Pure Tsurubebi (No Oboroguruma)", "zh": "纯钓瓶火（禁带胧车）"},
                                    {"vi": "Tốc / Kháng / Thủ (>750 Thủ)", "en": "SPD / RES / DEF (>750 DEF)", "zh": "速 / 抗 / 防（防御>750）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc >240, Phòng Thủ >750, bắt buộc thuần Điệu Bình Hỏa không ghép Lung Xa để dùng chung trực tiếp cho cả Thủy Kỳ Lân",
                                        "en": "SPD >240, DEF >750; strictly pure Tsurubebi without Oboroguruma so the preset also works seamlessly on Water Kirin",
                                        "zh": "速度>240、防御>750，务必纯钓瓶火不带胧车（带胧车打水麒麟会放不出金莲就提前幻化）",
                                    },
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh (Tốc Gốc 120)", "en": "Azure Basan (Base 120 SPD)", "zh": "火灵（固定120原速）"},
                                    {"vi": "Công / Kháng / Máu (0 Tốc)", "en": "ATK / RES / HP (0 Bonus SPD)", "zh": "攻 / 抗 / 生（零副速）"},
                                    {"vi": "Tự động mở Chiêu 3 trừ giáp", "en": "Auto Skill 3 DEF Shred", "zh": "全程妖术减防"},
                                    {
                                        "vi": "Giữ đúng tốc gốc 120 mang Hỏa Linh + Kháng cao; chưa có Sakuya có thể thay bằng Sasori (Tốc/Công/Máu, kỹ năng 5-1-5)",
                                        "en": "Keep exact 120 base SPD on Azure Basan with Effect RES; if lacking Sakuya, substitute 5-1-5 skill Sasori (SPD/ATK/HP)",
                                        "zh": "固定120原速带火灵堆抵抗；若无咲耶可换为速攻生蝎女（需满3不满2技能）",
                                    },
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["nuribotoke"],
                                    [],
                                    {"vi": "Đồ Phật", "en": "Nuribotoke", "zh": "涂佛四件套"},
                                    {"vi": "Công / Kháng / Công", "en": "ATK / RES / ATK", "zh": "攻 / 抗 / 攻"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc >=119, ưu tiên Kháng Hiệu Ứng cao (~150%+) để duy trì Bữa Tiệc và +15% sát thương Đồ Phật không đứt nhịp",
                                        "en": "SPD >=119, stack high Effect RES (~150%+) to keep Feast recording and +15% Nuribotoke DMG active",
                                        "zh": "速度≥119，高效果抵抗（约160%），稳定覆盖涂佛增伤与飨食记录",
                                    },
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["abura_akago"],
                                    ["prosperity_arrow"],
                                    {"vi": "Du Xích Tử + Đạo Hà Tuệ Tiễn", "en": "Abura-akago + Prosperity Arrow", "zh": "油赤子 + 稻荷穗箭"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Tự động gắn Kim Liên", "en": "Auto Golden Lotus", "zh": "自动挂金莲"},
                                    {
                                        "vi": "Du Xích Tử tăng Thủ sống sót, bộ 2 Đạo Hà Tuệ Tiễn giúp kéo 10% thanh hành động cho Fujiwara (thiếu Tuệ Tiễn dùng thuần Du Xích Tử hoặc set lẻ)",
                                        "en": "Abura-akago boosts survivability while Prosperity Arrow advances Fujiwara's action bar by 10% (pure Abura-akago or broken triple-ATK also works)",
                                        "zh": "油赤子提高防御生存、稻荷穗箭拉条10%藤原道长（无穗箭可用纯油赤子或散件攻攻攻）",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm + Thổ Tri Thù", "en": "Possessor + Tsuchigumo", "zh": "隐念 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM (85%–100% CM)", "en": "ATK / ATK / CRIT DMG (85%–100% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击即可）"},
                                    {"vi": "Tự động Soán Vị & Xả Độc", "en": "Auto Usurp & Detonate", "zh": "自动幻化群轰"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: Tốc tùy ý, chỉ cần 85% Chí Mạng (ăn 1 Tiểu Kỳ Lân hệ Chí Mạng là đủ 100% CM) để tối đa hóa Công × STCM",
                                        "en": "Slot #6 Guild Co-op Borrow: Any SPD, 85% CRIT suffices (1 CRIT Mini-Kirin caps at 100% CRIT) for maximum ATK × CRIT DMG",
                                        "zh": "第6号寮友协战位：速度随意，85%暴击即可（吃1只暴击御魂小麒麟即满暴），极限堆输出指标",
                                    },
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Tại giao diện Hỏa Kỳ Lân, bấm «Hiệp Chiến» để mượn thức thần thứ 6 từ đồng đội trong Hội (ưu tiên mượn Kuzunoha Ẩn Niệm + Thổ Tri Thù chỉ số cao).",
                                    "Tháo bỏ nội tại «Điều Luật Nhuận Tâm» của Fujiwara và lắp Khế Linh Lunar Lepus (3 Cầm Nguyệt Tề Minh + nhiều Xảo Vận).",
                                    "Nhập mã đội hình |TA|e4b3234d8367ceb2edf57e5b1d96d440 (đã cài sẵn khóa kỹ năng), vào trận bấm Tự Động 100% không cần chấm dấu thủ công.",
                                    "Ở 2 đợt tách Tiểu Kỳ Lân (70% & 40% máu), nếu muốn tối ưu kỷ lục trên 450M+ có thể thoát game đăng nhập lại hủy trận (không mất lượt) khi gặp Tiểu Kỳ Lân mang Châm Nữ.",
                                ],
                                "en": [
                                    "On the Fire Kirin lobby, open 'Co-op Assist' to borrow your 6th Shikigami from a guildmate (ideally a top-stat Possessor + Tsuchigumo Kuzunoha).",
                                    "Unequip Fujiwara's 'Harmonious Tuning' passive and equip a 3-Unison Lunar Lepus Bondling.",
                                    "Import lineup code |TA|e4b3234d8367ceb2edf57e5b1d96d440 (pre-configured skill locks) and let Full Auto run hands-free from start to finish.",
                                    "During the 70% & 40% HP Mini-Kirin splits, Kyokotsu and Shadow Mini-Kirins yield the highest 450M–500M+ ceiling (relog-cancelling mid-fight does not consume attempts).",
                                ],
                                "zh": [
                                    "在火麒麟界面点击「协战」借用第6个式神（全齐时优先借高面板隐土葛叶）。",
                                    "卸载藤原道长被动“调律润心”，携带三齐鸣多巧韵月魔兔契灵。",
                                    "导入阵容码 |TA|e4b3234d8367ceb2edf57e5b1d96d440（已预设好全部技能），开局直接全自动挂机无需任何手动标记。",
                                    "两波小麒麟出狂骨、破势时上限可达4.5亿～5亿+；若遇到负收益针女小麒麟可大退重登取消战斗重打（不扣次数）。",
                                ],
                            },
                        },
                    },
                ],
            },
            {
                "mode_key": "fire_climb_3spd",
                "badge": {
                    "vi": "Đua Top Hạng 1 • 25/11/2026",
                    "en": "Rank #1 Climb • Nov 25, 2026",
                    "zh": "3加速冲榜 · 2026-11-25新轴",
                },
                "title": {
                    "vi": "Phương Án 2: Đua Top 3 Tăng Tốc Kuzunoha × Sakuya >144 Tốc (450M–650M+ Sau Điều Chỉnh)",
                    "en": "Option 2: 3-Speed Co-Guard Kuzunoha × >144 SPD Sakuya Climb (450M–650M+)",
                    "zh": "方案二：葛叶调整后3加速冲榜流程 × >144速火灵咲耶（4.5亿～6.5亿+）",
                },
                "subtitle": {
                    "vi": "Trục tốc mới sau bản cập nhật 25/11: Sakuya kéo Chiêu 2 đẩy nhanh 9 tầng Luật Âm cho Fujiwara và dồn 3 tầng tăng tốc Hợp Thủ nổ trọn 3 ấn Thổ Tri Thù",
                    "en": "Post-Nov-25 speed-tuned rotation: Sakuya pulls Fujiwara via Skill 2 to hit 9 Melody stacks early while stacking 3 Co-Guard speed buffs on Kuzunoha",
                    "zh": "针对葛叶拉条改为30%后的全新3加速时间轴：咲耶2技能拉道长极速叠满9律音，稳定打满三段土蜘蛛炸毒",
                },
                "stages": [
                    {
                        "stage_key": "fire_climb_450m",
                        "floor_badge": {
                            "vi": "Đua Top Hạng 1 (Trục 3 Hợp Thủ)",
                            "en": "Rank #1 Push (3x Co-Guard Speed)",
                            "zh": "冲榜极限版（3合守加速轴）",
                        },
                        "time_badge": {
                            "vi": "450M–650M+ • Thao Tác Đầu Trận",
                            "en": "450M–650M+ • Early Micro -> Auto",
                            "zh": "4.5亿～6.5亿+ · 前期细操后挂机",
                        },
                        "mechanic_note": {
                            "vi": "Đánh Hỏa Kỳ Lân vào trận đặt Dấu Xanh vào Kuzunoha (khác Thủy Kỳ Lân đặt vào Himiko). Đầu trận 0 sát thương nên nếu đợt Tiểu Kỳ Lân đầu không ra Cuồng Cốt/Phá Thế có thể thoát trực tiếp đánh lại ngay!",
                            "en": "On Fire Kirin, Green-Mark Kuzunoha on entry. Because early stacking deals 0 boss damage before the split, you can exit and retry immediately if Wave-1 Mini-Kirins lack Kyokotsu/Shadow!",
                            "zh": "打火麒麟进场绿标葛叶；前期叠层0伤害，若第一波小麒麟未刷出狂骨/破势可直接退出重开！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Đua Top Hạng 1 • 450M–650M+",
                                "en": "Rank #1 Push • 450M–650M+",
                                "zh": "冲榜登顶 · 4.5亿～6.5亿+",
                            },
                            "title": {
                                "vi": "Kannazuki + Himiko (>232.73) + Sakuya (>144) + Kuzunoha (85% CM) + Taishakuten + Shokurei",
                                "en": "Kannazuki + Himiko (>232.73) + Sakuya (>144) + Kuzunoha (85% CRIT) + Taishakuten + Shokurei",
                                "zh": "神无月 + 卑弥呼 (>232.73) + 咲耶 (>144) + 85暴葛叶 + 帝释天 + 木魅食灵",
                            },
                            "lineup_code": "",
                            "bvid": "BV1bnyBzEEwb",
                            "video_url": "https://www.bilibili.com/video/BV1bnyBzEEwb",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1bnyBzEEwb",
                            "video_streams": streams_for("BV1bnyBzEEwb"),
                            "author": "Kinyoki",
                            "author_i18n": {
                                "vi": "Kinyoki • 25/11/2026",
                                "en": "Kinyoki • 2026-11-25",
                                "zh": "Kinyoki · 2026-11-25",
                            },
                            "speed_axis": {
                                "vi": "Kannazuki > Himiko (>232.73) > Sakuya (>144) > Fujiwara (142) > Kuzunoha (117–126) + Taishakuten & Shokurei (Tốc tùy ý)",
                                "en": "Kannazuki > Himiko (>232.73) > Sakuya (>144) > Fujiwara (142) > Kuzunoha (117–126) + Taishakuten & Shokurei (Any SPD)",
                                "zh": "神无月 > 卑弥呼 (>232.73) > 咲耶 (>144) > 藤原道长 (142) > 葛叶 (117–126) + 帝释天、食灵（速度随意）",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["lunar_lepus_unison"],
                            "members": [
                                U(
                                    1,
                                    "神无月",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm", "en": "Merrow / Co-Potential", "zh": "共潜四件套"},
                                    {"vi": "Tốc / Kháng / Máu", "en": "SPD / RES / HP", "zh": "速 / 抗 / 生"},
                                    {"vi": "Khóa Yêu Thuật", "en": "Lock Skill", "zh": "全程锁妖术"},
                                    {
                                        "vi": "Nhanh nhất đội (> Himiko), ưu tiên chỉ số Kháng Hiệu Ứng để giữ mạch cấp lửa và 5 tầng Thần Lực",
                                        "en": "Fastest unit (> Himiko), prioritize Effect RES for uninterrupted Divine Power stacking",
                                        "zh": "全队一速（快于卑弥呼），指标效果抵抗，稳定提供神力增伤",
                                    },
                                ),
                                U(
                                    2,
                                    "卑弥呼",
                                    ["dangler"],
                                    [],
                                    {"vi": "Điệu Bình Hỏa", "en": "Tsurubebi", "zh": "钓瓶火四件套"},
                                    {"vi": "Tốc / Kháng / Thủ", "en": "SPD / RES / DEF", "zh": "速 / 抗 / 防"},
                                    {"vi": "Khóa Chiêu 2", "en": "Lock Skill 2", "zh": "全程锁2技能"},
                                    {
                                        "vi": "Chuẩn tốc >232.73 (tương thích mọi Kuzunoha từ 117–126 tốc theo công thức 3 tầng tăng tốc Hợp Thủ)",
                                        "en": "Tuned >232.73 SPD (covers any 117–126 SPD Kuzunoha under the 3x Co-Guard speed formula)",
                                        "zh": "配速>232.73即可通配117–126速葛叶吃满3层合守加速",
                                    },
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵四件套"},
                                    {"vi": "Công / Kháng / Công (>144 Tốc)", "en": "ATK / RES / ATK (>144 SPD)", "zh": "攻 / 抗 / 攻（速度>144）"},
                                    {"vi": "Lượt 1 Chiêu 3 -> Khóa Chiêu 2", "en": "Turn 1 S3 -> Lock S2", "zh": "首轮开3后改锁2技能"},
                                    {
                                        "vi": "Tốc >144: lượt đầu mở Chiêu 3 trừ giáp, sau đó khóa Chiêu 2 kéo Fujiwara tích nhanh 9 tầng Luật Âm",
                                        "en": "SPD >144: opens with Skill 3 DEF shred, then locks Skill 2 to pull Fujiwara toward 9 Melody stacks",
                                        "zh": "速度>144：首轮放3技能挂减防，随后改锁2技能拉道长加速叠满9律音",
                                    },
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["tree_nymph"],
                                    [],
                                    {"vi": "Mộc Mị", "en": "Tree Nymph", "zh": "木魅四件套"},
                                    {"vi": "Công / Kháng / Công", "en": "ATK / RES / ATK", "zh": "攻 / 抗 / 攻"},
                                    {"vi": "Vào trận khóa Chiêu 4 Hợp Thủ", "en": "Lock Skill 4 Co-Guard", "zh": "进场锁4技能合守"},
                                    {
                                        "vi": "Mang Mộc Mị rút Quỷ Hỏa Kỳ Lân để hạn chế Boss tung đại chiêu, vào trận khóa Hợp Thủ cấp tầng tăng tốc cho Kuzunoha",
                                        "en": "Tree Nymph drains Kirin's orbs to reduce Boss ultimates; lock Co-Guard on entry to feed speed stacks to Kuzunoha",
                                        "zh": "携带木魅扣火减少麒麟开大频率，进场切锁4技能合守给葛叶叠加速",
                                    },
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ Tối Đa Công", "en": "Broken Max-ATK Set", "zh": "散件极限攻击"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Khóa Chiêu 2 Kim Liên", "en": "Lock Skill 2 Lotus", "zh": "全程锁2技能金莲"},
                                    {
                                        "vi": "Khóa Chiêu 2 đầu trận để không gây sát thương trước khi tách Tiểu Kỳ Lân và gắn Kim Liên chuẩn xác",
                                        "en": "Locks Skill 2 from start for 0 early damage and clean Golden Lotus application",
                                        "zh": "预设锁妖术2，保证前期0伤害并精准挂上金莲",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm / Phiến Diệp + Thổ Tri Thù", "en": "Possessor / One-Leaf + Tsuchigumo", "zh": "隐念 / 片叶 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM (85% CM)", "en": "ATK / ATK / CRIT DMG (85% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击）"},
                                    {"vi": "Khóa Chiêu 2 kéo Fujiwara -> Yêu Thuật", "en": "S2 Pull Fujiwara -> Auto Skill", "zh": "前期锁2拉道长 → 满层切妖术"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: 85% Chí Mạng (tốc 117–126), ăn Tiểu Kỳ Lân Cuồng Cốt + Phá Thế đẩy sát thương vượt 450M–650M+",
                                        "en": "Slot #6 Guild Co-op Borrow: 85% CRIT (117–126 SPD), reaches 450M–650M+ when absorbing Kyokotsu + Shadow Mini-Kirins",
                                        "zh": "第6号寮友协战位：85%暴击（117–126速），吃到狂骨+破势小麒麟轻松冲上4.5亿～6.5亿+",
                                    },
                                    is_green_mark=True,
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Cài sẵn Kannazuki & Fujiwara Yêu Thuật; Himiko, Kuzunoha, Taishakuten khóa Chiêu 2; vào trận chuyển Shokurei khóa Hợp Thủ và đặt Dấu Xanh vào Kuzunoha.",
                                    "Sau khi Himiko kéo Kuzunoha lượt đầu, chuyển ngay Dấu Xanh sang Fujiwara để Kuzunoha và Sakuya (khóa Chiêu 2 sau lượt đầu) liên tục kéo Fujiwara.",
                                    "Khi Kuzunoha Soán Vị xong: nhanh tay khóa lại Chiêu 2 kéo Fujiwara thêm 1 nhịp rồi tắt Dấu Xanh để Kuzunoha quét Tiểu Kỳ Lân; tiếp tục kéo tới khi Fujiwara đủ 9 Luật Âm.",
                                    "Fujiwara đủ 9 Luật Âm mở Cầm Nguyệt, bấm Hợp Thủ 2 lần rồi khóa Chiêu 2; chuyển Kuzunoha về Yêu Thuật treo máy tới cuối (ở mốc 02:30 có thể chuyển Kuzunoha Đánh Thường hạ Tiểu Hỏa Kỳ Lân để ăn +50% Công).",
                                ],
                                "en": [
                                    "Preset Kannazuki & Fujiwara on Skill, Himiko/Kuzunoha/Taishakuten on Skill 2; on entry lock Shokurei on Co-Guard and Green-Mark Kuzunoha.",
                                    "Right after Himiko's first pull on Kuzunoha, move Green Mark to Fujiwara so Kuzunoha and Sakuya (locking S2 after her first S3) pull Fujiwara repeatedly.",
                                    "After Kuzunoha Usurps: tap Skill 2 once on Fujiwara, clear Green Mark so Kuzunoha wipes the Mini-Kirins, then pull Fujiwara once more to reach 9 Melody stacks.",
                                    "Once Fujiwara hits 9 Melody stacks and casts Moon Zither, cast Co-Guard twice then lock Fujiwara Skill 2 and leave Kuzunoha on Full Auto to the end.",
                                ],
                                "zh": [
                                    "预设神无月、道长妖术，卑、葛、帝锁2；进场食灵锁4技能合守，火麒麟开局绿标葛叶。",
                                    "卑弥呼首次2拉葛叶后立刻改绿标道长；咲耶首轮放3后改锁2，配合葛叶连续拉道长叠律音。",
                                    "葛叶归源幻化后立刻切2拉一次道长，取消绿标让葛叶开大清小麒麟，随后再补拉道长叠满9层律音。",
                                    "道长满9律音开出琴月后，点两次合守再锁2技能，葛叶切妖术全程挂机至结算（2分30秒可切普攻收对应属性小麒麟吃50%加攻）。",
                                ],
                            },
                        },
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # 2. TUESDAY — WIND KIRIN (Phong Kỳ Lân)
    # =========================================================================
    {
        "key": "wind",
        "order": 2,
        "kind": "elemental",
        "day_index": 1,
        "boss_cn": "葛叶",
        "boss_heroid": HERO_BY_CN["葛叶"]["heroid"],
        "boss_avatar": "/assets/kirin/kirin_wind4.png",
        "est_time": {
            "vi": "Thứ 3 Máy Chủ (Sáng T4 VN)",
            "en": "Tuesday 19:00–21:00 EST",
            "zh": "周二 19:00–21:00 美东",
        },
        "short_name": {
            "vi": "Thứ 3: Phong Kỳ Lân",
            "en": "Tue: Wind Kirin",
            "zh": "周二：风麒麟",
        },
        "title": {
            "vi": "Phong Kỳ Lân (Thứ 3 Máy Chủ / Sáng Thứ 4 VN) — Giáo Án T12/2026: Auto 580M & Đua Top 734M+ (5+1 Hiệp Chiến)",
            "en": "Wind Kirin (Tuesday EST) — Dec 2026 Meta: 580M Full Auto & 734M+ 3-Speed Climb (5+1 Co-op)",
            "zh": "风麒麟（周二狩猎战）— 2026年12月最新全自动5.8亿 & 3加速冲榜7.3亿攻略",
        },
        "desc": {
            "vi": "Phong Kỳ Lân có cơ chế đẩy lùi thanh hành động cực khó chịu nhưng lại là Boss duy nhất để đòn AoE Tự Động ăn trọn +50% Công từ Tiểu Hỏa Kỳ Lân (Hỏa khắc Phong): bản Treo Tự Động ngày 15/12 đạt 554M–580M+, bản Đua Top ngày 21/12 cán mốc 734.85M!",
            "en": "Wind Kirin pushes back action bars aggressively, yet it is the ONLY Kirin where Auto AoE naturally claims the +50% ATK Fire Mini-Kirin bonus (Fire counters Wind): Dec 15 Full-Auto hits 554M–580M+, while Dec 21 3-Speed Climb reaches 734.85M!",
            "zh": "针对风麒麟高频推条减速定制的12月最新双方案，且风麒麟是唯一全自动AOE即可吃到右二火属性小麒麟50%加攻的首领：挂机版5.8亿、3加速冲榜版高达7.34亿！",
        },
        "gimmick_tag": {
            "vi": "Tự Động 580M • Đua Top 734M+ Ăn +50% Công",
            "en": "Full Auto 580M • 734M+ Climb (+50% ATK)",
            "zh": "全自动5.8亿 · 3加速冲榜7.34亿",
        },
        "search_aliases": "wind kirin phong ky lan thu 3 tuesday kuzunoha sakuya himiko kannazuki shokurei taishakuten fujiwara",
        "rules": [
            {
                "vi": "Vì sao Phong Kỳ Lân nổ sát thương cao nhất tuần (580M–900M): Đòn AoE xét theo thứ tự vị trí nên luôn hạ Tiểu Hỏa Kỳ Lân đứng thứ 2 bên phải — nhờ Hỏa khắc Phong nên Kuzunoha tự động nhận luôn +50% Tấn Công ngay cả khi treo Auto!",
                "en": "Why Wind Kirin reaches 580M–900M: AoE hit resolution strikes the right-2nd Fire Mini-Kirin first — because Fire counters Wind, Kuzunoha automatically claims its +50% ATK buff even on Full Auto!",
                "zh": "风麒麟天然高分原理：群体AOE按站位依次结算会优先击杀右二火属性小麒麟，因火克风，风麒麟是唯一开自动开大就能白嫖50%属性加攻的麒麟！",
            },
            {
                "vi": "Chuẩn tốc Taishakuten >=142 ở bản Tự Động: Dưới áp lực đẩy thanh hành động của Phong Kỳ Lân, Taishakuten tốc 138 đôi khi chưa kịp cắm Kim Liên trước lúc Soán Vị — nâng lên >142 tốc kèm Đạo Hà Tuệ Tiễn sẽ ổn định 100%.",
                "en": "Keep Taishakuten >142 SPD on Full Auto: Under Wind Kirin's turn pushback, a 138-SPD Taishakuten can occasionally miss Golden Lotus before Usurp — tuning >142 SPD with Prosperity Arrow makes it 100% consistent.",
                "zh": "挂机版帝释天配速需>142（可带稻荷穗箭两件套）：138速遇到极端推条可能放不出金莲，提至142+速即可彻底稳固。",
            },
            {
                "vi": "Bù lại tầng tăng tốc khi bị Phong Kỳ Lân đẩy lùi (Bản Đua Top 734M): Nếu Kuzunoha bị giảm tốc làm tuột bùa Hợp Thủ ở nửa sau trận, chỉ cần cho Fujiwara hoặc Kannazuki bấm lại 1 lần Hợp Thủ là giữ nguyên trần sát thương.",
                "en": "Refreshing speed stacks in the 734M Climb run: If Wind Kirin's slow/pushback causes Kuzunoha's Co-Guard speed buff to expire late-fight, simply tap Co-Guard once on Fujiwara or Kannazuki to restore full tempo.",
                "zh": "冲榜版防掉速细节：若后半程因风麒麟推条减速导致葛叶跑掉加速，让藤原或神无月补放一次合守即可恢复满速循环。",
            },
        ],
        "modes": [
            {
                "mode_key": "wind_full_auto",
                "badge": {
                    "vi": "Treo Tự Động 100% • 15/12/2026",
                    "en": "100% Full Auto • Dec 15, 2026",
                    "zh": "全自动挂机 · 2026-12-15最新",
                },
                "title": {
                    "vi": "Phương Án 1: Treo Tự Động 100% Sakuya 245–248 Tốc × Kuzunoha (554M–580M+)",
                    "en": "Option 1: 100% Full-Auto 245–248 SPD Sakuya × Kuzunoha (554M–580M+)",
                    "zh": "方案一：风麒麟全自动挂机 245+速火灵咲耶 × 隐土葛叶（双破一狂5.8亿）",
                },
                "subtitle": {
                    "vi": "Đẩy Sakuya Hỏa Linh lên 245–248 tốc mở Cầm Nguyệt ngay ở giây 73, treo Auto hoàn toàn bất chấp Phong Kỳ Lân đẩy thanh tốc",
                    "en": "Pushes Azure Basan Sakuya to 245–248 SPD to unlock Moon Zither at 73s, cruising hands-free through Wind Kirin's turn pushback",
                    "zh": "245-248速火灵咲耶领跑抗推条，73秒即可自动开出琴月加成，点战斗开始全程零操作轰出5.54亿～5.8亿",
                },
                "stages": [
                    {
                        "stage_key": "wind_auto_580m",
                        "floor_badge": {
                            "vi": "Treo Máy 1 Chạm (73 Giây Mở Cầm Nguyệt)",
                            "en": "1-Click Full Auto (73s Moon Zither)",
                            "zh": "抗推条全自动挂机版",
                        },
                        "time_badge": {
                            "vi": "554M–580M+ • Tự Động 100%",
                            "en": "554M–580M+ • 100% Auto",
                            "zh": "5.54亿～5.8亿 · 零操作",
                        },
                        "mechanic_note": {
                            "vi": "Mã đội hình đã khóa sẵn toàn bộ kỹ năng: Sakuya 245–248 tốc đi đầu, Kannazuki Chiêu Tài 200–202 tốc, Taishakuten Di Niệm Hỏa 142–144 tốc giúp Fujiwara bung Cầm Nguyệt ngay giây 73!",
                            "en": "Lineup code locks all skills automatically: 245–248 SPD Sakuya leads, 200–202 SPD Fortune Cat Kannazuki supplies orbs, and 142–144 SPD Taishakuten ensures Moon Zither lands at 73s!",
                            "zh": "配速专为风麒麟推条校准：248>火灵咲耶>245>钓瓶火卑>240>202>招财神无月>200>144>遗念火帝>142，73秒准时开出琴月！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Tự Động 100% • 554M–580M+",
                                "en": "100% Full Auto • 554M–580M+",
                                "zh": "全自动挂机 · 5.54亿～5.8亿",
                            },
                            "title": {
                                "vi": "Sakuya (245–248) + Himiko (>240) + Kannazuki (200–202) + Taishakuten (142–144) + Shokurei + Kuzunoha",
                                "en": "Sakuya (245–248) + Himiko (>240) + Kannazuki (200–202) + Taishakuten (142–144) + Shokurei + Kuzunoha",
                                "zh": "咲耶 (245-248) + 卑弥呼 (>240) + 神无月 (200-202) + 帝释天 (142-144) + 食灵 + 葛叶",
                            },
                            "lineup_code": "|TA|68c587bf5d2d16a4a75841c3ed024516",
                            "bvid": "BV1nUUNzRE2d",
                            "video_url": "https://www.bilibili.com/video/BV1nUUNzRE2d",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1nUUNzRE2d",
                            "video_streams": streams_for("BV1nUUNzRE2d"),
                            "author": "惰落珈百璃",
                            "author_i18n": {
                                "vi": "Đọa Lạc Già Bách Ly • 15/12/2026",
                                "en": "Duoluo Jiabaili • 2026-12-15",
                                "zh": "惰落珈百璃 · 2026-12-15",
                            },
                            "speed_axis": {
                                "vi": "248 > Sakuya (>245) > Himiko (>240) > 202 > Kannazuki (>200) > 144 > Taishakuten (>142) > Fujiwara (142) > 128 > Kuzunoha & Shokurei",
                                "en": "248 > Sakuya (>245) > Himiko (>240) > 202 > Kannazuki (>200) > 144 > Taishakuten (>142) > Fujiwara (142) > 128 > Kuzunoha & Shokurei",
                                "zh": "248 > 火灵咲耶 > 245 > 钓瓶火卑 > 240 > 202 > 招财神无月 > 200 > 144 > 遗念火帝 > 142 > 128 > 隐土葛叶、涂佛食灵",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["lunar_lepus_unison"],
                            "members": [
                                U(
                                    1,
                                    "咲耶",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵四件套"},
                                    {"vi": "Tốc / Thủ-Máu / Máu (245–248 Tốc)", "en": "SPD / DEF-HP / HP (245–248 SPD)", "zh": "速 / 防生 / 生（245–248速）"},
                                    {"vi": "Tự động mở Chiêu 3", "en": "Auto Skill 3", "zh": "全程妖术开3"},
                                    {
                                        "vi": "Tốc 245–248 chạy đầu chống đẩy thanh hành động (chưa có Sakuya có thể thay bằng Sasori Tốc/Công/Máu kỹ năng 5-1-5)",
                                        "en": "245–248 SPD lead counters Wind Kirin pushback (if lacking Sakuya, substitute 5-1-5 skill SPD/ATK/HP Sasori)",
                                        "zh": "卡245–248一速抵御风麒麟推条；无咲耶可换为速攻生蝎女（满3不满2技能）",
                                    },
                                ),
                                U(
                                    2,
                                    "卑弥呼",
                                    ["dangler"],
                                    [],
                                    {"vi": "Điệu Bình Hỏa", "en": "Tsurubebi", "zh": "钓瓶火四件套"},
                                    {"vi": "Tốc / Kháng / Thủ (240–245 Tốc)", "en": "SPD / RES / DEF (240–245 SPD)", "zh": "速 / 抗 / 防（240–245速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc 240–245 ngay sau Sakuya, cung cấp hồi phục Điệu Bình Hỏa và kéo lượt ổn định",
                                        "en": "240–245 SPD right behind Sakuya for steady Tsurubebi sustain and turn pulls",
                                        "zh": "速度240–245紧跟咲耶，兼顾效果抵抗与续航拉条",
                                    },
                                ),
                                U(
                                    3,
                                    "神无月",
                                    ["fortune_cat"],
                                    [],
                                    {"vi": "Chiêu Tài Miêu", "en": "Fortune Cat", "zh": "招财猫四件套"},
                                    {"vi": "Tốc / Thủ / Thủ-Máu (200–202 Tốc)", "en": "SPD / DEF / DEF-HP (200–202 SPD)", "zh": "速 / 防 / 防生（200–202速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Chuẩn tốc 200–202 (ví dụ 110+90) mang Chiêu Tài Miêu bù Quỷ Hỏa cho Sakuya dùng Chiêu 3 liên tục",
                                        "en": "Tuned 200–202 SPD on Fortune Cat to sustain orb economy while Sakuya spams Skill 3",
                                        "zh": "卡200–202速带招财猫补充鬼火，支撑高速咲耶连开3技能",
                                    },
                                ),
                                U(
                                    4,
                                    "帝释天",
                                    ["wispzoa"],
                                    ["prosperity_arrow"],
                                    {"vi": "Di Niệm Hỏa + Đạo Hà Tuệ Tiễn", "en": "Wispzoa + Prosperity Arrow", "zh": "遗念火 + 稻荷穗箭"},
                                    {"vi": "Công / Công / Công (142–144 Tốc)", "en": "ATK / ATK / ATK (142–144 SPD)", "zh": "攻 / 攻 / 攻（142–144速）"},
                                    {"vi": "Tự động gắn Kim Liên", "en": "Auto Golden Lotus", "zh": "自动挂金莲"},
                                    {
                                        "vi": "Bắt buộc tốc 142–144 (138 tốc dễ hụt Kim Liên khi bị đẩy lùi), có điều kiện ghép thêm bộ 2 Đạo Hà Tuệ Tiễn",
                                        "en": "Must sit at 142–144 SPD (138 SPD risks missing Lotus under extreme pushback); add Prosperity Arrow 2pc if available",
                                        "zh": "速度务必卡142–144（138速极端推条下会放不出金莲），有条件带稻荷穗箭两件套",
                                    },
                                ),
                                U(
                                    5,
                                    "食灵",
                                    ["nuribotoke"],
                                    [],
                                    {"vi": "Đồ Phật", "en": "Nuribotoke", "zh": "涂佛四件套"},
                                    {"vi": "Công / Kháng / Công (<128 Tốc)", "en": "ATK / RES / ATK (<128 SPD)", "zh": "攻 / 抗 / 攻（<128速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc <128 (~119), Kháng Hiệu Ứng cao để nuôi Bữa Tiệc và duy trì +15% sát thương Đồ Phật",
                                        "en": "SPD <128 (~119) with Effect RES to record Feast damage and maintain +15% Nuribotoke bonus",
                                        "zh": "速度<128，堆效果抵抗稳定提供涂佛增伤与飨食记录",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm + Thổ Tri Thù", "en": "Possessor + Tsuchigumo", "zh": "隐念 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM (85% CM)", "en": "ATK / ATK / CRIT DMG (85% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击）"},
                                    {"vi": "Tự động Soán Vị & Ăn +50% Công", "en": "Auto Usurp & +50% ATK Bonus", "zh": "自动幻化白嫖50%火克风加攻"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: Tốc <128, 85% Chí Mạng; đòn AoE tự động diệt Tiểu Hỏa Kỳ Lân lấy luôn +50% Công đẩy sát thương lên 580M+!",
                                        "en": "Slot #6 Guild Co-op Borrow: <128 SPD, 85% CRIT; Auto AoE kills the Fire Mini-Kirin automatically for +50% ATK and 580M+ total DMG!",
                                        "zh": "第6号寮友协战位：<128速、85%暴击，自动开大即可击杀右二火小麒麟吃满50%攻击加成冲上5.8亿！",
                                    },
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Mượn thức thần thứ 6 ở mục «Hiệp Chiến» giao diện Phong Kỳ Lân, tháo nội tại Điều Luật Nhuận Tâm của Fujiwara và lắp Khế Linh Lunar Lepus 3 Tề Minh.",
                                    "Nhập mã đội hình |TA|68c587bf5d2d16a4a75841c3ed024516 để tự động thiết lập khóa kỹ năng, bấm Bắt Đầu treo máy 100%.",
                                    "Giây 73 Fujiwara mở Cầm Nguyệt; sang đợt Tiểu Kỳ Lân nguyên tố, Kuzunoha tự động hạ Tiểu Hỏa Kỳ Lân ăn +50% Công cán mốc 554M–580M+!",
                                ],
                                "en": [
                                    "Borrow your 6th unit via Co-op Assist on the Wind Kirin screen, unequip Fujiwara's Harmonious Tuning passive, and equip a 3-Unison Lunar Lepus Bondling.",
                                    "Import lineup code |TA|68c587bf5d2d16a4a75841c3ed024516 and press Start for 100% hands-free Full Auto.",
                                    "Fujiwara unlocks Moon Zither at ~73s, and Kuzunoha's Auto AoE naturally claims the Fire Mini-Kirin's +50% ATK buff for 554M–580M+!",
                                ],
                                "zh": [
                                    "在风麒麟界面点击「协战」借齐第6人，藤原道长卸掉被动“调律润心”并携带三齐鸣月魔兔契灵。",
                                    "导入阵容码 |TA|68c587bf5d2d16a4a75841c3ed024516，开战后全程全自动挂机零操作。",
                                    "73秒开出琴月加成，属性小麒麟阶段自动吃到右二火小麒麟50%克制加攻，轻松打出5.54亿～5.8亿！",
                                ],
                            },
                        },
                    },
                ],
            },
            {
                "mode_key": "wind_climb_730m",
                "badge": {
                    "vi": "Kỷ Lục 734M+ • 21/12/2026",
                    "en": "734M+ Record • Dec 21, 2026",
                    "zh": "7.34亿冲榜 · 2026-12-21最新",
                },
                "title": {
                    "vi": "Phương Án 2: Đua Top 3 Tăng Tốc Kuzunoha × Set Lẻ Sakuya 201–202.8 Tốc (734M–900M)",
                    "en": "Option 2: 3-Speed Co-Guard Kuzunoha × 201–202.8 SPD Sakuya Climb (734M–900M)",
                    "zh": "方案二：风麒麟3加速葛叶冲榜流程 × 201速散件咲耶（双狂一破7.34亿、上限9亿）",
                },
                "subtitle": {
                    "vi": "Giáo án kỷ lục 734.85M mới nhất ngày 21/12/2026: ghép Địa Chấn Niệm chống sốc cho Himiko & Kannazuki, dồn 3 tầng Hợp Thủ cho Kuzunoha 312% STCM",
                    "en": "Dec 21, 2026 734.85M record guide: Namazu 2pc on Himiko & Kannazuki for tankiness, feeding 3x Co-Guard speed buffs into a 312% CRIT DMG Kuzunoha",
                    "zh": "2026年12月21日实测7.348亿登顶打法：卑神双带地震鲶稳血线，葛叶叠满3层合守加速吃火小麒麟加成直冲7.3亿～9亿！",
                },
                "stages": [
                    {
                        "stage_key": "wind_climb_734m",
                        "floor_badge": {
                            "vi": "Kỷ Lục 734.85M (Song Cuồng Nhất Phá)",
                            "en": "734.85M Record (2x Kyokotsu + Shadow)",
                            "zh": "7.34亿登顶版（3加速葛叶）",
                        },
                        "time_badge": {
                            "vi": "734M–900M • Đỉnh Cao Đua Top",
                            "en": "734M–900M • Rank #1 Ceiling",
                            "zh": "7.34亿～9亿 · 冲榜天花板",
                        },
                        "mechanic_note": {
                            "vi": "Sakuya dùng set lẻ tốc 201–202.8 (đua top không thiếu lửa); đầu trận khóa Chiêu 2 cho Himiko, Kuzunoha, Taishakuten, Sakuya và Hợp Thủ cho Shokurei nên hoàn toàn 0 sát thương trước đợt Tiểu Kỳ Lân đầu tiên!",
                            "en": "Sakuya runs a broken 201–202.8 SPD set; locking Skill 2 on Himiko/Kuzunoha/Taishakuten/Sakuya and Co-Guard on Shokurei deals 0 boss damage prior to Wave-1 Mini-Kirins for effortless resets!",
                            "zh": "冲榜不缺火故咲耶直接带201–202.8速散件；前期全程0伤害，第一波小麒麟没刷出狂破可直接点退出重开！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Đua Top Kỷ Lục • 734M–900M",
                                "en": "Record Climb • 734M–900M",
                                "zh": "冲榜纪录 · 7.34亿～9亿",
                            },
                            "title": {
                                "vi": "Himiko (238–240) + Kannazuki (238–240) + Sakuya (201–202.8) + Taishakuten (144–146) + Shokurei + Kuzunoha",
                                "en": "Himiko (238–240) + Kannazuki (238–240) + Sakuya (201–202.8) + Taishakuten (144–146) + Shokurei + Kuzunoha",
                                "zh": "卑弥呼 (238-240) + 神无月 (238-240) + 散件咲耶 (201-202.8) + 火灵帝 (144-146) + 木魅食灵 + 隐土葛叶",
                            },
                            "lineup_code": "|TA|dc9d199dfe78d153ddd79a932161c28c",
                            "bvid": "BV1XhSPz3ErL",
                            "video_url": "https://www.bilibili.com/video/BV1XhSPz3ErL",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1XhSPz3ErL",
                            "video_streams": streams_for("BV1XhSPz3ErL"),
                            "author": "惰落珈百璃",
                            "author_i18n": {
                                "vi": "Đọa Lạc Già Bách Ly • 21/12/2026",
                                "en": "Duoluo Jiabaili • 2026-12-21",
                                "zh": "惰落珈百璃 · 2026-12-21",
                            },
                            "speed_axis": {
                                "vi": "240 > Himiko > Kannazuki > 238 > 202.8 > Sakuya > 201 > 146 > Taishakuten > 144 > Fujiwara (142) > Kuzunoha & Shokurei",
                                "en": "240 > Himiko > Kannazuki > 238 > 202.8 > Sakuya > 201 > 146 > Taishakuten > 144 > Fujiwara (142) > Kuzunoha & Shokurei",
                                "zh": "240 > 遗念火地震鲶卑 > 招财地震鲶神无月 > 238 > 202.8 > 散件咲耶 > 201 > 146 > 火灵帝 > 144 > 隐土葛叶、木魅穗箭食灵",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["lunar_lepus_unison"],
                            "members": [
                                U(
                                    1,
                                    "卑弥呼",
                                    ["wispzoa"],
                                    ["namazu"],
                                    {"vi": "Di Niệm Hỏa + Địa Chấn Niệm", "en": "Wispzoa + Namazu", "zh": "遗念火 + 地震鲶"},
                                    {"vi": "Tốc / Kháng / Thủ-Máu (238–240 Tốc)", "en": "SPD / RES / DEF-HP (238–240 SPD)", "zh": "速 / 抗 / 防生（238–240速）"},
                                    {"vi": "Khóa Chiêu 2 (Cuối trận Đánh Thường)", "en": "Lock Skill 2 (End Basic ATK)", "zh": "全程锁2（最后几秒可普攻）"},
                                    {
                                        "vi": "Tốc 238–240 nhanh nhất đội, trước lượt Himiko tắt Dấu Xanh để Himiko tự động kéo Kuzunoha",
                                        "en": "238–240 SPD fastest unit; clear Green Mark before Himiko's early turns so she auto-pulls Kuzunoha",
                                        "zh": "238–240一速，前期卑行动前取消绿标让卑自动拉葛叶",
                                    },
                                ),
                                U(
                                    2,
                                    "神无月",
                                    ["fortune_cat"],
                                    ["namazu"],
                                    {"vi": "Chiêu Tài Miêu + Địa Chấn Niệm", "en": "Fortune Cat + Namazu", "zh": "招财猫 + 地震鲶"},
                                    {"vi": "Tốc / Kháng / Máu (238–240 Tốc)", "en": "SPD / RES / HP (238–240 SPD)", "zh": "速 / 抗 / 生（238–240速）"},
                                    {"vi": "Yêu Thuật (1 lần Hợp Thủ sau Cầm Nguyệt)", "en": "Skill (1x Co-Guard post-Zither)", "zh": "妖术（琴月后放1次合守）"},
                                    {
                                        "vi": "Đi ngay sau Himiko (>238 tốc); sau khi Fujiwara mở Cầm Nguyệt thì bấm 1 lần Hợp Thủ phụ Kuzunoha đủ 3 tầng tăng tốc",
                                        "en": "Right behind Himiko (>238 SPD); cast Co-Guard once after Moon Zither so Kuzunoha reaches 3 speed stacks",
                                        "zh": "紧跟卑弥呼（>238速），藤原放琴月后锁一次合守帮葛叶叠满3层加速",
                                    },
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ Chuẩn Tốc (201–202.8)", "en": "Broken Speed Set (201–202.8)", "zh": "散件配速（201–202.8速）"},
                                    {"vi": "Tốc / Kháng / Công", "en": "SPD / RES / ATK", "zh": "速 / 抗 / 攻"},
                                    {"vi": "Lượt 1 Chiêu 2 kéo Fujiwara -> Chiêu 3", "en": "Turn 1 S2 Fujiwara -> Skill 3", "zh": "首轮锁2拉藤原 → 次轮切妖术开3"},
                                    {
                                        "vi": "Tốc 201–202.8: lượt 1 khóa Chiêu 2 kéo Fujiwara (nếu bị đẩy xuống sau Himiko/Kuzunoha thì mở Chiêu 3 trước rồi lượt 2 mới kéo Fujiwara)",
                                        "en": "201–202.8 SPD: Turn 1 Skill 2 pulls Fujiwara (if pushed behind Himiko/Kuzunoha, cast Skill 3 first then pull Fujiwara on Turn 2)",
                                        "zh": "201–202.8速：首轮锁2拉藤原叠音律，次轮切妖术开3（若被推到卑/葛后则对调顺序）",
                                    },
                                ),
                                U(
                                    4,
                                    "帝释天",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵四件套"},
                                    {"vi": "Công / Công / Công (144–146 Tốc)", "en": "ATK / ATK / ATK (144–146 SPD)", "zh": "攻 / 攻 / 攻（144–146速）"},
                                    {"vi": "Khóa Chiêu 2 Kim Liên", "en": "Lock Skill 2 Lotus", "zh": "锁2技能挂金莲"},
                                    {
                                        "vi": "Tốc 144–146 mang Hỏa Linh, khóa Chiêu 2 giữ 0 sát thương trước đợt tách Tiểu Kỳ Lân đầu tiên",
                                        "en": "144–146 SPD on Azure Basan; locks Skill 2 to keep 0 boss damage prior to the first Mini-Kirin split",
                                        "zh": "144–146速带火灵，锁2技能挂金莲保证第一波小麒麟前全程0伤害",
                                    },
                                ),
                                U(
                                    5,
                                    "食灵",
                                    ["tree_nymph"],
                                    ["prosperity_arrow"],
                                    {"vi": "Mộc Mị + Đạo Hà Tuệ Tiễn", "en": "Tree Nymph + Prosperity Arrow", "zh": "木魅 + 稻荷穗箭"},
                                    {"vi": "Công / Kháng / Công", "en": "ATK / RES / ATK", "zh": "攻 / 抗 / 攻"},
                                    {"vi": "Khóa Chiêu 4 Hợp Thủ", "en": "Lock Skill 4 Co-Guard", "zh": "锁4技能合守"},
                                    {
                                        "vi": "Mộc Mị rút lửa Phong Kỳ Lân + Đạo Hà Tuệ Tiễn đẩy thanh hành động, khóa Hợp Thủ phụ tầng tăng tốc",
                                        "en": "Tree Nymph drains Wind Kirin's orbs while Prosperity Arrow advances turns; locks Co-Guard for speed stacks",
                                        "zh": "木魅扣火减少风麒麟大招推条，配合稻荷穗箭与合守稳定循环",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm + Thổ Tri Thù", "en": "Possessor + Tsuchigumo", "zh": "隐念 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM (85% CM)", "en": "ATK / ATK / CRIT DMG (85% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击）"},
                                    {"vi": "Kéo Fujiwara -> Soán Vị -> Yêu Thuật", "en": "Pull Fujiwara -> Usurp -> Skill", "zh": "拉藤原 → 3层幻化 → 琴月后全自动"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: 85% Chí Mạng (~312% STCM), đủ 3 tầng tăng tốc + +50% Công Tiểu Hỏa Kỳ Lân nổ tới 734.85M–900M!",
                                        "en": "Slot #6 Guild Co-op Borrow: 85% CRIT (~312% CRIT DMG), hits 734.85M–900M with 3 speed stacks + +50% Fire Mini-Kirin ATK!",
                                        "zh": "第6号寮友协战位：85%暴击高爆伤面板，叠满3加速吃火小麒麟50%加攻轰出7.34亿！",
                                    },
                                    is_green_mark=True,
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Đầu trận khóa Chiêu 2 cho Himiko, Kuzunoha, Taishakuten, Sakuya; Shokurei khóa Hợp Thủ. Trước lượt Himiko tắt Dấu Xanh để kéo Kuzunoha, tới lượt Kuzunoha đặt Dấu Xanh kéo Fujiwara.",
                                    "Đủ 3 tầng Cửu Vĩ Chi Lực thì bật Yêu Thuật cho Kuzunoha Soán Vị, vừa biến hình xong khóa ngay Chiêu 2 kéo Fujiwara (nếu Tiểu Kỳ Lân đầu không ra Cuồng Cốt/Phá Thế thì bấm thoát đánh lại ngay vì đang 0 sát thương).",
                                    "Tiểu Kỳ Lân ra sân: Kuzunoha mở đại chiêu dọn Tiểu Kỳ Lân -> khóa lại Chiêu 2 kéo Fujiwara mở Cầm Nguyệt -> Kannazuki & Fujiwara bấm 1 lần Hợp Thủ cho Kuzunoha đủ 3 tầng tăng tốc rồi Fujiwara khóa Chiêu 2, Kuzunoha bật Yêu Thuật.",
                                    "Nếu giữa trận Phong Kỳ Lân đẩy tụt mất bùa tăng tốc của Kuzunoha thì cho Fujiwara/Kannazuki bấm bù 1 lần Hợp Thủ; vài giây cuối chuyển Kannazuki & Fujiwara sang Đánh Thường ép nốt nhịp nổ Thổ Tri Thù!",
                                ],
                                "en": [
                                    "Start with Himiko, Kuzunoha, Taishakuten, and Sakuya on Skill 2, and Shokurei on Co-Guard. Clear Green Mark before Himiko acts, then Green-Mark Fujiwara when Kuzunoha pulls.",
                                    "At 3 Nine-Tails stacks, switch Kuzunoha to Skill to Usurp, then immediately re-lock Skill 2 to pull Fujiwara (0 boss damage dealt so far — exit and retry instantly if Wave-1 Mini-Kirins miss Kyokotsu/Shadow).",
                                    "Clear Mini-Kirins with Kuzunoha's ultimate -> pull Fujiwara to cast Moon Zither -> tap Co-Guard once on Kannazuki & Fujiwara for 3 speed stacks -> lock Fujiwara S2 and switch Kuzunoha to Skill.",
                                    "If Wind Kirin's pushback drops Kuzunoha's speed buff late-fight, re-cast Co-Guard once; in the final seconds switch Kannazuki & Fujiwara to Basic ATK to squeeze out one last Tsuchigumo pop!",
                                ],
                                "zh": [
                                    "开局卑、葛、帝、咲耶锁2，食灵锁合守；卑行动前取消绿标自动拉葛叶，葛叶绿标拉藤原。",
                                    "葛叶满3层九尾之力切妖术幻化，幻化后立刻锁2拉藤原（此时仍为0伤害，首波小麒麟无狂破可直接退出重打）。",
                                    "葛叶开大清小麒麟后继续锁2拉出藤原琴月；随后神无月与藤原各放一次合守叠满3加速，藤原锁2、葛叶切妖术输出。",
                                    "后半程若因风麒麟推条掉加速可补放一次合守；最后几秒神无月与藤原切普攻抢最后一轮土蜘蛛结算！",
                                ],
                            },
                        },
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # 3. WEDNESDAY — WATER KIRIN (Thủy Kỳ Lân)
    # =========================================================================
    {
        "key": "water",
        "order": 3,
        "kind": "elemental",
        "day_index": 2,
        "boss_cn": "葛叶",
        "boss_heroid": HERO_BY_CN["葛叶"]["heroid"],
        "boss_avatar": "/assets/kirin/kirin_water4.png",
        "est_time": {
            "vi": "Thứ 4 Máy Chủ (Sáng T5 VN)",
            "en": "Wednesday 19:00–21:00 EST",
            "zh": "周三 19:00–21:00 美东",
        },
        "short_name": {
            "vi": "Thứ 4: Thủy Kỳ Lân",
            "en": "Wed: Water Kirin",
            "zh": "周三：水麒麟",
        },
        "title": {
            "vi": "Thủy Kỳ Lân (Thứ 4 Máy Chủ / Sáng Thứ 5 VN) — Giáo Án 23/12/2026: Auto 400M+ & Đua Top 450M+ (5+1 Hiệp Chiến)",
            "en": "Water Kirin (Wednesday EST) — Dec 23, 2026 Meta: 400M+ Full Auto & 450M+ Climb (5+1 Co-op)",
            "zh": "水麒麟（周三狩猎战）— 2026年12月23日最新全自动4亿+ & 3加速冲榜4.5亿攻略",
        },
        "desc": {
            "vi": "Thủy Kỳ Lân phản kích liên tục mỗi khi phe ta dùng Quỷ Hỏa: bản Treo Tự Động ngày 23/12/2026 đạt 400.31M (trần 500M+) nhờ Himiko THUẦN Điệu Bình Hỏa không ghép Lung Xa, đi kèm quy trình Đua Top 450M+ chuyển Dấu Xanh chuyên trị Thủy Lân.",
            "en": "Water Kirin counterattacks orb usage heavily: the Dec 23, 2026 Full-Auto preset breaks 400.31M (500M+ ceiling) using pure Tsurubebi Himiko (no Oboroguruma), paired with the 450M+ Water-specific Green-Mark Climb rotation.",
            "zh": "针对水麒麟耗火高频反击机制定制的12月23日最新攻略：纯钓瓶火卑弥呼全自动挂机单狂破即破4亿（上限5亿+），并附水麒麟专属绿标切换4.5亿冲榜流程。",
        },
        "gimmick_tag": {
            "vi": "Cấm Ghép Lung Xa Cho Himiko • Auto 400M+",
            "en": "No Oboroguruma on Himiko • 400M+ Auto",
            "zh": "卑禁带胧车 · 全自动破4亿+",
        },
        "search_aliases": "water kirin thuy ky lan thu 4 wednesday kuzunoha sakuya himiko kannazuki shokurei taishakuten fujiwara",
        "rules": [
            {
                "vi": "Quy tắc sống còn ở Thủy Kỳ Lân — Himiko CẤM mang bộ 2 Lung Xa: Thủy Kỳ Lân phản kích dồn dập nên nếu Himiko gắn Lung Xa sẽ bị kéo vượt lượt làm Kuzunoha Soán Vị trước khi Taishakuten kịp cắm Kim Liên! Bắt buộc dùng thuần Điệu Bình Hỏa (Thủ >750).",
                "en": "Vital Water Kirin rule — NEVER put Oboroguruma 2pc on Himiko: Water Kirin's frequent counterattacks trigger Oboroguruma pulls, forcing Kuzunoha to Usurp BEFORE Taishakuten can plant Golden Lotus! Strictly use pure Tsurubebi (DEF >750).",
                "zh": "水麒麟核心铁律——卑弥呼务必纯钓瓶火禁带胧车：带胧车受水麒麟反击加速会导致帝释天还没放出金莲葛叶就提前幻化，大幅亏损伤害！",
            },
            {
                "vi": "Vai trò của Du Xích Tử + Đạo Hà Tuệ Tiễn trên Taishakuten: Du Xích Tử tăng Phòng Thủ giúp Taishakuten đứng vững trước bão phản kích của Thủy Kỳ Lân, còn Đạo Hà Tuệ Tiễn kéo 10% thanh hành động giúp Fujiwara mở Cầm Nguyệt ở giây 102.",
                "en": "Why Abura-akago + Prosperity Arrow on Taishakuten: Abura-akago's DEF boost keeps Taishakuten alive through Water Kirin counters, while Prosperity Arrow advances Fujiwara by 10% so Moon Zither opens around 102s.",
                "zh": "帝释天油赤子+稻荷穗箭作用：油赤子加防提高水麒麟反击下的生存能力，稻荷穗箭拉条10%帮助藤原在102秒左右顺利开出琴月。",
            },
            {
                "vi": "Khác biệt Dấu Xanh khi Đua Top Thủy Kỳ Lân (450M+): Khác với Hỏa/Phong Kỳ Lân đặt Dấu Xanh Kuzunoha ngay đầu trận, ở Thủy Kỳ Lân phải đặt Dấu Xanh vào Himiko trước, đợi Kannazuki vừa tung chiêu xong mới chuyển nhanh sang Kuzunoha!",
                "en": "Water Kirin Climb Green-Mark nuance (450M+): Unlike Fire/Wind where you Green-Mark Kuzunoha on entry, on Water Kirin start with Green Mark on Himiko and switch it quickly to Kuzunoha right after Kannazuki casts!",
                "zh": "水麒麟冲榜绿标细节：与风火开局绿标葛叶不同，水麒麟进场需先绿标卑弥呼，待神无月放完技能瞬间迅速改绿标葛叶！",
            },
        ],
        "modes": [
            {
                "mode_key": "water_full_auto",
                "badge": {
                    "vi": "Treo Tự Động 100% • 23/12/2026",
                    "en": "100% Full Auto • Dec 23, 2026",
                    "zh": "全自动挂机 · 2026-12-23最新",
                },
                "title": {
                    "vi": "Phương Án 1: Treo Tự Động 100% Kuzunoha × Thuần Điệu Bình Hỏa Himiko (400.31M–500M+)",
                    "en": "Option 1: 100% Full-Auto Kuzunoha × Pure Tsurubebi Himiko (400.31M–500M+)",
                    "zh": "方案一：水麒麟全自动挂机 纯钓瓶火卑 × 隐土葛叶（单狂破4.0亿、上限5亿+）",
                },
                "subtitle": {
                    "vi": "Bản thực chiến mới nhất 23/12/2026 cán mốc 400.31M Top 1 Hội hoàn toàn tự động không cần chạm tay",
                    "en": "Latest Dec 23, 2026 live showcase hitting 400.31M Guild Rank #1 completely hands-free",
                    "zh": "2026年12月23日最新实战4.003亿寮内第一名实录，点战斗开始全程挂机零操作",
                },
                "stages": [
                    {
                        "stage_key": "water_auto_400m",
                        "floor_badge": {
                            "vi": "Treo Máy 1 Chạm (400.31M Thực Chiến)",
                            "en": "1-Click Full Auto (400.31M Verified)",
                            "zh": "单狂破4.0亿全自动版",
                        },
                        "time_badge": {
                            "vi": "400M–500M+ • Tự Động 100%",
                            "en": "400M–500M+ • 100% Auto",
                            "zh": "4亿～5亿+ · 零操作",
                        },
                        "mechanic_note": {
                            "vi": "Dùng chung mã đội hình với Hỏa Kỳ Lân; chỉ cần kiểm tra Himiko tuyệt đối không ghép Lung Xa để Taishakuten luôn gắn kịp Kim Liên trước khi Kuzunoha Soán Vị!",
                            "en": "Shares the exact lineup code with Fire Kirin; simply verify Himiko has zero Oboroguruma pieces so Taishakuten always plants Golden Lotus before Kuzunoha Usurps!",
                            "zh": "与火麒麟共用同一套阵容码，只需确认卑弥呼为纯钓瓶火无胧车，确保金莲稳挂后再进入幻化！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Tự Động 100% • 400M–500M+",
                                "en": "100% Full Auto • 400M–500M+",
                                "zh": "全自动挂机 · 4亿～5亿+",
                            },
                            "title": {
                                "vi": "Kannazuki (Cộng Tiềm) + Himiko (Thuần Điệu Bình Hỏa) + Sakuya (120) + Shokurei + Taishakuten + Kuzunoha",
                                "en": "Kannazuki (Merrow) + Himiko (Pure Tsurubebi) + Sakuya (120) + Shokurei + Taishakuten + Kuzunoha",
                                "zh": "共潜神无月 + 纯钓瓶火卑弥呼 + 120速火灵咲耶 + 涂佛食灵 + 油赤子穗箭帝 + 隐土葛叶",
                            },
                            "lineup_code": "|TA|e4b3234d8367ceb2edf57e5b1d96d440",
                            "bvid": "BV1NnUSzXEr4",
                            "video_url": "https://www.bilibili.com/video/BV1NnUSzXEr4",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1NnUSzXEr4",
                            "video_streams": streams_for("BV1NnUSzXEr4"),
                            "author": "惰落珈百璃",
                            "author_i18n": {
                                "vi": "Đọa Lạc Già Bách Ly • 23/12/2026",
                                "en": "Duoluo Jiabaili • 2026-12-23",
                                "zh": "惰落珈百璃 · 2026-12-23",
                            },
                            "speed_axis": {
                                "vi": "Kannazuki (>241) > Himiko (>240) > Fujiwara (142) > Sakuya (120 cố định) > Shokurei (>=119) > Taishakuten (>=111) > Kuzunoha (Tốc tùy ý)",
                                "en": "Kannazuki (>241) > Himiko (>240) > Fujiwara (142) > Sakuya (fixed 120) > Shokurei (>=119) > Taishakuten (>=111) > Kuzunoha (Any SPD)",
                                "zh": "共潜神无月 (>241) > 纯钓瓶火卑 (>240) > 藤原 (142) > 120速火灵咲耶 > 涂佛食灵 (≥119) > 油赤子穗箭帝 (≥111) > 葛叶 (速度随意)",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["lunar_lepus_unison"],
                            "members": [
                                U(
                                    1,
                                    "神无月",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm (Không Địa Chấn Niệm)", "en": "Pure Merrow / Co-Potential", "zh": "纯共潜四件套"},
                                    {"vi": "Tốc / Kháng / Máu (>241 Tốc)", "en": "SPD / RES / HP (>241 SPD)", "zh": "速 / 抗 / 生（>241速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc >241 (~244 tốc, 120% Kháng), giải trừ hiệu ứng xấu từ phản kích của Thủy Kỳ Lân",
                                        "en": "SPD >241 (~244 SPD, 120% RES), dispels debuffs from Water Kirin's counterattacks",
                                        "zh": "速度>241（约120%抵抗），依靠共潜稳定驱散水麒麟反击附加的减益",
                                    },
                                ),
                                U(
                                    2,
                                    "卑弥呼",
                                    ["dangler"],
                                    [],
                                    {"vi": "Thuần Điệu Bình Hỏa (Cấm Lung Xa)", "en": "Pure Tsurubebi (No Oboroguruma!)", "zh": "纯钓瓶火（严禁带胧车）"},
                                    {"vi": "Tốc / Kháng / Thủ (>750 Thủ)", "en": "SPD / RES / DEF (>750 DEF)", "zh": "速 / 抗 / 防（防御>750）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc >240 (~242 tốc, Thủ >750, Kháng ~133%): tuyệt đối không mang Lung Xa để không cướp lượt Kim Liên của Taishakuten!",
                                        "en": "SPD >240 (~242 SPD, DEF >750, ~133% RES): strictly no Oboroguruma so Kuzunoha never transforms before Golden Lotus!",
                                        "zh": "速度>240、防御>750、高抵抗：严禁带胧车，否则打水麒麟会放不出金莲就提前幻化！",
                                    },
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh (Tốc Gốc 120)", "en": "Azure Basan (Base 120 SPD)", "zh": "火灵（固定120原速）"},
                                    {"vi": "Công / Kháng / Máu (0 Tốc)", "en": "ATK / RES / HP (0 Bonus SPD)", "zh": "攻 / 抗 / 生（固定120速）"},
                                    {"vi": "Tự động mở Chiêu 3", "en": "Auto Skill 3", "zh": "全程妖术减防"},
                                    {
                                        "vi": "Giữ nguyên tốc cơ bản 120 mang Hỏa Linh; chưa có Sakuya có thể thay bằng Sasori (Tốc/Công/Máu, kỹ năng 5-1-5)",
                                        "en": "Exact 120 base SPD on Azure Basan; substitute 5-1-5 skill SPD/ATK/HP Sasori if you don't own Sakuya yet",
                                        "zh": "固定120原速带火灵；无咲耶可换为速攻生蝎女（满3不满2技能）",
                                    },
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["nuribotoke"],
                                    [],
                                    {"vi": "Đồ Phật", "en": "Nuribotoke", "zh": "涂佛四件套"},
                                    {"vi": "Công / Kháng / Công (~163% Kháng)", "en": "ATK / RES / ATK (~163% RES)", "zh": "攻 / 抗 / 攻（高抵抗）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc ~119, Kháng cao (~163%) chống câm lặng/khóa ngự khi Thủy Kỳ Lân phản đòn",
                                        "en": "SPD ~119 with ~163% Effect RES to shrug off Water Kirin's counter debuffs",
                                        "zh": "119速高抵抗（约163%），顶住水麒麟反击稳定触发涂佛与飨食",
                                    },
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["abura_akago"],
                                    ["prosperity_arrow"],
                                    {"vi": "Du Xích Tử + Đạo Hà Tuệ Tiễn", "en": "Abura-akago + Prosperity Arrow", "zh": "油赤子 + 稻荷穗箭"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Tự động gắn Kim Liên", "en": "Auto Golden Lotus", "zh": "自动挂金莲"},
                                    {
                                        "vi": "Tốc ~116: Du Xích Tử cộng Thủ trụ vững trước phản kích, Đạo Hà Tuệ Tiễn kéo 10% thanh tốc cho Fujiwara (dùng set lẻ thuần Công cũng được)",
                                        "en": "SPD ~116: Abura-akago adds DEF survivability while Prosperity Arrow pulls Fujiwara by 10% (pure broken triple-ATK also works)",
                                        "zh": "油赤子加防抗反击、稻荷穗箭拉条10%藤原（无穗箭用纯油赤子或散件攻攻攻亦可）",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm + Thổ Tri Thù", "en": "Possessor + Tsuchigumo", "zh": "隐念 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM (85% CM)", "en": "ATK / ATK / CRIT DMG (85% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击）"},
                                    {"vi": "Tự động Soán Vị & Nổ Độc", "en": "Auto Usurp & Detonate", "zh": "自动幻化群轰"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: 85% Chí Mạng, ăn 1 đợt Cuồng Cốt + Phá Thế và 1 đợt Võng Thiết cán mốc 400.31M–500M+!",
                                        "en": "Slot #6 Guild Co-op Borrow: 85% CRIT, easily crosses 400.31M–500M+ on Full Auto!",
                                        "zh": "第6号寮友协战位：85%暴击面板，单狂破+网切即可挂机突破4.0亿！",
                                    },
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Mượn thức thần thứ 6 ở mục «Hiệp Chiến» giao diện Thủy Kỳ Lân; kiểm tra kỹ Himiko là thuần Điệu Bình Hỏa không có bộ 2 Lung Xa.",
                                    "Tháo nội tại Điều Luật Nhuận Tâm của Fujiwara, lắp Khế Linh Lunar Lepus 3 Tề Minh và nhập mã |TA|e4b3234d8367ceb2edf57e5b1d96d440.",
                                    "Vào trận bật Tự Động 100%: do Thủy Kỳ Lân phản kích tốn thời gian nên khoảng giây 102 Fujiwara sẽ mở Cầm Nguyệt, sau đó sát thương tăng tốc thẳng lên 400M+!",
                                ],
                                "en": [
                                    "Borrow your 6th unit via Co-op Assist on the Water Kirin screen and double-check that Himiko wears ZERO Oboroguruma pieces.",
                                    "Unequip Fujiwara's Harmonious Tuning passive, equip a 3-Unison Lunar Lepus Bondling, and import |TA|e4b3234d8367ceb2edf57e5b1d96d440.",
                                    "Press Start for 100% Full Auto: Water Kirin's counter animations delay Moon Zither to ~102s, after which damage surges past 400M+!",
                                ],
                                "zh": [
                                    "在水麒麟界面点击「协战」借齐第6人，检查卑弥呼务必为纯钓瓶火无胧车两件套。",
                                    "藤原道长卸载“调律润心”并携带三齐鸣月魔兔契灵，导入阵容码 |TA|e4b3234d8367ceb2edf57e5b1d96d440。",
                                    "开战全程挂机：因水麒麟反击耗时约102秒开出琴月加成，随后火力全开轻松突破4.0亿！",
                                ],
                            },
                        },
                    },
                ],
            },
            {
                "mode_key": "water_climb_450m",
                "badge": {
                    "vi": "Đua Top 450M+ • 25/11/2026",
                    "en": "450M+ Climb • Nov 25, 2026",
                    "zh": "4.5亿冲榜 · 2026-11-25实录",
                },
                "title": {
                    "vi": "Phương Án 2: Đua Top Thủy Kỳ Lân 450M+ — Kỹ Thuật Đổi Dấu Xanh Himiko -> Kuzunoha -> Fujiwara",
                    "en": "Option 2: 450M+ Water Kirin Climb — Himiko -> Kuzunoha -> Fujiwara Green-Mark Tech",
                    "zh": "方案二：水麒麟4.5亿冲榜实录 — 专属绿标切换3加速流程（破势+狂破4.5亿）",
                },
                "subtitle": {
                    "vi": "Video thực chiến gốc đạt 450M+ trên Thủy Kỳ Lân: khắc chế đòn khóa/phản kích đầu trận bằng nhịp đặt Dấu Xanh vào Himiko trước khi chuyển sang Kuzunoha",
                    "en": "Direct 450M+ Water Kirin showcase: counters early Water Kirin disruption by starting Green Mark on Himiko before snapping to Kuzunoha & Fujiwara",
                    "zh": "本视频即为水麒麟4.5亿原版实战：通过水麒麟专属绿标卑弥呼起手轴完美规避反击乱序，稳定打满4.5亿+",
                },
                "stages": [
                    {
                        "stage_key": "water_climb_kinyoki",
                        "floor_badge": {
                            "vi": "Thực Chiến Thủy Lân 450M+ (3 Tăng Tốc)",
                            "en": "450M+ Water Climb (3-Speed Tech)",
                            "zh": "水麒麟4.5亿冲榜原片流程",
                        },
                        "time_badge": {
                            "vi": "450M–600M+ • Đua Top Hội",
                            "en": "450M–600M+ • Guild Rank #1",
                            "zh": "4.5亿～6亿+ · 顺位登顶",
                        },
                        "mechanic_note": {
                            "vi": "Điểm mấu chốt riêng của Thủy Kỳ Lân: vào trận đặt Dấu Xanh Himiko; ngay khi Kannazuki vừa buff xong phải chuyển nhanh Dấu Xanh sang Kuzunoha để Himiko kéo Kuzunoha, rồi lập tức chuyển sang Fujiwara!",
                            "en": "Water-specific key: Green-Mark Himiko on entry; the instant Kannazuki finishes casting, snap Green Mark to Kuzunoha for Himiko's pull, then immediately move Green Mark onto Fujiwara!",
                            "zh": "水麒麟专属细节：进场先绿标卑弥呼；神无月放完技能瞬间迅速改绿标葛叶让卑拉葛，随后立刻改绿标道长！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Đua Top Thủy Lân • 450M+",
                                "en": "Water Rank #1 • 450M+",
                                "zh": "水麒麟冲榜 · 4.5亿+",
                            },
                            "title": {
                                "vi": "Kannazuki + Himiko (>232.73) + Sakuya (>144) + Kuzunoha (85% CM) + Taishakuten + Shokurei (Mộc Mị)",
                                "en": "Kannazuki + Himiko (>232.73) + Sakuya (>144) + Kuzunoha (85% CRIT) + Taishakuten + Shokurei (Tree Nymph)",
                                "zh": "共潜神无月 + 钓瓶火卑 (>232.73) + 火灵咲耶 (>144) + 85暴隐土葛叶 + 散件帝 + 木魅食灵",
                            },
                            "lineup_code": "",
                            "bvid": "BV1bnyBzEEwb",
                            "video_url": "https://www.bilibili.com/video/BV1bnyBzEEwb",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1bnyBzEEwb",
                            "video_streams": streams_for("BV1bnyBzEEwb"),
                            "author": "Kinyoki",
                            "author_i18n": {
                                "vi": "Kinyoki • 25/11/2026",
                                "en": "Kinyoki • 2026-11-25",
                                "zh": "Kinyoki · 2026-11-25",
                            },
                            "speed_axis": {
                                "vi": "Kannazuki > Himiko (>232.73) > Sakuya (>144) > Fujiwara (142) > Kuzunoha (117–126) + Taishakuten & Shokurei (Tốc tùy ý)",
                                "en": "Kannazuki > Himiko (>232.73) > Sakuya (>144) > Fujiwara (142) > Kuzunoha (117–126) + Taishakuten & Shokurei (Any SPD)",
                                "zh": "神无月 > 卑弥呼 (>232.73) > 咲耶 (>144) > 藤原道长 (142) > 葛叶 (117–126) + 帝释天、食灵（速度随意）",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["lunar_lepus_unison"],
                            "members": [
                                U(
                                    1,
                                    "神无月",
                                    ["merrow"],
                                    [],
                                    {"vi": "Cộng Tiềm", "en": "Merrow / Co-Potential", "zh": "共潜四件套"},
                                    {"vi": "Tốc / Kháng / Máu", "en": "SPD / RES / HP", "zh": "速 / 抗 / 生"},
                                    {"vi": "Khóa Yêu Thuật", "en": "Lock Skill", "zh": "全程锁妖术"},
                                    {
                                        "vi": "Tốc nhanh nhất đội (> Himiko), Kháng cao giải hiệu ứng xấu Thủy Kỳ Lân",
                                        "en": "Fastest unit (> Himiko), high Effect RES to cleanse Water Kirin debuffs",
                                        "zh": "全队一速（快于卑弥呼），高抵抗共潜驱散水麒麟减益",
                                    },
                                ),
                                U(
                                    2,
                                    "卑弥呼",
                                    ["dangler"],
                                    [],
                                    {"vi": "Thuần Điệu Bình Hỏa", "en": "Pure Tsurubebi", "zh": "纯钓瓶火"},
                                    {"vi": "Tốc / Kháng / Thủ (>232.73 Tốc)", "en": "SPD / RES / DEF (>232.73 SPD)", "zh": "速 / 抗 / 防（>232.73速）"},
                                    {"vi": "Khóa Chiêu 2 (Dấu Xanh đầu trận)", "en": "Lock Skill 2 (Initial Green Mark)", "zh": "全程锁2（水麒麟开局先绿标卑）"},
                                    {
                                        "vi": "Tốc >232.73, vào trận Thủy Kỳ Lân đặt Dấu Xanh vào Himiko trước để nhận buff lượt 1 của Kannazuki",
                                        "en": "SPD >232.73; on Water Kirin place initial Green Mark on Himiko so Kannazuki buffs her first",
                                        "zh": "速度>232.73，打水麒麟进场先绿标卑弥呼吃神无月首轮技能",
                                    },
                                    is_green_mark=True,
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["azure"],
                                    [],
                                    {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵四件套"},
                                    {"vi": "Công / Kháng / Công (>144 Tốc)", "en": "ATK / RES / ATK (>144 SPD)", "zh": "攻 / 抗 / 攻（>144速）"},
                                    {"vi": "Lượt 1 Chiêu 3 -> Khóa Chiêu 2", "en": "Turn 1 S3 -> Lock S2", "zh": "首轮放3后改锁2技能"},
                                    {
                                        "vi": "Tốc >144, Kháng cao: mở Chiêu 3 trừ giáp lượt đầu rồi khóa Chiêu 2 kéo Fujiwara",
                                        "en": "SPD >144, high RES: casts Skill 3 DEF shred on Turn 1 then locks Skill 2 to pull Fujiwara",
                                        "zh": "速度>144堆抵抗：首轮开3减防，随后锁2拉道长加快叠律音",
                                    },
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["tree_nymph"],
                                    [],
                                    {"vi": "Mộc Mị", "en": "Tree Nymph", "zh": "木魅四件套"},
                                    {"vi": "Công / Kháng / Công", "en": "ATK / RES / ATK", "zh": "攻 / 抗 / 攻"},
                                    {"vi": "Vào trận khóa Chiêu 4 Hợp Thủ", "en": "Lock Skill 4 Co-Guard", "zh": "进场锁4技能合守"},
                                    {
                                        "vi": "Khóa Hợp Thủ ngay khi vào trận để cấp tầng tăng tốc và dùng Mộc Mị rút lửa Boss",
                                        "en": "Switch to Skill 4 Co-Guard on entry to supply speed stacks while Tree Nymph drains Boss orbs",
                                        "zh": "进场锁4技能合守提供加速并靠木魅扣火",
                                    },
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["BROKEN"],
                                    [],
                                    {"vi": "Ngự Lẻ Tối Đa Công", "en": "Broken Max-ATK Set", "zh": "散件攻攻攻"},
                                    {"vi": "Công / Công / Công", "en": "ATK / ATK / ATK", "zh": "攻 / 攻 / 攻"},
                                    {"vi": "Khóa Chiêu 2 Kim Liên", "en": "Lock Skill 2 Lotus", "zh": "锁2技能挂金莲"},
                                    {
                                        "vi": "Khóa Chiêu 2 gắn Kim Liên không tốn đòn đánh gây sát thương sớm",
                                        "en": "Locks Skill 2 to plant Golden Lotus cleanly with zero premature damage",
                                        "zh": "锁妖术2精准挂金莲且前期不打出伤害",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["tsuchigumo"],
                                    {"vi": "Ẩn Niệm + Thổ Tri Thù", "en": "Possessor + Tsuchigumo", "zh": "隐念 + 土蜘蛛"},
                                    {"vi": "Công / Công / STCM (85% CM)", "en": "ATK / ATK / CRIT DMG (85% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击）"},
                                    {"vi": "Kéo Fujiwara -> Soán Vị -> Yêu Thuật", "en": "Pull Fujiwara -> Usurp -> Skill", "zh": "拉道长 → 归源幻化 → 9律音后妖术"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: 85% Chí Mạng (tốc 117–126), thực chiến trong video nổ 450M+ trên Thủy Kỳ Lân!",
                                        "en": "Slot #6 Guild Co-op Borrow: 85% CRIT (117–126 SPD), hits 450M+ directly in this Water Kirin run!",
                                        "zh": "第6号寮友协战位：85%暴击（117–126速），视频实战水麒麟破+狂破轰出4.5亿！",
                                    },
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Vào trận Thủy Kỳ Lân: chuyển Shokurei khóa Hợp Thủ và đặt Dấu Xanh vào Himiko. Ngay khi Kannazuki vừa tung chiêu, chuyển nhanh Dấu Xanh sang Kuzunoha để Himiko kéo Kuzunoha, rồi lập tức chuyển Dấu Xanh sang Fujiwara!",
                                    "Sau nhịp Sakuya mở Chiêu 3 rồi khóa Chiêu 2 và Kuzunoha kéo Fujiwara lần 2: đổi lại Dấu Xanh sang Himiko; đợi Kannazuki tung chiêu lần 2 thì lại chuyển nhanh sang Kuzunoha -> Fujiwara rồi mở Yêu Thuật cho Kuzunoha.",
                                    "Kuzunoha Soán Vị xong lập tức khóa Chiêu 2 kéo Fujiwara 1 lần, tắt Dấu Xanh để Kuzunoha quét Tiểu Kỳ Lân, rồi lại khóa Chiêu 2 kéo Fujiwara lên đủ 9 Luật Âm.",
                                    "Fujiwara đủ 9 Luật Âm mở Cầm Nguyệt -> bấm Hợp Thủ 2 lần rồi khóa Chiêu 2; Kuzunoha bật Yêu Thuật treo máy thẳng tới mốc 450M+ (phút 02:30 có thể đánh thường hạ Tiểu Thủy Kỳ Lân lấy +50% Công)!",
                                ],
                                "en": [
                                    "Water Kirin entry: lock Shokurei on Co-Guard and Green-Mark Himiko. Right as Kannazuki casts, snap Green Mark to Kuzunoha so Himiko pulls her, then immediately move Green Mark onto Fujiwara!",
                                    "After Sakuya casts S3 (then locks S2) and Kuzunoha pulls Fujiwara a 2nd time, move Green Mark back to Himiko; after Kannazuki's 2nd cast, snap Green Mark to Kuzunoha -> Fujiwara and switch Kuzunoha to Skill.",
                                    "Once Kuzunoha Usurps, tap Skill 2 once on Fujiwara, clear Green Mark to wipe Mini-Kirins, then pull Fujiwara up to 9 Melody stacks.",
                                    "After Fujiwara casts Moon Zither, cast Co-Guard twice then lock Fujiwara Skill 2 and leave Kuzunoha on Auto to 450M+!",
                                ],
                                "zh": [
                                    "水麒麟进场：食灵锁合守、先绿标卑弥呼；神无月放技能后迅速改绿标葛叶让卑2拉葛，随后立刻改绿标道长！",
                                    "咲耶放3后锁2、葛叶第二次2拉道长后改回绿标卑弥呼；神无月再次放技能后迅速切绿标葛叶→道长，葛叶切妖术。",
                                    "葛叶归源后立马切2拉一次道长，取消绿标清掉小麒麟，再切2拉道长叠满9层律音。",
                                    "道长满9律音开琴月→合守两次后锁2技能，葛叶切妖术全程挂机轰出4.5亿+！",
                                ],
                            },
                        },
                    },
                ],
            },
        ],
    },
    # =========================================================================
    # 4. THURSDAY — LIGHTNING KIRIN (Lôi Kỳ Lân)
    # =========================================================================
    {
        "key": "lightning",
        "order": 4,
        "kind": "elemental",
        "day_index": 3,
        "boss_cn": "葛叶",
        "boss_heroid": HERO_BY_CN["葛叶"]["heroid"],
        "boss_avatar": "/assets/kirin/kirin_lightning4.png",
        "est_time": {
            "vi": "Thứ 5 Máy Chủ (Sáng T6 VN)",
            "en": "Thursday 19:00–21:00 EST",
            "zh": "周四 19:00–21:00 美东",
        },
        "short_name": {
            "vi": "Thứ 5: Lôi Kỳ Lân",
            "en": "Thu: Lightning Kirin",
            "zh": "周四：雷麒麟",
        },
        "title": {
            "vi": "Lôi Kỳ Lân (Thứ 5 Máy Chủ / Sáng Thứ 6 VN) — Giáo Án T11–T12/2026: Auto Không Nuốt ST 290M & Đua Top 322M+",
            "en": "Lightning Kirin (Thursday EST) — Nov–Dec 2026 Meta: Zero-Swallow 290M Auto & 322M+ Climb",
            "zh": "雷麒麟（周四狩猎战）— 2026年11–12月最新不吞伤害全自动2.9亿 & 冲榜3.22亿攻略",
        },
        "desc": {
            "vi": "Lôi Kỳ Lân gây choáng diện rộng, miễn nhiễm nổ độc Thổ Tri Thù và dễ nuốt lượt sát thương nếu sai tốc: bản Treo Tự Động ngày 17/12/2026 khắc phục triệt để lỗi nuốt sát thương đạt 290M–400M, đi kèm bản Đua Top & Lười Thao Tác 322M+ của Kinyoki!",
            "en": "Lightning Kirin stuns AoE, resists Tsuchigumo poison, and swallows damage ticks on desynced turns: the Dec 17, 2026 Full-Auto preset eliminates damage-swallowing for 290M–400M, paired with Kinyoki's 322M+ Climb & Lazy guide!",
            "zh": "针对雷麒麟群体眩晕、不吃土蜘蛛且极易吞伤害痛点：收录12月17日最新“零吞伤”全自动挂机2.9亿～4亿阵容，以及Kinyoki葛叶调整后3.22亿冲榜/懒人双流程！",
        },
        "gimmick_tag": {
            "vi": "Bạng Tinh + Thận Khí Lâu • Kuzunoha Hoang Khô Lâu",
            "en": "Sea Sprite + Shinkirou • Odokuro Kuzunoha",
            "zh": "蚌精蜃气楼防晕 · 隐荒葛叶零吞伤",
        },
        "search_aliases": "lightning thunder kirin loi ky lan thu 5 thursday kuzunoha sakuya himiko kannazuki shokurei taishakuten fujiwara",
        "rules": [
            {
                "vi": "Đổi bộ 2 của Kuzunoha sang Hoang Khô Lâu & Khế Linh sang Tomb Guard: Lôi Kỳ Lân không nổ độc Thổ Tri Thù hiệu quả, vì vậy Kuzunoha chuyển sang Ẩn Niệm/Cuồng Cốt + Hoang Khô Lâu và Fujiwara mang Khế Linh Tomb Guard (3 Tề Minh).",
                "en": "Swap Kuzunoha to Odokuro 2pc & Fujiwara to Tomb Guard: Because Lightning Kirin ignores spider poison burst, run Possessor/Kyokotsu + Odokuro on Kuzunoha and a 3-Unison Tomb Guard Bondling on Fujiwara.",
                "zh": "葛叶两件套换荒骷髅、契灵换镇墓兽：雷麒麟不适配土蜘蛛，主C改带隐念/狂骨+荒骷髅，藤原道长改带三齐鸣镇墓兽契灵。",
            },
            {
                "vi": "Chống choáng lượt đầu bằng Bạng Tinh + bộ 2 Thận Khí Lâu toàn đội: Lắp Bạng Tinh cho Shokurei (bản Auto) hoặc Kannazuki (bản Đua Top) kết hợp bộ 2 Thận Khí Lâu trên Himiko, Kannazuki, Sakuya, Taishakuten giúp miễn nhiễm hoàn toàn cú giật sét mở màn!",
                "en": "Block Turn-1 AoE Stun with Sea Sprite + Shinkirou 2pc: Equipping Sea Sprite on Shokurei (Auto) or Kannazuki (Climb) plus Shinkirou 2pc across supports prevents Lightning Kirin's opening stun from breaking your speed chain!",
                "zh": "全员蜃气楼+蚌精防开局群晕：辅助位统一配蜃气楼两件套并带一套蚌精护盾，彻底杜绝雷麒麟开局雷击控乱配速导致吞伤害！",
            },
            {
                "vi": "Mẹo ăn +50% Tấn Công ở mốc 02:30 (Thứ 5 Lôi Kỳ Lân): Khi 5 Tiểu Kỳ Lân nguyên tố xuất hiện lúc 02:30, Tiểu Phong Kỳ Lân (Phong khắc Lôi) luôn đứng ở vị trí NGOÀI CÙNG BÊN PHẢI — chuyển Kuzunoha sang Đánh Thường hạ đúng con bên phải ngoài cùng sẽ nhận ngay +50% Công!",
                "en": "2:30 +50% ATK trick on Lightning Kirin: When the elemental Mini-Kirins spawn at 2:30, the Wind Mini-Kirin (Wind counters Lightning) always stands on the FAR RIGHT — have Kuzunoha Basic ATK the rightmost Mini-Kirin for a permanent +50% ATK boost!",
                "zh": "周四2分30秒50%加攻小科技：属性小麒麟出现时，克制雷系的风属性小麒麟固定站在最右边，切葛叶普攻点杀最右侧风小麒麟即可获得50%攻击加成！",
            },
        ],
        "modes": [
            {
                "mode_key": "lightning_full_auto",
                "badge": {
                    "vi": "Treo Tự Động 100% • 17/12/2026",
                    "en": "100% Full Auto • Dec 17, 2026",
                    "zh": "零吞伤全自动 · 2026-12-17最新",
                },
                "title": {
                    "vi": "Phương Án 1: Treo Tự Động 100% Không Nuốt Sát Thương — Kuzunoha × Sakuya Thận Khí Lâu (290M–400M)",
                    "en": "Option 1: Zero-Swallow 100% Full-Auto Kuzunoha × Shinkirou Sakuya (290M–400M)",
                    "zh": "方案一：雷麒麟不吞伤害全自动挂机 隐荒葛叶 × 蜃气楼咲耶（挂机2.9亿、上限4亿）",
                },
                "subtitle": {
                    "vi": "Chuẩn tốc 209–210 cho Himiko & Kannazuki kèm lá chắn Bạng Tinh + Thận Khí Lâu giúp treo Auto 100% không bị mất nhịp nổ Bữa Tiệc",
                    "en": "209–210 SPD Himiko & Kannazuki with Sea Sprite + Shinkirou shields ensure 100% Full Auto with zero swallowed Feast detonations",
                    "zh": "209–210速卑神双蜃气楼搭配蚌精食灵，点战斗开始全程挂机不吞飨食伤害，稳打2.9亿～4亿",
                },
                "stages": [
                    {
                        "stage_key": "lightning_auto_290m",
                        "floor_badge": {
                            "vi": "Treo Máy 1 Chạm (Không Nuốt ST)",
                            "en": "1-Click Full Auto (Zero Swallow)",
                            "zh": "不吞伤害全自动版",
                        },
                        "time_badge": {
                            "vi": "290M–400M • Tự Động 100%",
                            "en": "290M–400M • 100% Auto",
                            "zh": "2.9亿～4亿 · 零操作",
                        },
                        "mechanic_note": {
                            "vi": "Chưa có Sakuya có thể thay bằng Sasori (Tốc/Công/Máu + Thận Khí Lâu, tốc >210, kỹ năng 5-1-5); chưa có Đạo Hà Tuệ Tiễn trên Shokurei thì dùng thuần Bạng Tinh.",
                            "en": "If lacking Sakuya, substitute >210 SPD Shinkirou Sasori (5-1-5 skills); if lacking Prosperity Arrow on Shokurei, pure Sea Sprite works cleanly.",
                            "zh": "没有咲耶可换为210+速蜃气楼速攻生蝎女（满3不满2）；没有稻荷穗箭直接用纯蚌精食灵即可。",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Tự Động 100% • 290M–400M",
                                "en": "100% Full Auto • 290M–400M",
                                "zh": "全自动挂机 · 2.9亿～4亿",
                            },
                            "title": {
                                "vi": "Himiko (209–210) + Kannazuki (209–210) + Sakuya + Shokurei (Bạng Tinh) + Taishakuten + Kuzunoha (Ẩn Hoang)",
                                "en": "Himiko (209–210) + Kannazuki (209–210) + Sakuya + Shokurei (Sea Sprite) + Taishakuten + Kuzunoha (Odokuro)",
                                "zh": "散蜃卑 (209-210) + 钓蜃神无月 (209-210) + 油蜃咲耶 + 蚌精穗箭食灵 + 火蜃帝 + 隐荒葛叶",
                            },
                            "lineup_code": "|TA|03837b6a75d5b28eb3a0a6fb0f57f0c4",
                            "bvid": "BV1sAmdzvEq1",
                            "video_url": "https://www.bilibili.com/video/BV1sAmdzvEq1",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1sAmdzvEq1",
                            "video_streams": streams_for("BV1sAmdzvEq1"),
                            "author": "惰落珈百璃",
                            "author_i18n": {
                                "vi": "Đọa Lạc Già Bách Ly • 17/12/2026",
                                "en": "Duoluo Jiabaili • 2026-12-17",
                                "zh": "惰落珈百璃 · 2026-12-17",
                            },
                            "speed_axis": {
                                "vi": "210 > Himiko > Kannazuki > 209 > Fujiwara (142) > 128 > Sakuya, Shokurei, Taishakuten & Kuzunoha (<128)",
                                "en": "210 > Himiko > Kannazuki > 209 > Fujiwara (142) > 128 > Sakuya, Shokurei, Taishakuten & Kuzunoha (<128)",
                                "zh": "210 > 散蜃卑 > 钓蜃神无月 > 209 > 藤原 (142) > 128 > 油蜃咲耶、蚌精穗箭食灵、火蜃帝、隐荒葛叶 (<128)",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["tomb_guard_unison"],
                            "members": [
                                U(
                                    1,
                                    "卑弥呼",
                                    ["BROKEN"],
                                    ["shinkirou"],
                                    {"vi": "Ngự Lẻ + Thận Khí Lâu", "en": "Broken + Shinkirou", "zh": "散件 + 蜃气楼"},
                                    {"vi": "Tốc / Kháng / Thủ-Máu (209–210 Tốc)", "en": "SPD / RES / DEF-HP (209–210 SPD)", "zh": "速 / 抗 / 防生（209–210速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Chuẩn tốc 209–210 đi ngay trước Kannazuki, mang bộ 2 Thận Khí Lâu miễn choáng tuyệt đối",
                                        "en": "Tuned 209–210 SPD ahead of Kannazuki with Shinkirou 2pc for guaranteed stun immunity",
                                        "zh": "卡209–210一速带蜃气楼两件套，彻底免疫雷麒麟首轮眩晕",
                                    },
                                ),
                                U(
                                    2,
                                    "神无月",
                                    ["dangler"],
                                    ["shinkirou"],
                                    {"vi": "Điệu Bình Hỏa + Thận Khí Lâu", "en": "Tsurubebi + Shinkirou", "zh": "钓瓶火 + 蜃气楼"},
                                    {"vi": "Tốc / Thủ / Máu (209–210 Tốc)", "en": "SPD / DEF / HP (209–210 SPD)", "zh": "速 / 防 / 生（209–210速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Tốc 209–210 ngay sau Himiko, kết hợp Điệu Bình Hỏa hồi máu và Thận Khí Lâu chống khống chế",
                                        "en": "209–210 SPD right behind Himiko, pairing Tsurubebi sustain with Shinkirou CC shield",
                                        "zh": "209–210速紧跟卑弥呼，钓瓶火回血续航并配蜃气楼免控",
                                    },
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["abura_akago"],
                                    ["shinkirou"],
                                    {"vi": "Du Xích Tử + Thận Khí Lâu", "en": "Abura-akago + Shinkirou", "zh": "油赤子 + 蜃气楼"},
                                    {"vi": "Công / Kháng / Máu (<128 Tốc)", "en": "ATK / RES / HP (<128 SPD)", "zh": "攻 / 抗 / 生（<128速）"},
                                    {"vi": "Tự động mở Chiêu 3", "en": "Auto Skill 3", "zh": "全程妖术减防"},
                                    {
                                        "vi": "Tốc <128 mang Du Xích Tử + Thận Khí Lâu (chưa có Sakuya thay bằng Sasori tốc >210 Thận Khí Lâu kỹ năng 5-1-5)",
                                        "en": "SPD <128 on Abura-akago + Shinkirou (if lacking Sakuya, substitute >210 SPD Shinkirou 5-1-5 Sasori)",
                                        "zh": "速度<128带油赤子+蜃气楼；无咲耶可换210+速蜃气楼蝎女（满3不满2）",
                                    },
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["sea_sprite"],
                                    ["prosperity_arrow"],
                                    {"vi": "Bạng Tinh + Đạo Hà Tuệ Tiễn", "en": "Sea Sprite + Prosperity Arrow", "zh": "蚌精 + 稻荷穗箭"},
                                    {"vi": "Công / Công / Chí Mạng (<128 Tốc)", "en": "ATK / ATK / CRIT (<128 SPD)", "zh": "攻 / 攻 / 暴（<128速）"},
                                    {"vi": "Tự động theo mã đội hình", "en": "Preset Auto", "zh": "按阵容码预设自动"},
                                    {
                                        "vi": "Khiên Bạng Tinh 100% Chí Mạng chặn hiệu ứng choáng lượt đầu cho cả đội; thiếu Tuệ Tiễn dùng thuần Bạng Tinh",
                                        "en": "100% CRIT Sea Sprite shield blocks Turn-1 stun across the team; pure Sea Sprite works if lacking Prosperity Arrow",
                                        "zh": "满暴蚌精护盾保护全队首轮免晕，无稻荷穗箭可用纯蚌精",
                                    },
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["azure"],
                                    ["shinkirou"],
                                    {"vi": "Hỏa Linh + Thận Khí Lâu", "en": "Azure Basan + Shinkirou", "zh": "火灵 + 蜃气楼"},
                                    {"vi": "Công / Công / Công (<128 Tốc)", "en": "ATK / ATK / ATK (<128 SPD)", "zh": "攻 / 攻 / 攻（<128速）"},
                                    {"vi": "Tự động gắn Kim Liên", "en": "Auto Golden Lotus", "zh": "自动挂金莲"},
                                    {
                                        "vi": "Tốc <128 mang Hỏa Linh + Thận Khí Lâu đảm bảo không bao giờ bị choáng lỡ nhịp Kim Liên",
                                        "en": "SPD <128 with Azure Basan + Shinkirou so Golden Lotus is never delayed by stun",
                                        "zh": "速度<128带火灵+蜃气楼，确保稳定开出金莲绝不被晕",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["odokuro"],
                                    {"vi": "Ẩn Niệm + Hoang Khô Lâu", "en": "Possessor + Odokuro", "zh": "隐念 + 荒骷髅"},
                                    {"vi": "Công / Công / STCM (<128 Tốc)", "en": "ATK / ATK / CRIT DMG (<128 SPD)", "zh": "攻 / 攻 / 暴伤（<128速）"},
                                    {"vi": "Tự động Soán Vị & Oanh Tạc", "en": "Auto Usurp & Barrage", "zh": "自动幻化零吞伤输出"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: Tốc <128, 85%–100% Chí Mạng, dùng bộ 2 Hoang Khô Lâu nổ thẳng 290M–400M không nuốt sát thương!",
                                        "en": "Slot #6 Guild Co-op Borrow: <128 SPD, 85%–100% CRIT with Odokuro 2pc for 290M–400M zero-swallow Full Auto!",
                                        "zh": "第6号寮友协战位：不超星隐荒面板，全程不吞飨食伤害稳定挂机2.9亿～4亿！",
                                    },
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Mượn thức thần thứ 6 ở mục «Hiệp Chiến» giao diện Lôi Kỳ Lân (chú ý Kuzunoha mang bộ 2 Hoang Khô Lâu thay vì Thổ Tri Thù).",
                                    "Tháo nội tại Điều Luật Nhuận Tâm của Fujiwara, đổi Khế Linh sang Tomb Guard (3 Tề Minh + nhiều Xảo Vận).",
                                    "Nhập mã đội hình |TA|03837b6a75d5b28eb3a0a6fb0f57f0c4 rồi bấm Bắt Đầu treo Tự Động 100% không lo nuốt sát thương!",
                                ],
                                "en": [
                                    "Borrow your 6th unit via Co-op Assist on the Lightning Kirin lobby (ensure Kuzunoha wears Odokuro 2pc instead of Tsuchigumo).",
                                    "Unequip Fujiwara's Harmonious Tuning passive and switch to a 3-Unison Tomb Guard Bondling.",
                                    "Import lineup code |TA|03837b6a75d5b28eb3a0a6fb0f57f0c4 and press Start for 100% zero-swallow Full Auto!",
                                ],
                                "zh": [
                                    "在雷麒麟界面点击「协战」借齐第6人（注意雷麒麟葛叶需带荒骷髅两件套）。",
                                    "藤原道长卸载被动“调律润心”，切换为三齐鸣多巧韵镇墓兽契灵。",
                                    "导入阵容码 |TA|03837b6a75d5b28eb3a0a6fb0f57f0c4，开局直接全自动挂机即可稳定打出2.9亿+！",
                                ],
                            },
                        },
                    },
                ],
            },
            {
                "mode_key": "lightning_climb_322m",
                "badge": {
                    "vi": "Đua Top & Lười Thao Tác • 26/11/2026",
                    "en": "322M+ Climb & Lazy • Nov 26, 2026",
                    "zh": "3.22亿冲榜/懒人 · 2026-11-26",
                },
                "title": {
                    "vi": "Phương Án 2: Đua Top Lôi Kỳ Lân 322M+ & Mẹo Bắn Tiểu Phong Kỳ Lân Bên Phải Ăn +50% Công",
                    "en": "Option 2: 322M+ Lightning Kirin Climb & Rightmost Wind Mini-Kirin +50% ATK Tech",
                    "zh": "方案二：葛叶调整后雷麒麟3.22亿冲榜流程（附懒人版 + 2分30秒点杀最右风小麒麟+50%攻）",
                },
                "subtitle": {
                    "vi": "Chuẩn tốc Sakuya 135–142 đi dưới Fujiwara nhưng trên Kuzunoha, kết hợp mẹo phút 02:30 đánh thường Tiểu Phong Kỳ Lân ngoài cùng bên phải lấy +50% Tấn Công",
                    "en": "Tunes Sakuya to 135–142 SPD between Fujiwara and Kuzunoha, plus the 2:30 Basic-ATK snipe on the rightmost Wind Mini-Kirin for +50% ATK",
                    "zh": "精准卡135–142速咲耶衔接30%拉条新轴，配合2分30秒普攻点杀最右侧风麒麟小怪白嫖50%攻击力！",
                },
                "stages": [
                    {
                        "stage_key": "lightning_climb_kinyoki",
                        "floor_badge": {
                            "vi": "Đua Top 322M+ (Kèm Cách Đánh Gọn)",
                            "en": "322M+ Climb (Includes Lazy Route)",
                            "zh": "3.22亿冲榜版（含懒人简化轴）",
                        },
                        "time_badge": {
                            "vi": "322M–400M+ • +50% Công Phút 2:30",
                            "en": "322M–400M+ • 2:30 +50% ATK Snipe",
                            "zh": "3.22亿～4亿+ · 右侧风小怪+50%攻",
                        },
                        "mechanic_note": {
                            "vi": "Sau khi Kuzunoha dọn đợt Tiểu Kỳ Lân đầu tiên có thể treo Auto luôn (bản lười thao tác), đến mốc 02:30 chỉ cần chuyển Kuzunoha sang Đánh Thường hạ Tiểu Phong Kỳ Lân ngoài cùng bên phải rồi bật lại Yêu Thuật!",
                            "en": "Once Kuzunoha clears Wave-1 Mini-Kirins you can leave Auto on (lazy route), then at 2:30 briefly switch Kuzunoha to Basic ATK to snipe the rightmost Wind Mini-Kirin for +50% ATK!",
                            "zh": "第一波小麒麟清完后懒人即可直接挂机等琴月，2分30秒切葛叶普攻打掉最右边的风小麒麟吃50%攻击加成后锁回妖术即可！",
                        },
                        "team": {
                            "score_badge": {
                                "vi": "Đua Top Lôi Lân • 322M+",
                                "en": "Lightning Climb • 322M+",
                                "zh": "雷麒麟冲榜 · 3.22亿+",
                            },
                            "title": {
                                "vi": "Kannazuki (200–210) + Himiko (200–210) + Sakuya (135–142) + Kuzunoha (117–128) + Taishakuten + Shokurei",
                                "en": "Kannazuki (200–210) + Himiko (200–210) + Sakuya (135–142) + Kuzunoha (117–128) + Taishakuten + Shokurei",
                                "zh": "蚌蜃神无月 (200-210) + 钓蜃卑 (200-210) + 咲耶 (135-142) + 隐荒葛叶 (117-128) + 散蜃帝 + 涂佛穗箭食灵",
                            },
                            "lineup_code": "",
                            "bvid": "BV1Edy2z4ELc",
                            "video_url": "https://www.bilibili.com/video/BV1Edy2z4ELc",
                            "orig_bilibili_url": "https://www.bilibili.com/video/BV1Edy2z4ELc",
                            "video_streams": streams_for("BV1Edy2z4ELc"),
                            "author": "Kinyoki",
                            "author_i18n": {
                                "vi": "Kinyoki • 26/11/2026",
                                "en": "Kinyoki • 2026-11-26",
                                "zh": "Kinyoki · 2026-11-26",
                            },
                            "speed_axis": {
                                "vi": "210 > Kannazuki > Himiko > 200 > Fujiwara (142) >= Sakuya (135–142) > 128 > Kuzunoha (>117) + Taishakuten & Shokurei (<135)",
                                "en": "210 > Kannazuki > Himiko > 200 > Fujiwara (142) >= Sakuya (135–142) > 128 > Kuzunoha (>117) + Taishakuten & Shokurei (<135)",
                                "zh": "210 > 神无月 > 卑弥呼 > 200 > 藤原 (142) > 咲耶 (135–142) > 128 > 葛叶 (>117) + 帝释天、食灵 (<135)",
                            },
                            "champion_setup": CHAMPIONS["fujiwara_kirin"],
                            "bondling_setup": BONDLINGS["tomb_guard_unison"],
                            "members": [
                                U(
                                    1,
                                    "神无月",
                                    ["sea_sprite"],
                                    ["shinkirou"],
                                    {"vi": "Bạng Tinh + Thận Khí Lâu", "en": "Sea Sprite + Shinkirou", "zh": "蚌精 + 蜃气楼"},
                                    {"vi": "Tốc / Kháng / Máu (200–210 Tốc)", "en": "SPD / RES / HP (200–210 SPD)", "zh": "速 / 抗 / 生（200–210速）"},
                                    {"vi": "Khóa Yêu Thuật", "en": "Lock Skill", "zh": "全程锁妖术"},
                                    {
                                        "vi": "Tốc 200–210 nhanh nhất đội, mang Bạng Tinh + Thận Khí Lâu tạo khiên chống choáng mở màn",
                                        "en": "200–210 SPD lead with Sea Sprite + Shinkirou shield to block opening stuns",
                                        "zh": "200–210一速带蚌精+蜃气楼，提供开场护盾与免控",
                                    },
                                ),
                                U(
                                    2,
                                    "卑弥呼",
                                    ["dangler"],
                                    ["shinkirou"],
                                    {"vi": "Điệu Bình Hỏa + Thận Khí Lâu", "en": "Tsurubebi + Shinkirou", "zh": "钓瓶火 + 蜃气楼"},
                                    {"vi": "Tốc / Kháng / Thủ (200–210 Tốc)", "en": "SPD / RES / DEF (200–210 SPD)", "zh": "速 / 抗 / 防（200–210速）"},
                                    {"vi": "Yêu Thuật (Sau Soán Vị khóa Chiêu 2)", "en": "Skill (Lock S2 before Usurp)", "zh": "开局妖术（拉完第二轮切2）"},
                                    {
                                        "vi": "Tốc 200–210 ngay sau Kannazuki (Himiko kỹ năng x4x không có Tiên Cơ càng tiết kiệm 1 thao tác đầu trận)",
                                        "en": "200–210 SPD behind Kannazuki (x4x skill Himiko saves 1 early manual toggle and skips pre-cast delay)",
                                        "zh": "200–210速紧跟神无月（X4X无先机卑弥呼比满2技能更省操作与动画时间）",
                                    },
                                ),
                                U(
                                    3,
                                    "咲耶",
                                    ["BROKEN"],
                                    ["shinkirou"],
                                    {"vi": "Ngự Lẻ + Thận Khí Lâu", "en": "Broken + Shinkirou", "zh": "散件 + 蜃气楼"},
                                    {"vi": "Công / Kháng / Máu (135–142 Tốc)", "en": "ATK / RES / HP (135–142 SPD)", "zh": "攻 / 抗 / 生（135–142速）"},
                                    {"vi": "Khóa Yêu Thuật Chiêu 3", "en": "Lock Skill 3", "zh": "全程锁妖术"},
                                    {
                                        "vi": "Chuẩn tốc 135–142 (nhanh quá sẽ vượt Fujiwara, chậm quá bị Kuzunoha vượt lượt), mở Chiêu 3 trừ giáp tự động",
                                        "en": "Strictly 135–142 SPD (faster outspeeds Fujiwara; slower gets lapped by Kuzunoha), auto-casts Skill 3 DEF shred",
                                        "zh": "严格卡135–142速（做快超道长、做慢被葛叶超车），全程自动开3破防",
                                    },
                                ),
                                U(
                                    4,
                                    "食灵",
                                    ["nuribotoke"],
                                    ["prosperity_arrow"],
                                    {"vi": "Đồ Phật + Đạo Hà Tuệ Tiễn", "en": "Nuribotoke + Prosperity Arrow", "zh": "涂佛 + 稻荷穗箭"},
                                    {"vi": "Công / Kháng / Máu (<135 Tốc)", "en": "ATK / RES / HP (<135 SPD)", "zh": "攻 / 抗 / 生（<135速）"},
                                    {"vi": "Khóa Đánh Thường cả trận", "en": "Lock Basic ATK", "zh": "全程锁普攻"},
                                    {
                                        "vi": "Tốc <135, ưu tiên Kháng Hiệu Ứng cao + 1 viên Công, khóa Đánh Thường kích Đồ Phật suốt trận",
                                        "en": "SPD <135, high Effect RES with 1 ATK main stat; locks Basic ATK all fight to maintain Nuribotoke",
                                        "zh": "速度<135，高抵抗带一个攻击位，全程锁普攻覆盖涂佛与穗箭拉条",
                                    },
                                ),
                                U(
                                    5,
                                    "帝释天",
                                    ["BROKEN"],
                                    ["shinkirou"],
                                    {"vi": "Ngự Lẻ + Thận Khí Lâu", "en": "Broken + Shinkirou", "zh": "散件 + 蜃气楼"},
                                    {"vi": "Công / Công / Công (<135 Tốc)", "en": "ATK / ATK / ATK (<135 SPD)", "zh": "攻 / 攻 / 攻（<135速）"},
                                    {"vi": "Khóa Chiêu 2 Kim Liên", "en": "Lock Skill 2 Lotus", "zh": "锁2技能挂金莲"},
                                    {
                                        "vi": "Tốc <135 mang bộ 2 Thận Khí Lâu tối đa Tấn Công, khóa Chiêu 2 cắm Kim Liên ổn định",
                                        "en": "SPD <135 with Shinkirou 2pc max ATK; locks Skill 2 for reliable Golden Lotus",
                                        "zh": "速度<135散件蜃气楼极限攻击，锁妖术2稳定挂莲花",
                                    },
                                ),
                                U(
                                    6,
                                    "葛叶",
                                    ["possessor"],
                                    ["odokuro"],
                                    {"vi": "Ẩn Niệm / Phiến Diệp + Hoang Khô Lâu", "en": "Possessor / One-Leaf + Odokuro", "zh": "隐念 / 片叶 + 荒骷髅"},
                                    {"vi": "Công / Công / STCM (85% CM)", "en": "ATK / ATK / CRIT DMG (85% CRIT)", "zh": "攻 / 攻 / 暴伤（85%暴击）"},
                                    {"vi": "Kéo Fujiwara -> Yêu Thuật (2:30 Đánh Thường)", "en": "Pull Fujiwara -> Skill (2:30 Basic ATK)", "zh": "拉道长 → 妖术（2:30普攻点风小怪）"},
                                    {
                                        "vi": "Ô #6 Mượn Hiệp Chiến Hội: Tốc 117–128, 85% Chí Mạng (hoặc 100% CM Cuồng Cốt + Hoang Khô Lâu), mốc 02:30 đánh thường Tiểu Phong Kỳ Lân bên phải lấy +50% Công!",
                                        "en": "Slot #6 Guild Co-op Borrow: 117–128 SPD, 85% CRIT (or 100% CRIT Kyokotsu + Odokuro); Basic ATK the rightmost Wind Mini-Kirin at 2:30 for +50% ATK!",
                                        "zh": "第6号寮友协战位：117–128速、85%暴击隐荒，2分30秒切普攻击杀最右风小麒麟吃50%加攻冲3.22亿+！",
                                    },
                                    is_green_mark=True,
                                    is_coop_slot=True,
                                ),
                            ],
                            "battle_steps": {
                                "vi": [
                                    "Vào trận đặt Dấu Xanh Kuzunoha (nếu Lôi Kỳ Lân mở màn làm choáng trúng Taishakuten hoặc Fujiwara thì thoát vào lại ngay). Sau khi Himiko tự cấp kỹ năng cho Kuzunoha lượt 1, chuyển Dấu Xanh sang Fujiwara để Kuzunoha kéo Fujiwara.",
                                    "Ở vòng 2 sau khi Himiko mở Chiêu 3 kéo Kuzunoha và Kuzunoha kéo Fujiwara xong: chuyển Kuzunoha sang Yêu Thuật, Himiko khóa Chiêu 2. Ngay lúc Kuzunoha đang biến hình Quy Nguyên, bấm khóa nhanh Chiêu 2 để lượt mới kéo Fujiwara 1 lần rồi tắt Dấu Xanh và trả Kuzunoha về Yêu Thuật.",
                                    "Kuzunoha mở đại chiêu dọn đợt Tiểu Kỳ Lân đầu (người chơi thích nhàn có thể treo Auto luôn từ đây chờ Fujiwara mở Cầm Nguyệt -> bấm 1 lần Hợp Thủ -> khóa Fujiwara Chiêu 2).",
                                    "Từ mốc 02:30 khi Tiểu Kỳ Lân nguyên tố ra sân: chuyển Kuzunoha sang Đánh Thường chấm hạ Tiểu Phong Kỳ Lân đứng NGOÀI CÙNG BÊN PHẢI để nhận +50% Tấn Công, sau đó bật lại Yêu Thuật treo máy tới hết trận!",
                                ],
                                "en": [
                                    "Green-Mark Kuzunoha on entry (retry if Turn-1 stun hits Taishakuten or Fujiwara). After Himiko buffs Kuzunoha once, move Green Mark onto Fujiwara so Kuzunoha pulls Fujiwara.",
                                    "On Cycle 2 after Himiko's S3 pull and Kuzunoha's S2 pull on Fujiwara: switch Kuzunoha to Skill and Himiko to Skill 2. During Kuzunoha's transformation animation, tap Skill 2 to pull Fujiwara once, then clear Green Mark and set Kuzunoha back to Skill.",
                                    "Kuzunoha clears Wave-1 Mini-Kirins (lazy route can Auto right until Fujiwara casts Moon Zither -> tap Co-Guard once -> lock Fujiwara Skill 2).",
                                    "At 2:30 when elemental Mini-Kirins spawn: switch Kuzunoha to Basic ATK and snipe the FAR-RIGHT Wind Mini-Kirin for +50% ATK, then re-lock Skill to finish!",
                                ],
                                "zh": [
                                    "进场绿标葛叶（若首轮帝或道长被晕则退重开）；卑自动给葛叶后切绿标道长，让葛叶2拉道长。",
                                    "第二轮卑开3拉葛、葛2拉道长后：葛切妖术、卑切2；葛归源动画期间快速切2再拉一次道长，随后取消绿标切回妖术。",
                                    "葛叶开大清掉首波小麒麟（懒人可直接挂机等道长开琴月→锁一次合守→道长锁2）。",
                                    "2分30秒刷出属性小麒麟时：葛叶切普攻点杀最右边的风属性小麒麟获取50%攻击加成，随后锁回妖术挂机至结束！",
                                ],
                            },
                        },
                    },
                ],
            },
        ],
    },
]

# Strict Single-Language & Asset Integrity Validation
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


assert all(r["kind"] != "universal" and r["key"] != "universal" for r in REGIONS), "Universal region must be removed!"
assert [r["key"] for r in REGIONS] == ["fire", "wind", "water", "lightning"], "Must have strictly the 4 Elemental Kirins"

total_modes = 0
total_stages = 0
for reg in REGIONS:
    av_disk = os.path.join(PUBLIC_DIR, reg["boss_avatar"].lstrip("/").replace("/", os.sep))
    assert os.path.isfile(av_disk), f"Missing Kirin boss avatar: {av_disk}"
    for md in reg["modes"]:
        total_modes += 1
        for st in md["stages"]:
            total_stages += 1
            tm = st["team"]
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

            bd = tm.get("bondling_setup")
            if bd:
                bd_p = os.path.join(PUBLIC_DIR, bd["icon_url"].lstrip("/").replace("/", os.sep))
                assert os.path.isfile(bd_p), f"Missing bondling icon: {bd_p}"

PAYLOAD = {
    "version": "2026.12-global",
    "schedule": {
        "vi": "T3, T4, T5, T6: 07:00 – 09:00",
        "en": "Mon – Thu: 19:00 – 21:00 EST",
        "zh": "周一至周四：19:00 – 21:00 美东",
    },
    "regions": REGIONS,
}

assert_lang_purity(PAYLOAD)

json_out_path = os.path.join(PUBLIC_DIR, "data", "guild_kirin_i18n.json")
with open(json_out_path, "w", encoding="utf-8") as f:
    json.dump(PAYLOAD, f, ensure_ascii=False, indent=2)

js_out_path = os.path.join(PUBLIC_DIR, "guild_kirin_data.js")
with open(js_out_path, "w", encoding="utf-8") as f:
    f.write("/* Auto-generated Nov-Dec 2026 Guild Kirin Compendium — 4 Elemental Kirins (VI / EN / ZH) */\n")
    f.write("window.ONMYOJI_GUILD_KIRIN = ")
    json.dump(PAYLOAD, f, ensure_ascii=False, indent=2)
    f.write(";\n")

print(
    f"[OK] Built {len(REGIONS)} Elemental Guild Kirin guides (0 universal) | {total_modes} presets | {total_stages} stages -> {js_out_path}"
)
