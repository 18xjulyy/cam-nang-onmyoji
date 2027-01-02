# -*- coding: utf-8 -*-
"""
Injects untouched 1080p & 720p GitHub Release `video_streams`, trilingual `video_synopsis`,
and frame-accurate timestamped `video_subtitles` (100% original Shikigami & Onmyoji names,
0% song lyrics, 100% pure single-language VI / EN / ZH) into all 7 Nov–Dec 2026 Guild Kirin
videos (8 stages across Fire, Wind, Water, and Lightning Kirin) inside:
  - public/data/guild_kirin_i18n.json
  - public/guild_kirin_data.js
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "public", "data", "guild_kirin_i18n.json")
JS_PATH = os.path.join(ROOT, "public", "guild_kirin_data.js")
REL_BASE = "https://github.com/18xjulyy/cam-nang-onmyoji/releases/download/gp-videos-v1"

HANZI_RE = re.compile(r"[\u3400-\u9fff]")
VI_DIACRITIC_RE = re.compile(
    r"[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ"
    r"ÀÁẠẢÃÂẦẤẬẨẪĂẰẮẶẲẴÈÉẸẺẼÊỀẾỆỂỄÌÍỊỈĨÒÓỌỎÕÔỒỐỘỔỖƠỜỚỢỞỠÙÚỤỦŨƯỪỨỰỬỮỲÝỴỶỸĐ]"
)


def cue(start: int, tag_vi: str, tag_en: str, tag_zh: str, vi: str, en: str, zh: str) -> dict:
    return {
        "start": start,
        "tag": {"vi": tag_vi, "en": tag_en, "zh": tag_zh},
        "vi": vi,
        "en": en,
        "zh": zh,
    }


KIRIN_THEATERS = {
    # =========================================================================
    # 1. BV17pC9zuEj8 — FIRE KIRIN FULL AUTO 340M–500M+ (2026-12-14)
    # =========================================================================
    "BV17pC9zuEj8": {
        "synopsis": {
            "vi": "Thực chiến Hỏa Kỳ Lân ngày 14/12/2026 treo Tự Động 100% đạt 321.9M–340M+ chỉ với 1 lần Cuồng Cốt (trần sát thương 500M+): mượn ô #6 Hiệp Chiến Hội, nhập mã đội hình đã khóa sẵn kỹ năng và bấm Bắt Đầu. Dùng chung trực tiếp cho cả Hỏa & Thủy Kỳ Lân với Kannazuki (>240) > Himiko (>240, thuần Điệu Bình Hỏa Thủ >750) > Sakuya (120 tốc Hỏa Linh) > Shokurei (Đồ Phật) + Taishakuten (Du Xích Tử + Đạo Hà Tuệ Tiễn) + Kuzunoha (85% CM Ẩn Niệm + Thổ Tri Thù) + Fujiwara (Lunar Lepus 3 Tề Minh, tháo Điều Luật Nhuận Tâm)!",
            "en": "Dec 14, 2026 Fire Kirin 100% Full-Auto showcase hitting 321.9M–340M+ off a single Kyokotsu Mini-Kirin (500M+ ceiling): borrow Slot #6 via Guild Co-op, import the pre-locked lineup code, and press Start. Shared directly across Fire and Water Kirin with Kannazuki (>240) > Himiko (>240, pure Tsurubebi DEF >750) > 120-SPD Azure Basan Sakuya > Nuribotoke Shokurei + Abura-akago Prosperity Arrow Taishakuten + 85% CRIT Possessor Tsuchigumo Kuzunoha + Fujiwara (3-Unison Lunar Lepus, Harmonious Tuning unequipped)!",
            "zh": "2026年12月14日火麒麟全自动挂机单狂骨3.4亿（上限5亿+）实录：从协战借第6个式神，导入已预设技能的阵容码点开始即可全程挂机（水火通用）：共潜神无月(>240)>纯钓瓶火卑弥呼(>240，防>750)>120速火灵咲耶>涂佛食灵+油赤子穗箭帝+85暴隐土葛叶+3齐鸣月魔兔藤原（卸调律润心）！",
        },
        "subtitles": [
            cue(
                7,
                "Mượn Ô #6 Hiệp Chiến Hội",
                "Borrow 6th Co-op Slot",
                "协战借第6个式神",
                "Đội hình Tự Động 100% dùng chung Hỏa & Thủy Kỳ Lân: đừng quên vào mục «Hiệp Chiến» ở giao diện Kỳ Lân để mượn thức thần thứ 6 từ đồng đội trong Hội (thiếu ai mượn người đó, đủ hết thì mượn Kuzunoha chỉ số cao).",
                "Shared Fire & Water Kirin 100% Full-Auto lineup: always open 'Co-op Assist' on the Kirin screen to borrow a 6th Shikigami from a guildmate.",
                "水火麒麟通用全自动挂机阵容：记得在麒麟界面点击「协战」借第6个式神，缺谁借谁、全齐借高面板葛叶。",
            ),
            cue(
                19,
                "Treo Máy 1 Chạm • Trần 500M+",
                "1-Click Full Auto • 500M+ Cap",
                "点开始全自动 · 上限5亿+",
                "Mã đội hình đã cài sẵn toàn bộ khóa kỹ năng — bấm Bắt Đầu là treo máy 100%. Tổng sát thương phụ thuộc Ngự Hồn của 2 đợt Tiểu Kỳ Lân, trần sát thương lên tới hơn 500 triệu!",
                "The lineup code pre-sets every skill lock — simply press Start for 100% Full Auto. Depending on the 2 Mini-Kirin Soul waves, damage scales past 500M+!",
                "阵容码已设置好全部技能，点战斗开始即可全程挂机；伤害取决于两波小麒麟给的御魂，上限可达5亿+！",
            ),
            cue(
                44,
                "Đợt Tiểu Kỳ Lân 1 • Ưu Tiên Cuồng Cốt & Phá Thế",
                "1st Mini-Kirin Split • Soul Priority",
                "首波小麒麟 · 御魂收益排序",
                "Đợt tách Tiểu Kỳ Lân đầu (70% máu): thứ tự Ngự Hồn ngon nhất là Cuồng Cốt > Phá Thế > Võng Thiết (xuyên 50% giáp tăng ~3% tổng ST) > bộ 2 Chí Mạng / Tấn Công.",
                "1st Mini-Kirin split (70% HP): optimal Soul priority is Kyokotsu > Shadow > Claws (50% DEF ignore adds ~3% total DMG) > CRIT / ATK 2-piece sets.",
                "第一波小麒麟御魂优先级：狂骨＞破势＞网切（50%无视防御约提升3%总伤）＞暴击/攻击两件套。",
            ),
            cue(
                56,
                "Lưu Ý Tránh Tiểu Kỳ Lân Châm Nữ",
                "Avoid Seductress Mini-Kirin",
                "避坑提示 · 针女为负收益御魂",
                "Châm Nữ, Xúc Xắc Quỷ và Tranh đều là Ngự Hồn giảm sát thương — đặc biệt Châm Nữ sẽ làm loạn nhịp đếm đòn của Ẩn Niệm khiến đoạn sát thương cuối của Kuzunoha hụt mất 60% khuếch đại!",
                "Seductress, Dice, and Scarlet are negative-value Souls — especially Seductress, whose extra procs disrupt Possessor's hit counter so Kuzunoha's final hit loses its 60% boost!",
                "针女、骰子鬼、狰均为负收益御魂，尤其是针女会打乱隐念段数顺序，导致葛叶最后一段经常吃不到60%加成！",
            ),
            cue(
                75,
                "Giây 82 Mở Cầm Nguyệt • Tháo Điều Luật Nhuận Tâm",
                "82s Moon Zither • Unequip Passive",
                "82秒开出琴月 · 务必卸调律润心",
                "Khoảng giây thứ 82 Fujiwara tự động mở Cầm Nguyệt Tề Minh giúp sát thương bùng nổ mạnh về sau (nhớ bắt buộc tháo nội tại Điều Luật Nhuận Tâm!).",
                "Around 82s into the fight Fujiwara automatically opens Moon Zither for a massive damage spike (remember to unequip his Harmonious Tuning passive!).",
                "实战约82秒自动开出琴月加成，后续伤害大幅飙升（记得务必卸载被动技能“调律润心”）。",
            ),
            cue(
                82,
                "Cơ Chế Xét Đòn AoE Lên Tiểu Kỳ Lân Nguyên Tố",
                "AoE Hit Order on Elemental Mini-Kirins",
                "属性小麒麟AOE结算机制解析",
                "Giải thích cơ chế: đòn AoE không đánh cùng lúc mà xét lần lượt theo vị trí đứng nên luôn hạ Tiểu Hỏa Kỳ Lân đứng thứ 2 bên phải — vì vậy khi treo Auto chỉ có Phong Kỳ Lân (Hỏa khắc Phong) mới tự ăn được +50% Công nguyên tố.",
                "Mechanic note: AoE attacks resolve sequentially by position and kill the right-2nd Fire Mini-Kirin first — meaning on Full Auto only Wind Kirin (Fire counters Wind) gets the +50% elemental ATK buff.",
                "机制科普：群体AOE按站位依次结算，开大只能吃到右二火属性小麒麟加成（火克风，故仅风麒麟挂机开大能白嫖属性加攻）。",
            ),
            cue(
                125,
                "Đợt Tiểu Kỳ Lân 2 • Nhận Cuồng Cốt Bứt Tốc",
                "2nd Mini-Kirin Split • Kyokotsu Boost",
                "第二波小麒麟 · 吃到狂骨爆发",
                "Đợt Tiểu Kỳ Lân thứ 2 (02:05) rơi đúng Cuồng Cốt + 1 bộ Chí Mạng + 1 bộ Công: sát thương của Kuzunoha vọt thẳng từ 154 triệu lên hơn 321.9 triệu (02:54)!",
                "2nd Mini-Kirin wave (02:05) grants Kyokotsu + CRIT + ATK bonuses, rocketing Kuzunoha's damage from 154M past 321.9M by 02:54!",
                "第二波小麒麟（02:05）给到狂骨+一暴击一攻击御魂，总伤害从1.54亿一路飙升突破3.219亿（02:54）！",
            ),
            cue(
                193,
                "Bảng Ngự Hồn • Kuzunoha 85% CM & Sakuya 120 Tốc",
                "Soul Panels • 85% CRIT Kuzunoha & 120-SPD Sakuya",
                "片尾面板 · 85暴葛叶与120速火灵咲耶",
                "Trưng bày chi tiết toàn đội: Kuzunoha Ẩn Niệm + Thổ Tri Thù chỉ cần 85% Chí Mạng; Kannazuki Cộng Tiềm > Himiko thuần Điệu Bình Hỏa (>240 tốc, Thủ >750) > Sakuya cố định 120 tốc Hỏa Linh > Shokurei Đồ Phật + Taishakuten Du Xích Tử + Đạo Hà Tuệ Tiễn.",
                "Full build panels: 85% CRIT Possessor + Tsuchigumo Kuzunoha; >240 SPD Merrow Kannazuki & pure Tsurubebi Himiko (DEF >750); base 120-SPD Azure Basan Sakuya; Nuribotoke Shokurei & Abura-akago + Prosperity Arrow Taishakuten.",
                "片尾面板：隐土葛叶85暴击即可；共潜神无月>纯钓瓶火卑弥呼(>240)>120原速火灵咲耶>涂佛食灵、油赤子+稻荷穗箭帝释天。",
            ),
        ],
    },
    # =========================================================================
    # 2. BV1nUUNzRE2d — WIND KIRIN FULL AUTO 554M–580M+ (2026-12-15)
    # =========================================================================
    "BV1nUUNzRE2d": {
        "synopsis": {
            "vi": "Thực chiến Phong Kỳ Lân ngày 15/12/2026 treo Tự Động 100% cán mốc 554M–580M+: khắc chế triệt để đòn đẩy lùi thanh hành động của Phong Kỳ Lân bằng trục tốc 248 > Sakuya Hỏa Linh (>245) > Himiko Điệu Bình Hỏa (>240) > 202 > Kannazuki Chiêu Tài (>200) > 144 > Taishakuten Di Niệm Hỏa (>142) > 128 > Kuzunoha Ẩn Niệm + Thổ Tri Thù & Shokurei Đồ Phật, mở Cầm Nguyệt ngay giây 73 và tự ăn +50% Công Tiểu Hỏa Kỳ Lân!",
            "en": "Dec 15, 2026 Wind Kirin 100% Full-Auto showcase reaching 554M–580M+: neutralizes Wind Kirin's action-bar pushback via 248 > Azure Basan Sakuya (>245) > Tsurubebi Himiko (>240) > 202 > Fortune Cat Kannazuki (>200) > 144 > Wispzoa Taishakuten (>142) > 128 > Possessor Tsuchigumo Kuzunoha & Nuribotoke Shokurei, unlocking Moon Zither at 73s and auto-claiming +50% Fire Mini-Kirin ATK!",
            "zh": "2026年12月15日风麒麟全自动挂机5.54亿～5.8亿实录：专为抗风麒麟推条设计的248>火灵咲耶(>245)>钓瓶火卑(>240)>202>招财神无月(>200)>144>遗念火帝(>142)轴，73秒开出琴月且自动白嫖火小麒麟50%加攻！",
        },
        "subtitles": [
            cue(
                7,
                "Mượn Ô #6 Hiệp Chiến • Bản Tự Động Phong Kỳ Lân",
                "6th Co-op Slot • Wind Kirin Full-Auto Setup",
                "协战借人 · 风麒麟专属抗推条挂机",
                "Đội hình Treo Tự Động 100% chuyên trị Phong Kỳ Lân: nhớ mượn thức thần thứ 6 trong mục «Hiệp Chiến» (đủ tướng thì mượn Kuzunoha chỉ số cao nhất Hội).",
                "Dedicated Wind Kirin 100% Full-Auto lineup: borrow your 6th Shikigami from 'Co-op Assist' on the Wind Kirin lobby.",
                "风麒麟全自动挂机阵容：开战前在麒麟界面点击「协战」借第6个式神（全齐借高面板葛叶）。",
            ),
            cue(
                19,
                "Khắc Chế Đẩy Lùi Thanh Tốc • Bấm Bắt Đầu Là Treo Máy",
                "Anti-Pushback Speed Tuning • 1-Click Auto",
                "破解风麒麟推条 · 点开始即挂机",
                "Phong Kỳ Lân đẩy lùi thanh hành động rất gắt và AI của Sakuya chỉ dùng Chiêu 3, nên trục tốc này đã được cân chỉnh riêng — chỉ cần nhập mã và bấm Bắt Đầu treo máy!",
                "Wind Kirin pushes action bars aggressively while Auto Sakuya spams Skill 3, so this speed axis is custom-calibrated for 1-click hands-free play!",
                "针对风麒麟大概率推条与咲耶AI只开3技能专门校准配速，导入阵容码点战斗开始即可全程挂机！",
            ),
            cue(
                43,
                "Đợt Tiểu Kỳ Lân 1 • Ăn Ngay Cuồng Cốt + Phá Thế",
                "1st Mini-Kirin Split • Kyokotsu + Shadow Roll",
                "首波小麒麟 · 喜提狂骨+破势",
                "Đợt Tiểu Kỳ Lân đầu tiên nổ ngay bộ đôi Cuồng Cốt + Phá Thế cực đẹp (trần sát thương của đội Phong Kỳ Lân này có thể vươn tới 600M–700M!).",
                "1st Mini-Kirin split rolls both Kyokotsu and Shadow right away (this Full-Auto Wind Kirin build has a 600M–700M ceiling!).",
                "第一波小麒麟直接刷出狂骨+破势黄金组合（这套风麒麟挂机上限可达六七亿）！",
            ),
            cue(
                74,
                "Giây 73 Mở Cầm Nguyệt • Tự Ăn +50% Công Hỏa Khắc Phong",
                "73s Moon Zither • Auto +50% Fire-vs-Wind ATK",
                "73秒开出琴月 · 自动白嫖50%火克风加攻",
                "Ngay giây 73 Fujiwara đã mở xong Cầm Nguyệt Tề Minh! Đặc biệt ở giây 80–86 khi Tiểu Kỳ Lân nguyên tố ra sân, đòn AoE tự động hạ Tiểu Hỏa Kỳ Lân đứng thứ 2 bên phải (Hỏa khắc Phong) giúp Kuzunoha nhận luôn +50% Công!",
                "Fujiwara opens Moon Zither at just 73s! Better yet, at 80–86s Kuzunoha's Auto AoE kills the right-2nd Fire Mini-Kirin (Fire counters Wind), granting an automatic +50% ATK bonus!",
                "仅73秒即开出琴月加成！80–86秒属性小麒麟出现时，开自动AOE直接击杀右二火属性小麒麟（火克风），白嫖50%攻击力加成！",
            ),
            cue(
                129,
                "Đợt Tiểu Kỳ Lân 2 • Trùng Phá Thế Nhưng Vẫn Vượt 400M",
                "2nd Mini-Kirin Split • Past 400M Midgame",
                "第二波小麒麟 · 伤害突破4亿",
                "Đợt Tiểu Kỳ Lân thứ 2 (02:09) ra 2 con Phá Thế (bộ Phá Thế thứ 2 không cộng dồn), nhưng lượng sát thương vẫn bứt tốc vượt 404 triệu ở 02:21!",
                "2nd Mini-Kirin wave (02:09) rolls duplicate Shadow sets (duplicate 4pc doesn't stack), yet damage still blasts past 404M by 02:21!",
                "第二波小麒麟（02:09）刷出双破势（第二个破势0加成），但伤害依旧在02:21轻松冲破4.04亿！",
            ),
            cue(
                178,
                "Nước Rút Cuối Trận • Cán Đích 554M+ Hoàn Toàn Tự Động",
                "Closing Barrage • 554M+ Hands-Free Finish",
                "收尾冲刺 · 全自动定格5.54亿+",
                "Chuỗi oanh tạc 30 giây cuối đưa tổng sát thương vượt mốc 554.02 triệu (03:04) hoàn toàn không chạm tay một lần nào!",
                "The final 30-second barrage pushes total damage past 554.02M (03:04) with zero manual inputs!",
                "最后半分钟连续爆发将总伤害推过5.54亿（03:04），全程零手动操作！",
            ),
            cue(
                202,
                "Bảng Ngự Hồn • Lưu Ý Taishakuten Phải Đạt >142 Tốc",
                "Soul Panels • Taishakuten Must Exceed 142 SPD",
                "面板细节 · 帝释天务必提至142+速",
                "Bảng chỉ số chuẩn tốc cuối video: 248 > Sakuya Hỏa Linh (245) > Himiko Điệu Bình Hỏa (>240) > 202 > Kannazuki Chiêu Tài (200) > 144 > Taishakuten Di Niệm Hỏa + Đạo Hà Tuệ Tiễn (>142 tốc, để 138 tốc dễ bị đẩy hụt Kim Liên) > Kuzunoha 85% CM & Shokurei Đồ Phật.",
                "End-of-video Soul showcase: 248 > Azure Basan Sakuya (245) > Tsurubebi Himiko (>240) > 202 > Fortune Cat Kannazuki (200) > 144 > Wispzoa + Prosperity Arrow Taishakuten (must be >142 SPD; 138 SPD can miss Lotus!) > 85% CRIT Kuzunoha & Nuribotoke Shokurei.",
                "片尾配速总结：248>火灵咲耶>245>钓瓶火卑>240>202>招财神无月>200>144>遗念火穗箭帝>142（138速极端情况放不出金莲，务必142+速）>85暴隐土葛叶、涂佛食灵。",
            ),
        ],
    },
    # =========================================================================
    # 3. BV1XhSPz3ErL — WIND KIRIN 3-SPEED CLIMB 734.85M (2026-12-21)
    # =========================================================================
    "BV1XhSPz3ErL": {
        "synopsis": {
            "vi": "Thực chiến kỷ lục 734.85 triệu sát thương trên Phong Kỳ Lân ngày 21/12/2026 (trần 900M): vận hành trục 3 tầng tăng tốc Hợp Thủ cho Kuzunoha 312% STCM đi cùng Himiko (Di Niệm Hỏa + Địa Chấn Niệm) > Kannazuki (Chiêu Tài + Địa Chấn Niệm, 238–240 tốc) > Sakuya set lẻ (201–202.8 tốc) > Taishakuten Hỏa Linh (144–146 tốc) + Shokurei (Mộc Mị + Đạo Hà Tuệ Tiễn). Đầu trận 0 sát thương dễ dàng chọn Tiểu Kỳ Lân Cuồng Cốt/Phá Thế!",
            "en": "Dec 21, 2026 Wind Kirin 734.85M record Climb showcase (900M ceiling): runs the 3x Co-Guard speed rotation on a 312% CRIT DMG Kuzunoha alongside 238–240 SPD Wispzoa+Namazu Himiko & Fortune Cat+Namazu Kannazuki > 201–202.8 SPD broken-set Sakuya > 144–146 SPD Azure Basan Taishakuten + Tree Nymph Prosperity Arrow Shokurei. Deals 0 early boss damage for effortless Wave-1 Mini-Kirin resets!",
            "zh": "2026年12月21日风麒麟3加速葛叶冲榜7.348亿实录（双狂一破，上限9亿）：240>遗念火地震鲶卑>招财地震鲶神无月>238>202.8>散件咲耶>201>146>火灵帝>144>隐土葛叶、木魅穗箭食灵；前期0伤害轻松刷首波狂破小麒麟！",
        },
        "subtitles": [
            cue(
                7,
                "Đội Hình Đua Top 734M • Trục 3 Tầng Tăng Tốc",
                "734M Climb Lineup • 3x Co-Guard Speed Axis",
                "风麒麟3加速冲榜 · 协战借第6人",
                "Giáo án đua Top Phong Kỳ Lân cho Kuzunoha ăn đủ 3 tầng tăng tốc Hợp Thủ: mượn ô #6 ở mục «Hiệp Chiến» và nhập mã |TA|dc9d199dfe78d153ddd79a932161c28c.",
                "Wind Kirin Rank #1 Climb feeding 3 Co-Guard speed stacks to Kuzunoha: borrow Slot #6 via Co-op Assist and import |TA|dc9d199dfe78d153ddd79a932161c28c.",
                "风麒麟3加速葛叶冲榜打法：协战借齐第6个式神并导入阵容码 |TA|dc9d199dfe78d153ddd79a932161c28c。",
            ),
            cue(
                26,
                "Mở Màn • Sakuya Kéo Fujiwara Tích Âm Luật",
                "Opener • Sakuya S2 Pulls Fujiwara",
                "开局 · 咲耶锁2拉藤原叠音律",
                "Khóa Chiêu 2 cho Himiko, Kuzunoha, Taishakuten, Sakuya và Hợp Thủ cho Shokurei: lượt đầu Sakuya kéo Fujiwara rồi vòng 2 chuyển về Yêu Thuật mở Chiêu 3 (nếu Sakuya bị đẩy tụt sau Himiko/Kuzunoha thì mở Chiêu 3 trước rồi vòng 2 mới khóa Chiêu 2 kéo Fujiwara).",
                "Lock Skill 2 on Himiko/Kuzunoha/Taishakuten/Sakuya and Co-Guard on Shokurei: Turn 1 Sakuya pulls Fujiwara then switches to Skill 3 on Turn 2 (reverse the two turns if Wind Kirin pushes Sakuya behind Himiko/Kuzunoha).",
                "开局卑、葛、帝、咲耶锁2，食灵锁合守：咲耶首轮拉藤原叠音律、次轮切妖术开3（若被推到卑/葛后则先开3次轮再锁2拉藤原）。",
            ),
            cue(
                32,
                "Đủ 3 Cửu Vĩ Chi Lực • Kuzunoha Soán Vị 0 Sát Thương",
                "3 Nine-Tails Stacks • 0-DMG Usurp & Reset Window",
                "3层九尾幻化 · 前期0伤害方便重刷",
                "Trước lượt Himiko tắt Dấu Xanh để kéo Kuzunoha, tới lượt Kuzunoha đặt Dấu Xanh kéo Fujiwara; đủ 3 tầng Cửu Vĩ thì bật Yêu Thuật Soán Vị rồi khóa ngay Chiêu 2 kéo Fujiwara! Nhờ đầu trận 0 sát thương nên nếu Tiểu Kỳ Lân đầu không có Cuồng Cốt/Phá Thế có thể bấm thoát đánh lại ngay (00:45).",
                "Clear Green Mark before Himiko acts, then Green-Mark Fujiwara for Kuzunoha's pulls; at 3 Nine-Tails stacks, Usurp and immediately re-lock S2 to pull Fujiwara! Because 0 boss damage was dealt, you can exit directly if Wave-1 Mini-Kirins miss Kyokotsu/Shadow (00:45).",
                "葛叶满3层九尾之力切妖术幻化后马上锁2拉藤原；由于前期全程0伤害，首波小麒麟没出理想御魂可直接点退出重打（00:45）！",
            ),
            cue(
                51,
                "Quét Tiểu Kỳ Lân • Mở Cầm Nguyệt & Lên 3 Tăng Tốc",
                "Clear Mini-Kirins • Moon Zither & 3x Speed Stacks",
                "清小麒麟开琴月 · 叠满3层合守加速",
                "Kuzunoha mở đại chiêu quét Tiểu Kỳ Lân -> khóa lại Chiêu 2 kéo Fujiwara mở Cầm Nguyệt Tề Minh -> ngay sau Cầm Nguyệt (01:04), cho cả Kannazuki và Fujiwara khóa 1 lần Hợp Thủ để Kuzunoha đủ 3 tầng tăng tốc, sau đó Fujiwara khóa Chiêu 2 và Kuzunoha bật Yêu Thuật!",
                "Kuzunoha wipes Mini-Kirins -> locks S2 to pull Fujiwara into Moon Zither -> right after Moon Zither (01:04), have Kannazuki & Fujiwara each cast Co-Guard once so Kuzunoha hits 3 speed stacks, then lock Fujiwara S2 and set Kuzunoha to Skill!",
                "葛叶开大清小麒麟→锁2拉藤原放出琴月齐鸣→随后神无月与藤原各锁一次合守（01:04）帮葛叶叠满3层加速，再切藤原锁2、葛叶妖术！",
            ),
            cue(
                89,
                "Ăn +50% Công Tiểu Hỏa Kỳ Lân • Cách Bù Tầng Tăng Tốc",
                "+50% Fire Mini-Kirin ATK • Refreshing Speed Buffs",
                "吃火小麒麟50%加攻 · 掉速补合守细节",
                "Khoảng còn 2 phút 27 giây trên đồng hồ Boss (01:29), Tiểu Kỳ Lân nguyên tố xuất hiện giúp đòn AoE của Kuzunoha ăn trọn +50% Công; nếu bị Phong Kỳ Lân giảm tốc/đẩy lùi làm rớt tầng Hợp Thủ (01:48 & 02:51), chỉ cần cho Fujiwara hoặc Kannazuki bấm bù 1 lần Hợp Thủ!",
                "At ~2m27s remaining (01:29), Kuzunoha's AoE claims the Fire Mini-Kirin's +50% ATK buff; whenever Wind Kirin's slow/pushback drops a speed stack (01:48 & 02:51), have Fujiwara or Kannazuki tap Co-Guard once to refresh it!",
                "剩余2分27秒左右（01:29）出属性小麒麟，葛叶开大吃满50%加攻；若受推条减速掉加速（01:48、02:51），让藤原或神无月补一次合守即可！",
            ),
            cue(
                133,
                "Đợt Tiểu Kỳ Lân 2 • Song Cuồng Nhất Phá Bùng Nổ 500M+",
                "2nd Mini-Kirin Split • Double Kyokotsu Past 500M+",
                "次波再出狂骨 · 伤害狂飙破5.2亿",
                "Đợt Tiểu Kỳ Lân thứ 2 (02:13) tiếp tục nổ thêm Cuồng Cốt + bộ Chí Mạng kèm kích hoạt sát thương Khế Linh, đẩy sát thương phi mã qua 524 triệu ở 02:25!",
                "2nd Mini-Kirin split (02:13) lands a second Kyokotsu + CRIT bonus, propelling total damage past 524M by 02:25!",
                "第二波小麒麟（02:13）再给狂骨+暴击套，葛叶伤害一路狂飙在02:25突破5.24亿！",
            ),
            cue(
                190,
                "Mẹo Vài Giây Cuối Đánh Thường • Cán Kỷ Lục 734.85 Triệu!",
                "Final-Seconds Basic ATK Trick • 734.85M Record!",
                "最后几秒切普攻炸土 · 7.348亿收官",
                "Vài giây cuối trận (03:10): chuyển cả Kannazuki và Fujiwara sang Đánh Thường (Himiko cũng có thể đánh thường tùy nhịp) để nhường thời gian nổ nốt ấn Thổ Tri Thù, chốt kỷ lục 734.85 triệu sát thương!",
                "In the final seconds (03:10): switch Kannazuki and Fujiwara to Basic ATK so Tsuchigumo poison finishes detonating, locking in a massive 734.85M record!",
                "最后几秒（03:10）将神无月与藤原切普攻省动画抢土蜘蛛结算，最终总伤害定格7.348亿！",
            ),
            cue(
                209,
                "Bảng Ngự Hồn • Sakuya Set Lẻ 203 Tốc & Kuzunoha 312% STCM",
                "Soul Panels • 203-SPD Broken Sakuya & 312% CDMG Kuzunoha",
                "片尾面板 · 312爆伤葛叶与散件咲耶",
                "Trưng bày Ngự Hồn cuối video: Kuzunoha Ẩn Niệm + Thổ Tri Thù (85% CM, 312% STCM), Sakuya dùng set lẻ tốc 203 (đua top có Taishakuten Hỏa Linh nên không thiếu lửa), Himiko Di Niệm Hỏa + Địa Chấn Niệm & Kannazuki Chiêu Tài + Địa Chấn Niệm (238–240 tốc).",
                "End-of-video panels: 85% CRIT 312% CRIT DMG Possessor + Tsuchigumo Kuzunoha, 203-SPD broken-set Sakuya, 238–240 SPD Wispzoa+Namazu Himiko & Fortune Cat+Namazu Kannazuki, Azure Basan Taishakuten, and Tree Nymph + Prosperity Arrow Shokurei.",
                "片尾面板展示：85暴312%爆伤隐土葛叶、203速散件咲耶（火灵帝供火不缺火）、238–240速地震鲶卑神与木魅穗箭食灵。",
            ),
        ],
    },
    # =========================================================================
    # 4. BV1NnUSzXEr4 — WATER KIRIN FULL AUTO 400.31M–500M+ (2026-12-23)
    # =========================================================================
    "BV1NnUSzXEr4": {
        "synopsis": {
            "vi": "Thực chiến Thủy Kỳ Lân mới nhất ngày 23/12/2026 treo Tự Động 100% đạt 400.31 triệu sát thương (Top 1 Hội, trần 500M+): dùng chung mã đội hình với Hỏa Kỳ Lân nhưng nhấn mạnh quy tắc sống còn ở Thủy Kỳ Lân — Himiko BẮT BUỘC mang thuần Điệu Bình Hỏa (Thủ >750, tuyệt đối cấm ghép bộ 2 Lung Xa vì bị Thủy Kỳ Lân phản kích kéo tốc sẽ làm Kuzunoha Soán Vị trước khi Taishakuten kịp gắn Kim Liên)!",
            "en": "Latest Dec 23, 2026 Water Kirin 100% Full-Auto showcase hitting 400.31M damage (Guild Rank #1, 500M+ ceiling): shares the exact preset code with Fire Kirin while demonstrating Water Kirin's #1 rule — Himiko MUST run pure Tsurubebi (DEF >750, strictly NO Oboroguruma 2pc, or Water Kirin's counterattacks will pull her ahead and trigger Usurp before Taishakuten plants Golden Lotus)!",
            "zh": "2026年12月23日最新水麒麟全自动挂机4.003亿第一名实录（上限5亿+）：与火麒麟共用同一套阵容码，重点验证水麒麟核心铁律——卑弥呼必须带纯钓瓶火（严禁带胧车，否则受反击拉条会导致还没挂上金莲就提前幻化）！",
        },
        "subtitles": [
            cue(
                7,
                "Mượn Ô #6 Hiệp Chiến • Thủy Kỳ Lân Tự Động 100%",
                "Borrow 6th Co-op Slot • Water Kirin Full Auto",
                "协战借人 · 水火通用全自动挂机",
                "Thực chiến Thủy Kỳ Lân treo Tự Động 100% (dùng chung trực tiếp với Hỏa Kỳ Lân): vào mục «Hiệp Chiến» mượn thức thần thứ 6 và nhập mã |TA|e4b3234d8367ceb2edf57e5b1d96d440.",
                "Water Kirin 100% Full-Auto showcase (shared with Fire Kirin): borrow your 6th Shikigami via Co-op Assist and import |TA|e4b3234d8367ceb2edf57e5b1d96d440.",
                "水火麒麟通用全自动挂机实战：从麒麟界面「协战」借齐第6人，导入阵容码点开始即可全程挂机。",
            ),
            cue(
                25,
                "Quy Tắc Sống Còn • Himiko CẤM Ghép Bộ 2 Lung Xa!",
                "Vital Rule • NEVER Put Oboroguruma on Himiko!",
                "核心铁律 · 卑弥呼严禁带胧车！",
                "Lưu ý quan trọng nhất khi đánh Thủy Kỳ Lân: Himiko BẮT BUỘC mang thuần Điệu Bình Hỏa (Thủ >750), tuyệt đối không ghép Lung Xa — mang Lung Xa bị Thủy Kỳ Lân phản kích kéo lượt sẽ làm Kuzunoha biến hình trước khi Taishakuten kịp cắm Kim Liên!",
                "Critical Water Kirin rule: Himiko MUST wear pure Tsurubebi (DEF >750) with ZERO Oboroguruma pieces — Oboroguruma pulls under Water Kirin's counters cause Kuzunoha to transform before Taishakuten plants Golden Lotus!",
                "水麒麟第一注意事项：卑弥呼一定要纯钓瓶火不能带胧车！带胧车打水麒麟会因反击加速导致放不出金莲就提前幻化！",
            ),
            cue(
                43,
                "Đợt Tiểu Kỳ Lân 1 • Ăn Trọn Cuồng Cốt + Phá Thế",
                "1st Mini-Kirin Split • Kyokotsu + Shadow Roll",
                "首波小麒麟 · 狂骨破势+双攻击套",
                "Đợt tách Tiểu Kỳ Lân đầu tiên (00:43) thu về Cuồng Cốt + Phá Thế + 2 bộ Tấn Công (nhắc lại: tránh Tiểu Kỳ Lân Châm Nữ vì làm loạn thứ tự Ẩn Niệm của Kuzunoha).",
                "1st Mini-Kirin split (00:43) secures Kyokotsu + Shadow + 2 ATK bonuses (as always, avoid Seductress Mini-Kirins so Possessor's hit order stays intact).",
                "第一波小麒麟（00:43）拿到狂骨破势+两个攻击套加成（注意避开打乱隐念段数的针女小麒麟）。",
            ),
            cue(
                92,
                "Giây 102 Mở Cầm Nguyệt • Bứt Tốc Xuyên Bão Phản Kích",
                "102s Moon Zither • Powering Past Counterattacks",
                "102秒开出琴月 · 顶住反击持续爆发",
                "Do hoạt ảnh phản kích của Thủy Kỳ Lân tốn khá nhiều thời gian nên đến giây 102 Fujiwara mở Cầm Nguyệt Tề Minh (nhớ tháo nội tại Điều Luật Nhuận Tâm), ngay sau đó sát thương vọt qua 251 triệu ở 01:56!",
                "Because Water Kirin's frequent counterattacks consume clock time, Fujiwara's Moon Zither comes online at ~102s (Harmonious Tuning unequipped), surging past 251M by 01:56!",
                "由于水麒麟高频反击较费时间，约102秒开出琴月加成（记得卸掉“调律润心”），01:56总伤害迅速突破2.51亿！",
            ),
            cue(
                129,
                "Đợt Tiểu Kỳ Lân 2 • Thêm Võng Thiết Cán Đích 400.31M!",
                "2nd Mini-Kirin Split • Claws Push to 400.31M!",
                "次波补网切 · 4.003亿第一名结算",
                "Đợt Tiểu Kỳ Lân thứ 2 (02:09) cộng thêm Võng Thiết + 15% Chí Mạng + 15% Công, đưa tổng sát thương cuối trận đạt 400.31 triệu — Top 1 bảng xếp hạng Săn Kỳ Lân Hội (03:10)!",
                "2nd Mini-Kirin split (02:09) adds Claws + 15% CRIT + 15% ATK, carrying the run past 400.31M total damage for Guild Rank #1 (03:10)!",
                "第二波小麒麟（02:09）补上网切+15%暴击15%攻击，最终挂机斩获4.003亿伤害夺得寮内第一名（03:10）！",
            ),
            cue(
                196,
                "Bảng Ngự Hồn • Giải Thích Du Xích Tử + Đạo Hà Tuệ Tiễn",
                "Soul Panels • Why Abura-akago + Prosperity Arrow",
                "片尾面板 · 油赤子+稻荷穗箭帝解析",
                "Trưng bày chỉ số toàn đội: Kannazuki Cộng Tiềm (244 tốc) > Himiko thuần Điệu Bình Hỏa (242 tốc, Thủ 833) > Sakuya 120 tốc Hỏa Linh > Shokurei Đồ Phật (163% Kháng) + Taishakuten Du Xích Tử (cộng Thủ sống sót) + Đạo Hà Tuệ Tiễn (kéo 10% thanh tốc Fujiwara).",
                "Full equipment panels: 244-SPD Merrow Kannazuki > 242-SPD pure Tsurubebi Himiko (833 DEF) > 120-SPD Azure Basan Sakuya > 163%-RES Nuribotoke Shokurei + Abura-akago (DEF survivability) & Prosperity Arrow (10% Fujiwara pull) Taishakuten.",
                "片尾面板详解：244速共潜神无月>242速纯钓瓶火卑弥呼>120速火灵咲耶>163%抵抗涂佛食灵+油赤子（加防抗揍）配稻荷穗箭（拉条10%藤原）帝释天。",
            ),
        ],
    },
    # =========================================================================
    # 5. BV1bnyBzEEwb — WATER / FIRE 3-SPEED CLIMB 453.68M (2026-11-25)
    # =========================================================================
    "BV1bnyBzEEwb": {
        "synopsis": {
            "vi": "Thực chiến 453.68 triệu sát thương của Kinyoki ngày 25/11/2026 ngay sau bản điều chỉnh giảm kéo tốc của Kuzunoha (từ 40% về 30%): thiết lập trục 3 tầng tăng tốc Hợp Thủ dùng chung cho Thủy • Hỏa • Phong Kỳ Lân (Kannazuki Cộng Tiềm > Himiko Điệu Bình Hỏa >232.73 tốc > Sakuya Hỏa Linh >144 tốc > Kuzunoha 85% CM Ẩn Niệm + Thổ Tri Thù + Taishakuten + Shokurei Mộc Mị + Fujiwara Lunar Lepus). Giải thích rõ sự khác biệt Dấu Xanh giữa Thủy Kỳ Lân và Hỏa/Phong Kỳ Lân!",
            "en": "Kinyoki's Nov 25, 2026 453.68M post-adjustment Climb showcase (adapted for Kuzunoha's 40% -> 30% pull change): establishes the 3x Co-Guard speed rotation shared across Water, Fire, and Wind Kirin (Merrow Kannazuki > >232.73 SPD Tsurubebi Himiko > >144 SPD Azure Basan Sakuya > 85% CRIT Possessor Tsuchigumo Kuzunoha + Taishakuten + Tree Nymph Shokurei + Lunar Lepus Fujiwara), detailing the exact Green-Mark difference between Water Kirin and Fire/Wind Kirin!",
            "zh": "2026年11月25日Kinyoki葛叶调整后3加速4.536亿冲榜实录（水火风通用轴）：神无月>卑弥呼(>232.73)>火灵咲耶(>144)>85暴隐土葛叶+散件帝+木魅食灵+3齐鸣月魔兔藤原，逐帧演示水麒麟与火/风麒麟开局绿标切换差异！",
        },
        "subtitles": [
            cue(
                5,
                "Mở Màn • Khác Biệt Dấu Xanh Giữa Thủy Lân & Hỏa/Phong Lân",
                "Opener • Water vs. Fire/Wind Green-Mark Rule",
                "开局绿标 · 水麒麟与火风麒麟区别",
                "Vào trận khóa Hợp Thủ cho Shokurei: nếu đánh Thủy Kỳ Lân thì đặt Dấu Xanh vào Himiko trước, đợi Kannazuki vừa buff cho Himiko xong lập tức chuyển Dấu Xanh sang Kuzunoha; còn đánh Hỏa/Phong Kỳ Lân thì đặt thẳng Dấu Xanh vào Kuzunoha ngay từ đầu!",
                "Lock Shokurei on Co-Guard on entry: on Water Kirin start with Green Mark on Himiko and snap it to Kuzunoha right after Kannazuki buffs Himiko; on Fire/Wind Kirin simply Green-Mark Kuzunoha from the very start!",
                "进场食灵锁合守：打水麒麟开局先标卑弥呼，等神无月给完技能立刻转标葛叶；打火/风麒麟开局直接绿标葛叶即可！",
            ),
            cue(
                10,
                "Himiko Kéo Kuzunoha • Chuyển Dấu Xanh Sang Fujiwara",
                "Himiko Pulls Kuzunoha • Green-Mark Fujiwara",
                "卑2拉葛后 · 立即转标藤原",
                "Ngay sau khi Himiko dùng Chiêu 2 kéo Kuzunoha (00:10): lập tức chuyển Dấu Xanh sang Fujiwara để Kuzunoha dùng Chiêu 2 kéo Fujiwara tích Luật Âm!",
                "Right after Himiko pulls Kuzunoha with Skill 2 (00:10): immediately switch Green Mark onto Fujiwara so Kuzunoha pulls Fujiwara!",
                "卑弥呼2技能拉完葛叶后（00:10）：立即将绿标转给藤原道长，让葛叶2技能拉藤原！",
            ),
            cue(
                15,
                "Sakuya Mở Chiêu 3 Xong Khóa Chiêu 2 • Vòng Kéo Số 2",
                "Sakuya S3 -> Lock S2 • 2nd Green-Mark Cycle",
                "咲耶3完切2 · 第二轮绿标切换",
                "Sakuya tung xong Chiêu 3 trừ giáp thì chuyển khóa Chiêu 2 (00:15). Sau khi Kuzunoha kéo Fujiwara lần 2 (00:20): Thủy Kỳ Lân đổi Dấu Xanh về lại Himiko (Hỏa/Phong đổi về Kuzunoha); đợi Kannazuki buff xong lại chuyển nhanh sang Kuzunoha -> Fujiwara (00:30)!",
                "After Sakuya casts Skill 3, lock her on Skill 2 (00:15). Once Kuzunoha pulls Fujiwara a 2nd time (00:20): on Water Kirin move Green Mark back to Himiko (or to Kuzunoha on Fire/Wind), then snap it back to Kuzunoha -> Fujiwara after Kannazuki's next cast (00:30)!",
                "咲耶放完3技能切锁2技能（00:15）；葛叶第二次2拉藤原后（00:20）水麒麟改绿标卑（其他麒麟标葛），神无月行动后再转标葛→藤原（00:30）！",
            ),
            cue(
                35,
                "Kuzunoha Soán Vị • Kéo Fujiwara Rồi Tắt Dấu Xanh",
                "Kuzunoha Usurps • Pull Fujiwara & Clear Mark",
                "葛叶归源幻化 · 切2拉藤原后取消绿标",
                "Sakuya kéo Fujiwara bồi Luật Âm; chuyển Kuzunoha sang Yêu Thuật để Soán Vị, vừa biến hình xong khóa ngay Chiêu 2 kéo Fujiwara 1 nhịp rồi tắt Dấu Xanh và mở lại Yêu Thuật cho Kuzunoha (00:35)!",
                "Sakuya pulls Fujiwara; switch Kuzunoha to Skill to Usurp, immediately tap Skill 2 once to pull Fujiwara, then clear Green Mark and switch Kuzunoha back to Skill (00:35)!",
                "咲耶2拉藤原攒律音；葛叶切妖术归源幻化，幻化后立刻切2拉一次藤原，随后取消绿标并将葛叶切回妖术（00:35）！",
            ),
            cue(
                45,
                "Quét Tiểu Kỳ Lân • Đẩy Đủ 9 Tầng Luật Âm Cho Fujiwara",
                "Wipe Mini-Kirins • Push Fujiwara to 9 Melody Stacks",
                "大招清小麒麟 · 补拉叠满9层律音",
                "Himiko tự kéo Kuzunoha tung đại chiêu dọn sạch đợt Tiểu Kỳ Lân đầu (00:45), sau đó Kuzunoha lại chuyển Chiêu 2 kéo Fujiwara, tắt Dấu Xanh cho Himiko kéo Kuzunoha rồi chấm lại Fujiwara thêm 1 nhịp là tròn 9 tầng Luật Âm (00:59)!",
                "Himiko pulls Kuzunoha to wipe Wave-1 Mini-Kirins (00:45), then Kuzunoha uses Skill 2 twice more onto Fujiwara (clearing Green Mark briefly for Himiko's pull at 00:50) to hit all 9 Melody stacks by 00:59!",
                "葛叶开大清掉小麒麟后（00:45）继续切2拉藤原，配合00:50取消绿标让卑拉葛再转标藤原，于00:59精准叠满9层律音！",
            ),
            cue(
                70,
                "Mở Cầm Nguyệt + 2 Lần Hợp Thủ • Khóa Chiêu 2 Treo Máy!",
                "Moon Zither + 2x Co-Guard • Lock S2 & Full Auto!",
                "开琴月合守2次 · 锁妖术2全程挂机",
                "Đủ 9 Luật Âm: Kuzunoha bật Yêu Thuật cố định; Fujiwara mở Cầm Nguyệt xong thì bấm Hợp Thủ ĐÚNG 2 LẦN (cộng với Shokurei là tròn 3 tầng tăng tốc) rồi khóa Fujiwara ở Chiêu 2 (01:09–01:14) treo máy tới cuối!",
                "At 9 Melody stacks: leave Kuzunoha on Skill; after Fujiwara casts Moon Zither, cast Co-Guard TWICE (completing 3 speed stacks alongside Shokurei), then lock Fujiwara on Skill 2 (01:09–01:14) for Full Auto!",
                "满9律音葛叶切妖术；藤原开出琴月后放2次合守（凑齐3加速）再改锁2技能（01:09-01:14），此后无需再管绿标！",
            ),
            cue(
                99,
                "Tiểu Kỳ Lân Nguyên Tố (01:39) • Có Thể Đánh Thường Ăn +50% Công",
                "Elemental Mini-Kirins (01:39) • Optional +50% ATK Snipe",
                "属性小麒麟出现 · 可普攻点杀吃50%加攻",
                "Khi Tiểu Kỳ Lân nguyên tố xuất hiện (còn ~2m22s trên đồng hồ Boss): có thể chuyển Kuzunoha sang Đánh Thường hạ con cùng hệ khắc chế để lấy +50% Công rồi bật lại Yêu Thuật (trong video để nguyên treo máy thẳng luôn vẫn dư sức nổ lớn)!",
                "When elemental Mini-Kirins appear (~2m22s remaining): optionally toggle Kuzunoha to Basic ATK to snipe the counter-element Mini-Kirin for +50% ATK, or simply stay hands-free on Auto as shown here!",
                "属性小麒麟出现时（01:39）：可切葛叶普攻击杀对应克制小麒麟吃50%加攻再切回妖术（视频直接全程挂机加速至结束）！",
            ),
            cue(
                168,
                "Tổng Kết Chiến Thắng • 453.68 Triệu Sát Thương!",
                "Victory Settlement • 453.68M Total Damage!",
                "战斗结算 · 4.536亿高分收官！",
                "Hoàn tất trận đấu với 453,683,396 sát thương trên Thủy Kỳ Lân — bộ khung 3 tầng tăng tốc dùng tốt cho cả Thủy, Hỏa và Phong Kỳ Lân!",
                "Run concludes at 453,683,396 total damage on Water Kirin — validating the post-adjustment 3-Speed setup across Water, Fire, and Wind Kirin!",
                "最终打出4.5368亿总伤害完美收官——这套葛叶调整后3加速流程水、火、风三大麒麟直接通用！",
            ),
        ],
    },
    # =========================================================================
    # 6. BV1sAmdzvEq1 — LIGHTNING KIRIN FULL AUTO 296.42M (2026-12-17)
    # =========================================================================
    "BV1sAmdzvEq1": {
        "synopsis": {
            "vi": "Thực chiến Lôi Kỳ Lân ngày 17/12/2026 treo Tự Động 100% đạt 296.42 triệu sát thương (trần 400M) không bị lỗi nuốt sát thương: Lôi Kỳ Lân miễn nhiễm sát thương sau lượt nên nếu Kuzunoha đi ngay sau Kỳ Lân sẽ bị nuốt mất Bữa Tiệc — chuẩn tốc 210 > Himiko (set lẻ + Thận Khí Lâu) > Kannazuki (Điệu Bình Hỏa + Thận Khí Lâu) > 209 > 128 > Sakuya (Du Xích Tử + Thận Khí Lâu), Shokurei (Bạng Tinh + Đạo Hà Tuệ Tiễn), Taishakuten (Hỏa Linh + Thận Khí Lâu) & Kuzunoha (85% CM Ẩn Niệm + Hoang Khô Lâu) + Fujiwara (Tomb Guard 3 Tề Minh) khắc phục triệt để 100%!",
            "en": "Dec 17, 2026 Lightning Kirin 100% Full-Auto showcase hitting 296.42M damage (400M ceiling) with ZERO swallowed Feast ticks: Lightning Kirin is immune to post-turn damage if Kuzunoha acts right behind it — tuning 210 > Broken+Shinkirou Himiko > Tsurubebi+Shinkirou Kannazuki > 209 > 128 > Abura-akago+Shinkirou Sakuya, Sea Sprite+Prosperity Arrow Shokurei, Azure Basan+Shinkirou Taishakuten & 85% CRIT Possessor+Odokuro Kuzunoha + Tomb Guard Fujiwara solves it completely!",
            "zh": "2026年12月17日雷麒麟“零吞伤”全自动挂机2.964亿（上限4亿）实录：针对雷麒麟免疫回合后伤害痛点，采用210>散蜃卑>钓蜃神无月>209>128>油蜃咲耶、蚌精穗箭食灵、火蜃帝与85暴隐荒葛叶+镇墓兽藤原，全程不吞一次伤害！",
        },
        "subtitles": [
            cue(
                6,
                "Mượn Ô #6 Hiệp Chiến • Lôi Kỳ Lân Tự Động Không Nuốt ST",
                "6th Co-op Slot • Zero-Swallow Lightning Auto",
                "协战借人 · 雷麒麟零吞伤全自动",
                "Đội hình Treo Tự Động 100% Lôi Kỳ Lân: vào mục «Hiệp Chiến» mượn thức thần thứ 6 và nhập mã |TA|03837b6a75d5b28eb3a0a6fb0f57f0c4.",
                "Lightning Kirin 100% Full-Auto setup: borrow your 6th Shikigami via Co-op Assist and import |TA|03837b6a75d5b28eb3a0a6fb0f57f0c4.",
                "雷麒麟全自动挂机阵容：在麒麟界面「协战」借第6个式神，导入阵容码点战斗开始即可全程挂机。",
            ),
            cue(
                23,
                "Giải Mã Lỗi Nuốt Sát Thương Của Lôi Kỳ Lân",
                "Why Lightning Kirin Swallows Post-Turn Damage",
                "核心原理 · 破解雷麒麟吞回合后伤害",
                "Cơ chế cực hiểm của Lôi Kỳ Lân: Boss miễn nhiễm sát thương sau lượt nên nếu Kuzunoha hành động ngay sát sau lượt Lôi Kỳ Lân sẽ bị nuốt sạch sát thương! Trục tốc 209–210 của bộ này đã test thực chiến không bị nuốt sát thương bất kỳ lần nào.",
                "Key Lightning Kirin quirk: the boss negates post-turn damage whenever Kuzunoha acts directly after Kirin! This 209–210 SPD calibration prevents Kuzunoha from ever landing in the swallowed window.",
                "雷麒麟痛点解析：雷麒麟免疫回合后伤害，一旦麒麟后面紧跟葛叶就会吞掉伤害；本套209–210配速实测全程零吞伤！",
            ),
            cue(
                52,
                "Thứ Tự Ngự Hồn Tiểu Kỳ Lân • Chỉ 1 Bộ Chí Mạng Có Tác Dụng",
                "Mini-Kirin Soul Priority • 1st CRIT Set Caps 100%",
                "小麒麟御魂 · 暴击套仅第一个有用",
                "Ưu tiên Ngự Hồn Tiểu Kỳ Lân vẫn là Cuồng Cốt > Phá Thế > Võng Thiết > bộ 2 Chí Mạng / Công (do Kuzunoha lắp sẵn 85% Chí Mạng nên chỉ cần bộ Chí Mạng đầu tiên là tròn 100% CM).",
                "Mini-Kirin Soul priority remains Kyokotsu > Shadow > Claws > CRIT / ATK 2pc (with 85% base CRIT on Kuzunoha, the very first CRIT Mini-Kirin caps her at 100%).",
                "小麒麟御魂优先级：狂骨＞破势＞网切＞暴击/攻击两件套（85暴葛叶吃第一个暴击套即满暴）。",
            ),
            cue(
                69,
                "Giây 70 Mở Cầm Nguyệt • Kích Hoạt Chắc Chắn Tomb Guard!",
                "70s Moon Zither • Guaranteed Tomb Guard Proc!",
                "70秒开琴月 · 雷麒麟开大必出镇墓兽",
                "Ngay giây 70 Fujiwara đã mở Cầm Nguyệt Tề Minh (nhớ tháo Điều Luật Nhuận Tâm), và ở giây 81 cú giật sét chí mạng của Lôi Kỳ Lân chắc chắn rút máu kích hoạt bùa tăng STCM của Khế Linh Tomb Guard!",
                "Fujiwara opens Moon Zither at 70s (Harmonious Tuning unequipped), and by 81s Lightning Kirin's AoE crit reliably drops HP to trigger Fujiwara's Tomb Guard CRIT DMG buff!",
                "70秒准时开出琴月加成（记得卸掉“调律润心”），且81秒雷麒麟开大暴击必定打出藤原镇墓兽契灵增伤！",
            ),
            cue(
                121,
                "Đợt Tiểu Kỳ Lân 2 Không Ra Cuồng/Phá • Vẫn Cán Đích 296.42M!",
                "296.42M Clear Even Without Wave-2 Kyokotsu/Shadow!",
                "次波无狂破 · 依然稳打2.964亿！",
                "Dù đợt Tiểu Kỳ Lân thứ 2 (02:00) không ra Cuồng Cốt hay Phá Thế (chỉ nhận 15% CM + 15% Công), đội hình vẫn treo Auto mượt mà cán đích 296,422,458 sát thương ở 02:57 (nếu ra Cuồng/Phá dễ dàng lên 400M)!",
                "Even though Wave-2 Mini-Kirins (02:00) missed both Kyokotsu and Shadow (granting only +15% CRIT/+15% ATK), Full Auto still finishes cleanly at 296.42M (02:57) — 400M ceiling on good rolls!",
                "即便第二波小麒麟（02:00）没出狂骨破势仅给15%攻击，全程挂机依然在02:57打出2.964亿高分（双波狂破上限可达4亿）！",
            ),
            cue(
                183,
                "Bảng Ngự Hồn • Toàn Bộ Phụ Trợ Ghép Thận Khí Lâu & Bạng Tinh",
                "Soul Panels • Shinkirou + Sea Sprite Stun Immunity",
                "片尾面板 · 全员蜃气楼+蚌精穗箭配置",
                "Trưng bày chỉ số: Kuzunoha Ẩn Niệm + Hoang Khô Lâu (85% CM, 305% STCM, tốc 120 <128); 210 > Himiko set lẻ + Thận Khí Lâu (210 tốc, 181% Kháng) > Kannazuki Điệu Bình Hỏa + Thận Khí Lâu (209–210) > Sakuya Du Xích Tử + Thận Khí Lâu (125 tốc), Shokurei Bạng Tinh + Đạo Hà Tuệ Tiễn (100% CM) & Taishakuten Hỏa Linh + Thận Khí Lâu (127 tốc).",
                "Full Soul panels: 85% CRIT 305% CDMG Possessor + Odokuro Kuzunoha (120 SPD); 210 > Broken+Shinkirou Himiko > Tsurubebi+Shinkirou Kannazuki > 209 > 125-SPD Abura-akago+Shinkirou Sakuya, 100%-CRIT Sea Sprite+Prosperity Arrow Shokurei & 127-SPD Azure Basan+Shinkirou Taishakuten.",
                "片尾面板：85暴305爆伤隐荒葛叶；210>散蜃卑>钓蜃神无月>209>128>油蜃咲耶、满暴蚌精穗箭食灵与火蜃帝释天。",
            ),
        ],
    },
    # =========================================================================
    # 7. BV1Edy2z4ELc — LIGHTNING KIRIN CLIMB 322M+ (2026-11-26)
    # =========================================================================
    "BV1Edy2z4ELc": {
        "synopsis": {
            "vi": "Thực chiến Đua Top Lôi Kỳ Lân 314M–322M+ ngày 26/11/2026 của Kinyoki sau khi Kuzunoha giảm kéo tốc xuống 30%: chuẩn tốc 210 > Kannazuki (Bạng Tinh + Thận Khí Lâu) > Himiko (Điệu Bình Hỏa + Thận Khí Lâu) > 200, Sakuya 135–142 tốc, Kuzunoha 117–128 tốc (Ẩn Niệm + Hoang Khô Lâu 85% CM), Taishakuten & Shokurei <135 tốc + Fujiwara (Tomb Guard 3 Tề Minh). Hướng dẫn chi tiết mẹo phút 02:30 chuyển Kuzunoha Đánh Thường hạ Tiểu Phong Kỳ Lân ngoài cùng bên phải ăn +50% Công!",
            "en": "Kinyoki's Nov 26, 2026 Lightning Kirin 314M–322M+ post-adjustment Climb guide: tunes 210 > Sea Sprite+Shinkirou Kannazuki > Tsurubebi+Shinkirou Himiko > 200, 135–142 SPD Sakuya, 117–128 SPD 85% CRIT Possessor+Odokuro Kuzunoha, <135 SPD Taishakuten & Nuribotoke+Prosperity Arrow Shokurei + Tomb Guard Fujiwara. Showcases the 2:30 Basic-ATK snipe on the rightmost Wind Mini-Kirin for +50% ATK!",
            "zh": "2026年11月26日Kinyoki雷麒麟葛叶调整版3.22亿冲榜实录：210>蚌蜃神无月>钓蜃卑弥呼>200、135–142速咲耶、117–128速85暴隐荒葛叶、<135速散蜃帝与涂佛穗箭食灵+镇墓兽藤原，详解前期叠10律音与2分30秒普攻点杀最右风小麒麟吃50%加攻技巧！",
        },
        "subtitles": [
            cue(
                7,
                "Mở Màn • Đặt Dấu Xanh Kuzunoha Rồi Chuyển Sang Fujiwara",
                "Opener • Green-Mark Kuzunoha -> Switch to Fujiwara",
                "开局绿标葛叶 · 卑拉后转标道长",
                "Vào trận đặt Dấu Xanh vào Kuzunoha (nếu cú giật sét đầu làm choáng trúng Taishakuten hoặc Fujiwara thì thoát đánh lại); ngay sau khi Himiko kéo Kuzunoha lượt đầu, chuyển Dấu Xanh sang Fujiwara và giữ nguyên cho tới lúc Kuzunoha Soán Vị!",
                "Green-Mark Kuzunoha on entry (retry if Turn-1 stun hits Taishakuten or Fujiwara); right after Himiko's first pull on Kuzunoha, move Green Mark onto Fujiwara and keep it there until Usurp!",
                "开局绿标葛叶（若首轮帝或道长被晕则退重打），卑弥呼拉完葛叶后切绿标道长，此后一直保持绿标道长直至篡位！",
            ),
            cue(
                25,
                "Himiko Mở Chiêu 3 Xong Khóa Chiêu 2 • Chuẩn Bị Soán Vị",
                "Himiko Casts S3 -> Lock S2 • Prep Usurp",
                "卑开3后切2 · 葛拉道长后切妖术",
                "Ở vòng 2 sau khi Himiko tự động mở Chiêu 3 kéo Kuzunoha thì chuyển Himiko sang khóa Chiêu 2; Kuzunoha dùng Chiêu 2 kéo Fujiwara xong cũng chuyển sang Yêu Thuật (vẫn giữ nguyên Dấu Xanh trên Fujiwara).",
                "On Cycle 2, once Himiko auto-casts Skill 3 to pull Kuzunoha, lock Himiko on Skill 2; after Kuzunoha pulls Fujiwara, switch Kuzunoha to Skill without changing Green Mark.",
                "第二轮卑弥呼自动开3后切锁2技能；葛叶拉完道长后切妖术（无需更换绿标）。",
            ),
            cue(
                31,
                "Kuzunoha Quy Nguyên • Khóa Nhanh Chiêu 2 Kéo Fujiwara",
                "Kuzunoha Transforms • Quick S2 Pull & Clear Mark",
                "归源后锁2拉一次道长 · 取消绿标清怪",
                "Ngay khi Kuzunoha tung Quy Nguyên biến hình (00:31): lập tức khóa Chiêu 2 kéo Fujiwara 1 lần trong lượt mới, sau đó trả Kuzunoha về Yêu Thuật và tắt Dấu Xanh!",
                "Right as Kuzunoha transforms via Return to Origin (00:31): quickly lock Skill 2 to pull Fujiwara once in her bonus turn, then set Kuzunoha back to Skill and clear Green Mark!",
                "葛叶施放归源术后（00:31）立刻锁2拉一次道长，随后切回妖术并取消绿标！",
            ),
            cue(
                43,
                "Dọn Tiểu Kỳ Lân • Đẩy Nhanh Cầm Nguyệt (Hoặc Treo Máy Luôn)",
                "Clear Mini-Kirins • Fast Moon Zither (Or Lazy Auto)",
                "大招清小麒麟 · 攒律音开琴月（懒人可挂机）",
                "Kuzunoha mở đại chiêu quét sạch Tiểu Kỳ Lân (00:43): người chơi thích nhàn có thể treo Auto luôn từ đây chờ Cầm Nguyệt; muốn tối đa điểm thì khóa lại Kuzunoha Chiêu 2 kéo Fujiwara (lượt Himiko nhớ tắt Dấu Xanh để Himiko kéo Kuzunoha chứ không kéo Fujiwara!).",
                "Kuzunoha wipes Wave-1 Mini-Kirins (00:43): lazy players can Auto from here until Moon Zither; for max damage, re-lock Kuzunoha S2 on Fujiwara (briefly clearing Green Mark on Himiko's turn at 00:49 so Himiko pulls Kuzunoha!).",
                "葛叶大招清掉小麒麟后（00:43）：懒人可直接挂机等琴月；冲极限分可继续让葛叶锁2拉道长（注意卑回合取消绿标让卑拉葛叶，00:49）！",
            ),
            cue(
                55,
                "Mở Cầm Nguyệt + 1 Lần Hợp Thủ • Fujiwara Khóa Chiêu 2",
                "Moon Zither + 1x Co-Guard • Lock Fujiwara S2",
                "道长琴月后合守1次 · 锁2全程挂机",
                "Fujiwara mở Cầm Nguyệt xong (00:55): bấm Hợp Thủ ĐÚNG 1 LẦN rồi khóa Fujiwara ở Chiêu 2 (01:13), Kuzunoha để Yêu Thuật treo máy (chưa kích Tomb Guard ngay cũng không sao, nhịp sau Boss đánh trúng Fujiwara sẽ tự kích!).",
                "Once Fujiwara casts Moon Zither (00:55): cast Co-Guard ONCE, then lock Fujiwara on Skill 2 (01:13) and leave Kuzunoha on Auto (Tomb Guard will proc naturally as Kirin hits Fujiwara later!).",
                "道长开出琴月后（00:55）放一次合守，随后于01:13锁2技能、葛叶锁妖术挂机（暂未出镇墓兽没关系，后续道长挨打自然触发）！",
            ),
            cue(
                103,
                "Mẹo Phút 02:30 • Đánh Thường Tiểu Phong Kỳ Lân Bên Phải (+50% Công)",
                "2:30 Trick • Basic-ATK Far-Right Wind Mini-Kirin (+50% ATK)",
                "属性小麒麟阶段 · 普攻点杀最右风小怪+50%攻",
                "Khi đợt Tiểu Kỳ Lân nguyên tố xuất hiện (01:43, đồng hồ Boss ~2m20s): ở ngày Thứ 5 Lôi Kỳ Lân, chuyển Kuzunoha sang Đánh Thường chấm hạ Tiểu Phong Kỳ Lân đứng NGOÀI CÙNG BÊN PHẢI để nhận vĩnh viễn +50% Tấn Công, sau đó khóa lại Yêu Thuật!",
                "When elemental Mini-Kirins spawn (01:43, ~2m20s left on Boss timer): on Thursday Lightning Kirin, switch Kuzunoha to Basic ATK to snipe the FAR-RIGHT Wind Mini-Kirin for +50% ATK, then switch back to Skill!",
                "属性小麒麟刷出时（01:43，剩余约2分20秒）：周四雷麒麟切葛叶普攻点杀最右边的风属性小麒麟即可吃满50%攻击加成，随后切回妖术挂机！",
            ),
            cue(
                163,
                "Tự Động Xả Sát Thương Nửa Cuối • Cán Mốc 314M–322M+!",
                "Hands-Free Final Stretch • 314M–322M+ Finish!",
                "后半程全自动猛攻 · 突破3.14亿～3.22亿！",
                "Từ đây treo Tự Động hoàn toàn tới giây cuối cùng: sát thương tăng tốc vượt 201 triệu (02:43) và cán đích hơn 314.20–322 triệu sát thương ở giây cuối (03:25)!",
                "Ride Full Auto straight to the buzzer: damage accelerates past 201M (02:43) and finishes at 314.20M–322M+ (03:25)!",
                "此后全程挂机无需操作，伤害从2.01亿（02:43）一路冲破3.14亿～3.22亿（03:25）高分收官！",
            ),
        ],
    },
}


def validate_all():
    for bvid, entry in KIRIN_THEATERS.items():
        syn = entry["synopsis"]
        assert not HANZI_RE.search(syn["vi"]), f"Hanzi leak in {bvid} synopsis.vi: {syn['vi']}"
        assert not HANZI_RE.search(syn["en"]), f"Hanzi leak in {bvid} synopsis.en: {syn['en']}"
        assert not VI_DIACRITIC_RE.search(syn["en"]), f"VI leak in {bvid} synopsis.en: {syn['en']}"
        assert not VI_DIACRITIC_RE.search(syn["zh"]), f"VI leak in {bvid} synopsis.zh: {syn['zh']}"
        prev = -1
        for idx, c in enumerate(entry["subtitles"]):
            assert c["start"] > prev, f"Non-increasing start in {bvid} cue #{idx}: {c['start']} <= {prev}"
            prev = c["start"]
            for fld in (c["tag"], c):
                assert not HANZI_RE.search(fld["vi"]), f"Hanzi leak in {bvid} cue #{idx} vi: {fld['vi']}"
                assert not HANZI_RE.search(fld["en"]), f"Hanzi leak in {bvid} cue #{idx} en: {fld['en']}"
                assert not VI_DIACRITIC_RE.search(fld["en"]), f"VI leak in {bvid} cue #{idx} en: {fld['en']}"
                assert not VI_DIACRITIC_RE.search(fld["zh"]), f"VI leak in {bvid} cue #{idx} zh: {fld['zh']}"


def main():
    validate_all()
    with open(JSON_PATH, encoding="utf-8") as f:
        payload = json.load(f)

    patched = 0
    for r in payload.get("regions", []):
        for m in r.get("modes", []):
            for st in m.get("stages", []):
                tm = st.get("team", {})
                bvid = tm.get("bvid", "")
                if bvid in KIRIN_THEATERS:
                    vt = KIRIN_THEATERS[bvid]
                    tm["video_streams"] = {
                        "1080p": f"{REL_BASE}/{bvid}_1080p.mp4",
                        "720p": f"{REL_BASE}/{bvid}_720p.mp4",
                    }
                    tm["video_synopsis"] = vt["synopsis"]
                    tm["video_subtitles"] = vt["subtitles"]
                    patched += 1

    assert patched == 8, f"Expected to patch all 8 Guild Kirin stages, got {patched}"

    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    with open(JS_PATH, "w", encoding="utf-8") as f:
        f.write("/* Auto-generated Nov-Dec 2026 Guild Kirin Compendium — 4 Elemental Kirins + 1080p/720p 2-Col Theaters */\n")
        f.write("window.ONMYOJI_GUILD_KIRIN = ")
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write(";\n")

    print(f"[OK] Injected 1080p/720p streams & trilingual timestamped actions into all {patched} Guild Kirin stages (7 unique Nov-Dec 2026 videos).")


if __name__ == "__main__":
    main()
