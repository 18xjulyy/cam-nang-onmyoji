# -*- coding: utf-8 -*-
"""
Injects untouched 1080p & 720p GitHub Release `video_streams`, trilingual `video_synopsis`,
and frame-accurate timestamped `video_subtitles` (100% original Shikigami & Onmyoji names,
0% song lyrics, 0% streamer banners, 100% pure single-language VI / EN / ZH) into
Wednesday (Oboroguruma: BV1MMrSBxEe5) and Thursday (Ultra Odokuro all 7 weekly buffs:
BV1XPkyziErJ, BV1yKyUzBEPk, BV1q3Wd61EHK, BV1Yksh6GEpU, BV1qeCjzKEmj, BV1SvmdzkEqL, BV1SjSxzcE19)
inside `public/data/hub_i18n.json` and `data/hub_i18n.json`.
"""
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB_HUB = os.path.join(ROOT, "public", "data", "hub_i18n.json")
DAT_HUB = os.path.join(ROOT, "data", "hub_i18n.json")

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


WED_THU_THEATERS = {
    # =========================================================================
    # WEDNESDAY (T4) — OBOROGURUMA (Lung Xa)
    # =========================================================================
    "BV1MMrSBxEe5": {
        "synopsis": {
            "vi": "Đội hình 4500 điểm Lung Xa siêu nhàn có Kannazuki vào đội (dùng chung được cho cả Lung Xa, Thận Khí Lâu, Thổ Tri Thù, Hoang Khô Lâu): đặt Dấu Xanh cố định vào SP Kinnara, Seimei dán 1 lần Diệt rồi khóa Tinh, Izanami tốc <128 dưới Seimei. Xuyên suốt trận chỉ cần chấm Dấu Đỏ Bản Thể Lung Xa và chấm sang Ếch Thợ Sửa Xe khi Boss vào giai đoạn bảo trì!",
            "en": "Effortless 4500-pt Oboroguruma lineup featuring Kannazuki (reusable across Oboroguruma, Shinkirou, Tsuchigumo, and Odokuro): Green-Mark SP Kinnara, have Seimei cast Death once then lock Star, and keep Izanami <128 SPD behind Seimei. Simply Red-Mark Oboroguruma and switch the Red Mark onto the Repair Frogs during emergency maintenance!",
            "zh": "胧车早班车轻松4500满分神无月通用阵容（胧车/蜃气楼/土蜘蛛/荒骷髅通用）：全程绿标SP紧那罗，晴明先贴一次灭再锁星，那美配速卡在128晴明之后即可；实战全程红标BOSS，进入维修阶段改红标维修呱即可挂机拿满4500分！",
        },
        "subtitles": [
            cue(
                6,
                "Đội Hình Đa Dụng 4500 Điểm",
                "Universal 4500-Pt Lineup",
                "逢魔通用神无月版",
                "Đội hình Phùng Ma quốc dân phiên bản Kannazuki: dùng chung mượt mà cho Lung Xa, Thận Khí Lâu, Thổ Tri Thù và Hoang Khô Lâu, cuối video có mở chi tiết toàn bộ bảng Ngự Hồn.",
                "Universal Encounter preset powered by Kannazuki: works across Oboroguruma, Shinkirou, Tsuchigumo, and Odokuro, with full Soul panels shown at the end.",
                "神无月版逢魔通用冲分阵容：通吃胧车、蜃气楼、土蜘蛛与荒骷髅，片尾附完整御魂面板展示。",
            ),
            cue(
                16,
                "Pha 1 • Không Cần Canh Tốc",
                "Phase 1 • Zero Turn Holding",
                "P1 · 无需卡条直接打",
                "Vào trận Pha 1: đặt Dấu Xanh cố định vào SP Kinnara, chấm Dấu Đỏ vào Bản Thể Lung Xa — bật Tự Động hoàn toàn không cần canh giữ lượt phức tạp.",
                "Phase 1 opener: Green-Mark SP Kinnara and Red-Mark Oboroguruma — run Full Auto with zero manual turn-holding required.",
                "开局绿标SP紧那罗、红标胧车本体，无需复杂卡条直接开启自动。",
            ),
            cue(
                21,
                "Seimei & Tốc Độ Izanami",
                "Seimei & Izanami Speed",
                "晴明贴灭锁星与那美配速",
                "Seimei đầu trận dán 1 lần Phù Chú • Diệt rồi khóa Ngôn Linh • Tinh; Izanami chỉ cần làm tốc dưới 128 (chậm hơn Seimei) kèm chỉ số Chính Xác để gắn trừ giáp ổn định.",
                "Seimei casts Amulet: Death once then locks Spell: Star; simply build Izanami slower than 128-SPD Seimei with solid Effect HIT for reliable DEF shred.",
                "晴明开局先贴一次灭随后锁星；伊邪那美只需做超星以下（慢于128速晴明）并堆一定命中提高挂灭与破防稳定性。",
            ),
            cue(
                46,
                "Pha 2 • Đàn Ếch Tinh Anh",
                "Phase 2 • Elite Frog Wave",
                "P2 · 精英呱阶段挂机",
                "Lung Xa bay lên gọi đàn Ếch Tinh Anh: giữ nguyên chế độ Tự Động để SP Kinnara tự quét sạch tới khi kết thúc giai đoạn 2.",
                "Oboroguruma lifts off and summons Elite Frogs: stay on Full Auto as SP Kinnara sweeps right through Phase 2.",
                "进入P2精英呱阶段：保持全自动挂机即可一路平推至二阶段结束。",
            ),
            cue(
                72,
                "Chấm Đỏ Lại Bản Thể Boss",
                "Re-Mark Oboroguruma Body",
                "回落继续红标BOSS",
                "Đàn Ếch Tinh Anh bị hạ, Lung Xa đáp xuống sân: tiếp tục chấm Dấu Đỏ vào Bản Thể Lung Xa để ép máu xuống giai đoạn Bảo Trì.",
                "Elite Frogs defeated and Oboroguruma lands: place the Red Mark back onto Oboroguruma's main body.",
                "精英呱清完胧车下落：继续红标胧车本体压低血线。",
            ),
            cue(
                83,
                "Giai Đoạn Bảo Trì • Ếch Sửa Xe",
                "Repair Phase • Mechanic Frogs",
                "维修阶段 · 红标维修呱",
                "Khi Lung Xa vào trạng thái khẩn cấp gọi 2 Ếch Thợ Sửa Xe hai bên: chấm Dấu Đỏ vào Ếch Thợ Sửa Xe để diệt ngăn hồi máu (ở các chuyến xe nhanh thường Boss bốc hơi ngay trước khi bảo trì kịp kết thúc!).",
                "When Oboroguruma enters emergency repair and spawns 2 Mechanic Frogs: Red-Mark the Mechanic Frog (in fast lobbies the boss often melts before repairs even finish!).",
                "进入紧急维修阶段后红标两侧维修呱（早班快车节奏极快，往往维修还没结束BOSS就已经被直接秒了）。",
            ),
            cue(
                108,
                "Tổng Kết 01:39 • 4500 Điểm",
                "01:39 Clear • 4500 Points",
                "1分39秒4500满分结算",
                "Kết thúc chỉ trong 01:39 khi Ếch Sửa Xe còn chưa kịp gục — đạt hạng S và điểm tuyệt đối 4500!",
                "Cleared in just 01:39 before the Mechanic Frog even goes down — earning an effortless 4500 S-rank score!",
                "耗时仅1分39秒极速结束战斗，轻松斩获S级4500满分！",
            ),
            cue(
                118,
                "Seimei & SP Kinnara",
                "Seimei & SP Kinnara Souls",
                "晴明与SP紧那罗面板",
                "Seimei mang Tinh + Diệt (Khế Linh Tomb Guard 3 Tinh); SP Kinnara mang Cuồng Cốt + Thổ Tri Thù (Công / Công / STCM, 100% Chí Mạng, 241% STCM).",
                "Seimei equips Star + Death (3x Star Tomb Guard Bondling); SP Kinnara wears Kyokotsu + Tsuchigumo (ATK / ATK / CRIT DMG, 100% CRIT).",
                "晴明携带星+灭与镇墓兽契灵；SP紧那罗采用狂骨+土蜘蛛满暴输出面板。",
            ),
            cue(
                128,
                "SP Enmusubi & Kannazuki",
                "SP Enmusubi & Kannazuki Souls",
                "纺愿缘与神无月面板",
                "SP Enmusubi mang Di Niệm Hỏa hoặc Hỏa Linh (Tốc / Máu / STCM, 100% Chí Mạng, tốc >170, 287% STCM); Kannazuki mang Điếu Bình Hỏa hoặc Chiêu Tài Miêu (Tốc / Máu / Máu hoặc Thủ, tốc >175 nhanh nhất đội để đẩy thanh lửa).",
                "SP Enmusubi wears Wispzoa or Azure Basan (SPD / HP / CRIT DMG, 100% CRIT, >170 SPD); Kannazuki wears Dangler or Fortune Cat (SPD / HP / HP or DEF, fastest on team >175 SPD to advance the Orb bar).",
                "纺愿缘结神带遗念火或火灵（速生爆伤满暴>170速）；神无月带钓瓶火或招财猫（一速>175速生生/速生防额外推火条）。",
            ),
            cue(
                154,
                "Izanami & Fukengaku Đồ Phật",
                "Izanami & Nuribotoke Fukengaku",
                "伊邪那美与涂佛不见岳",
                "Izanami mang Nguyên Hưng Tự + Hoang Khô Lâu (tốc 127 dưới Seimei, Chính Xác +148%); Fukengaku mang Đồ Phật (thuần Phòng Thủ) vì toàn đội chỉ có duy nhất Fukengaku đánh thường để kích Đồ Phật!",
                "Izanami wears Gangoji + Odokuro (127 SPD behind Seimei, +148% Effect HIT); Fukengaku wears pure-DEF Nuribotoke since he is the only unit on the team who Basic Attacks to proc Nuribotoke!",
                "伊邪那美元兴寺+荒骷髅不超星堆高命中；不见岳极限防御带涂佛，因为全队只有他能普攻稳定触发涂佛增伤！",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [DOUHUN / ĐẤU HỒN]
    # =========================================================================
    "BV1XPkyziErJ": {
        "synopsis": {
            "vi": "Quy trình SP Enmusubi × Kuzunoha 4400–4500 điểm Cực Hoang Khô Lâu [Đấu Hồn]: BẮT BUỘC giữ tốc SP Enmusubi trong khoảng 179.5–179.9 (Công thấp nhất đội, mang Trân Châu + Thận Khí Lâu chỉ số Trị Liệu!) và tháo nội tại Điều Luật Nhuận Tâm của Fujiwara. Chu kỳ chiêu Boss thường: Độc Vụ → Song Đao → Đánh Thường → Hoa Hải Đột Thích → Đánh Thường; ở lượt Độc Vụ trong pha Thật Giả nhớ bấm Kuzunoha Chiêu 4 rồi Chiêu 2 kéo SP Enmusubi!",
            "en": "4400–4500-pt SP Enmusubi × Kuzunoha Ultra Odokuro [Fighting Soul] rotation: SP Enmusubi MUST be strictly 179.5–179.9 SPD (lowest team ATK, Pearl + Shinkirou Healing build!) and Fujiwara MUST unequip Harmonious Tuning. Boss skill cycle: Poison Mist → Dual Slash → Basic → Flower Spikes → Basic; on Poison Mist turns during True/False Soldiers, cast Kuzunoha Skill 4 then Skill 2 onto SP Enmusubi!",
            "zh": "极·荒骷髅【斗魂】缘葛4400～4500流程：大缘速度必须严格卡在179.5～179.9（全队最低攻、珍珠蜃气楼满暴堆治疗），藤原务必摘掉调律润心被动！BOSS常规技能顺序为「毒雾→双刀→普攻→插地→普攻」；真假话阶段遇毒雾回合记得葛叶先4后2拉大缘防乱速！",
        },
        "subtitles": [
            cue(
                17,
                "Vòng 1 • Mở Màn Đấu Hồn",
                "Round 1 • Fighting Soul Opener",
                "第一轮 · 起手式",
                "Chu kỳ chiêu Hoang Khô Lâu: Độc Vụ → Song Đao → Đánh Thường → Cắm Đất → Đánh Thường. Vòng 1: Kannazuki (250–260 tốc) mở Chiêu 3 → Sakuya (205–209 tốc, 0% Kháng) mở Chiêu 3 → Fujiwara dùng Vịnh Thán Xảo Vận.",
                "Odokuro skill loop: Poison Mist → Dual Slash → Basic → Ground Spikes → Basic. Round 1: Kannazuki (250–260 SPD) Skill 3 → Sakuya (205–209 SPD, 0% RES) Skill 3 → Fujiwara casts Elegant Chant.",
                "荒骷髅技能循环为毒雾→双刀→普攻→插地→普攻。第一轮：神无月（250～260速）3技能→0抵抗咲耶（205～209速）3技能→藤原咏叹。",
            ),
            cue(
                26,
                "Vòng 2 • Độc Vụ & Đẩy Kuzunoha",
                "Round 2 • Poison Mist & Pulls",
                "第二轮 · 毒雾后拉葛叶",
                "Vòng 2 (sau Độc Vụ đầu): SP Enmusubi (179.5–179.9 tốc, Trân Châu + Thận Khí Lâu) kéo Kuzunoha → Kuzunoha mở đại chiêu → Kannazuki Chiêu 3 (Hỏa Linh không cần chọn mục tiêu) → Sasori mở Chiêu 3 phá giáp → Sakuya Chiêu 3 → SP Enmusubi Chiêu 3 lên Kuzunoha rồi chuyển SP Enmusubi sang Đánh Thường!",
                "Round 2 (after 1st Poison Mist): SP Enmusubi (179.5–179.9 SPD, Pearl + Shinkirou) pulls Kuzunoha → Kuzunoha casts Skill 3 → Kannazuki Skill 3 → Sasori Skill 3 DEF shred → Sakuya Skill 3 → SP Enmusubi buffs Kuzunoha then switches to Basic Attack!",
                "第二轮（毒雾后）：大缘拉葛叶开大→神无月3（火灵免标）→蝎女开大破防→咲耶3→大缘3给葛叶后切普攻！",
            ),
            cue(
                43,
                "Kuzunoha Kéo Fujiwara 2 Lần",
                "Kuzunoha Pulls Fujiwara Twice",
                "葛叶两次2技能拉藤原",
                "Fujiwara qua lượt → chuyển Kuzunoha về Kỹ Năng 2 kéo Fujiwara 2 lần liên tiếp → Kannazuki cấp Chiêu 3 lên Fujiwara.",
                "Fujiwara passes turn → switch Kuzunoha to Skill 2 and pull Fujiwara twice → Kannazuki casts Skill 3 on Fujiwara.",
                "藤原过回合后切葛叶二技能连续拉两次藤原→神无月三技能给藤原。",
            ),
            cue(
                59,
                "Vòng 3 • Song Đao & Soán Vị",
                "Round 3 • Dual Slash & Usurp",
                "第三轮 · 双刀与葛叶篡位",
                "Vòng 3: Boss chém Song Đao (khiên Trân Châu của SP Enmusubi đỡ gọn) → Fujiwara qua lượt → Sakuya Chiêu 3 → Kannazuki Chiêu 3 → SP Enmusubi đánh thường → Kuzunoha kích hoạt Soán Vị (Huyền Hóa)!",
                "Round 3: Boss casts heavy Dual Slash (absorbed by SP Enmusubi's Pearl shield) → Fujiwara acts → Sakuya Skill 3 → Kannazuki Skill 3 → SP Enmusubi Basic → Kuzunoha triggers Usurp!",
                "第三轮：BOSS双刀（珍珠护盾稳接）→藤原过回合→咲耶3→神无月3→大缘普攻→葛叶完成篡位！",
            ),
            cue(
                85,
                "Canh Cầm Nguyệt Trước Mốc 80% Máu",
                "Sync Moontune With 80% Adds",
                "卡琴月衔接80%小怪",
                "Bật Tự Động tới lượt Cầm Nguyệt Tề Minh của Fujiwara: nếu Boss chưa xuống 80% máu gọi quái thì tạm giữ lượt ở SP Enmusubi chờ Boss chạm 80% gọi lính rồi mới đi, để đại chiêu Kuzunoha ăn buff Cầm Nguyệt quét chết quái con!",
                "Run Auto until Fujiwara's Moontune turn: if the boss hasn't hit 80% HP yet, hold turn on SP Enmusubi until 80% adds spawn so Kuzunoha's Moontune-buffed ultimate wipes the side mobs!",
                "挂机至藤原琴月回合：若未出小怪则卡住大缘回合等BOSS到80%血召唤小怪再动，确保葛叶吃琴月大招秒清小怪！",
            ),
            cue(
                127,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Soldiers",
                "80%血真假话阶段",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: đọc lời thoại xác định đúng con nói thật để chấm mục tiêu hạ gục phá giáp hộ vệ.",
                "At 80% HP Odokuro summons 6 Skeleton Soldiers: identify the truth-telling soldier and focus-fire it down.",
                "80%血进入真假话阶段：辨别说真话的精英小骷髅集中火力击破。",
            ),
            cue(
                169,
                "Thao Tác 4-2 Né Độc Vụ",
                "4-2 Input on Poison Mist",
                "毒雾回合葛叶先4后2大缘",
                "Lưu ý quan trọng: ở lượt Boss phun Độc Vụ trong giai đoạn Thật Giả, ngay lượt đầu của Kuzunoha hãy chuyển Bấm Tay bấm Chiêu 4 rồi Chiêu 2 kéo SP Enmusubi (tránh đợi lượt 2 bị lỡ thanh tốc)!",
                "Critical Poison Mist rule: during True/False Soldiers, on Poison Mist turns have Kuzunoha immediately cast Skill 4 then Skill 2 onto SP Enmusubi on her 1st action so the move bar never desyncs!",
                "真假话阶段遇毒雾回合切忌等葛叶第二动：葛叶第一动直接先放4技能再2技能拉大缘防止乱轴！",
            ),
            cue(
                219,
                "Phá Hộ Vệ & Quét Đợt 30% Máu",
                "Guard Broken & 30% HP Wave",
                "破除护佑与30%血小怪",
                "Hạ xong hộ vệ lúc 03:39 và quét gọn đợt triệu hồi đồng thời ở mốc 30% máu lúc 04:04, đẩy tổng sát thương vượt 125.01M!",
                "Break the guard phase at 03:39 and sweep the simultaneous 30% HP add wave at 04:04, surging past 125.01M total damage!",
                "03:39击破护佑、04:04顺势横扫30%血双部下，总伤害冲上1.25亿+！",
            ),
            cue(
                287,
                "Bảng Ngự Sakuya & Fujiwara",
                "Sakuya & Fujiwara Setup",
                "咲耶与藤原配置展示",
                "Bảng ngự cuối video: Sakuya mang Đạo Hà Tuệ Tiễn + Thận Khí Lâu (tốc 207, 0% Kháng); Fujiwara mang Cầm Nguyệt + Vịnh Thán + Chư Luật (bắt buộc tháo Điều Luật Nhuận Tâm!) gắn Tomb Guard (ưu tiên 1 Cầm Nguyệt + 3 Vịnh Thán).",
                "End panels: Sakuya wears Prosperity Arrow + Shinkirou (207 SPD, 0% RES); Fujiwara equips Moontune + Elegant Chant + Rhythm Mastery (unequip Harmonious Tuning!) with a Tomb Guard Bondling.",
                "片尾展示：207速0抵抗稻荷穗箭蜃气楼咲耶，以及卸除调律润心的藤原道长（配镇墓兽契灵）。",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [KUANGFENG / CUỒNG PHONG]
    # =========================================================================
    "BV1yKyUzBEPk": {
        "synopsis": {
            "vi": "Trục tốc mới Sakuya × Sasori × SP Enmusubi × Kuzunoha đạt 116.42M Top 1 / 4500 điểm Cực Hoang Khô Lâu [Cuồng Phong] (dùng chung cho Đấu Hồn / Chú Thuật / Xảo Kình): đẩy Sasori Hỏa Linh lên 150–152 tốc đứng trước Fujiwara (142 tốc) và Sakuya lên 222–224 tốc (0% Kháng) dưới Kannazuki (238–240 tốc) để khớp gia tốc Cuồng Phong!",
            "en": "New speed axis for Ultra Odokuro [Gale] hitting 116.42M Rank 1 / 4500 pts (also works on Fighting Soul / Curse / Skillful): push Azure Basan Sasori to 150–152 SPD ahead of 142-SPD Fujiwara and Sakuya to 222–224 SPD (0% RES) behind 238–240 SPD Kannazuki!",
            "zh": "极·荒骷髅【狂风】葛叶新轴1.16亿第一4500分流程（斗魂/狂风/咒术/巧劲通用）：将火灵蝎女提至150～152速站藤原（142速）之前，0抵抗咲耶提至222～224速紧随238～240速神无月！",
        },
        "subtitles": [
            cue(
                9,
                "Pha 1 • Trục Tốc Mới Cuồng Phong",
                "Phase 1 • New Gale Speed Axis",
                "P1 · 狂风新轴开局",
                "Mở màn trục tốc Cuồng Phong: Kannazuki (238–240 tốc, Luân Nhập Đạo + Thận Khí Lâu) > Sakuya (222–224 tốc, Đạo Hà Tuệ Tiễn + Thận Khí Lâu, 0% Kháng) > SP Enmusubi (177–179 tốc, Trân Châu + Thận Khí Lâu) > Sasori (150–152 tốc, Hỏa Linh + Thận Khí Lâu) > Fujiwara (142) > Kuzunoha (117–131).",
                "Gale speed axis opener: Kannazuki (238–240, Soultaker + Shinkirou) > Sakuya (222–224, Prosperity Arrow + Shinkirou, 0% RES) > SP Enmusubi (177–179, Pearl + Shinkirou) > Sasori (150–152, Azure + Shinkirou) > Fujiwara (142) > Kuzunoha (117–131).",
                "狂风新轴配速：神无月（238～240）> 0抵抗咲耶（222～224）> 珍珠大缘（177～179）> 火灵蝎女（150～152）> 藤原（142）> 葛叶（117～131）。",
            ),
            cue(
                25,
                "Sasori Phá Giáp & Khiên Trân Châu",
                "Early DEF Shred & Pearl Shield",
                "蝎女前置破防与珍珠盾",
                "Sasori hành động trước Fujiwara thả Chiêu 3 gắn nọc độc trừ giáp sớm; SP Enmusubi bọc khiên Trân Châu dày đỡ trọn cú chém Song Đao của Boss lúc 00:42.",
                "Sasori acts ahead of Fujiwara to plant her DEF-shredding venom early while SP Enmusubi's Pearl shield absorbs the boss's Dual Slash at 00:42.",
                "150+速蝎女前置挂毒破防，大缘高治疗珍珠盾稳稳抗住00:42荒骷髅双刀。",
            ),
            cue(
                59,
                "Kuzunoha Soán Vị Fujiwara",
                "Kuzunoha Usurps Fujiwara",
                "葛叶顺滑篡位",
                "Kuzunoha kéo Fujiwara tích tầng và kích hoạt Soán Vị (Huyền Hóa) mượt mà theo nhịp gia tốc của từ tố Cuồng Phong.",
                "Kuzunoha pulls Fujiwara to build stacks and triggers Usurp cleanly in sync with Gale's turn acceleration.",
                "葛叶拉条叠层并在00:59顺滑完成篡位。",
            ),
            cue(
                84,
                "Dọn Bộ Hạ Đầu Tiên",
                "Sweep 1st Minion Wave",
                "琴月清首波部下",
                "Đợt bộ hạ đầu tiên xuất hiện: Kuzunoha ăn buff Cầm Nguyệt Tề Minh quét sạch sân và dồn độc Thổ Tri Thù lên Bản Thể Boss.",
                "First minion wave spawns: Moontune-buffed Kuzunoha clears the adds and stacks Tsuchigumo poison onto Odokuro.",
                "首波部下登场：葛叶吃满琴月增益群攻清场并引爆土蜘蛛。",
            ),
            cue(
                126,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Phase",
                "80%血真假话点杀",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: đọc hội thoại chọn đúng lính nói thật để dồn sát thương phá khiên hộ vệ.",
                "80% HP True/False Soldiers: identify the truth-telling soldier and focus-fire it to break Odokuro's protection.",
                "80%血真假话阶段：锁定说真话的小骷髅集中点杀。",
            ),
            cue(
                175,
                "Điều Tiết Nhịp Trước Độc Vụ",
                "Poison Mist Turn Control",
                "毒雾回合手动防乱轴",
                "Trước nhịp Độc Vụ trong giai đoạn Thật Giả (02:55–03:20): chuyển Bấm Tay cho Kuzunoha dùng Chiêu 2 kéo SP Enmusubi để giữ chuẩn thứ tự hành động.",
                "Ahead of Poison Mist during True/False Soldiers (02:55–03:20): briefly toggle Manual so Kuzunoha pulls SP Enmusubi with Skill 2 to preserve turn order.",
                "真假话阶段遇毒雾前（02:55～03:20）短暂切手动让葛叶拉大缘稳住行动条。",
            ),
            cue(
                217,
                "Phá Hộ Vệ & Quét Đợt 30% Máu",
                "Break Guard & 30% HP Wave",
                "破护佑与30%血双部下",
                "Phá xong hộ vệ lúc 03:36 và tự động quét đồng loạt 2 bộ hạ ở mốc 30% máu lúc 04:01.",
                "Guard broken at 03:36, followed by an automated simultaneous sweep of the 30% HP duo adds at 04:01.",
                "03:36击破护佑，04:01全自动同时击杀30%血双部下。",
            ),
            cue(
                267,
                "Tổng Kết 116.42M Top 1 & Bảng Ngự",
                "116.42M Rank 1 & Kuzunoha Stats",
                "1.164亿登顶与葛叶面板",
                "Cán đích sau 04:20 với 116.42M sát thương — đứng Top 1 bỏ xa hạng 2 gần 12M với 4500 điểm hạng S (04:43 mở bảng Ngự Hồn Kuzunoha Ẩn Niệm + Thổ Tri Thù tốc 120, 100% CM, 287% STCM).",
                "Cleared in 04:20 at 116.42M damage — Rank 1 by nearly 12M with 4500 S-rank points (04:43 shows Kuzunoha's 120-SPD, 287%-CDMG Possessor + Tsuchigumo panel).",
                "4分20秒砍下1亿1642万断层第一4500满分（04:43展示120速287%爆伤隐土葛叶面板）。",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [ZHOUSHU / CHÚ THUẬT]
    # =========================================================================
    "BV1q3Wd61EHK": {
        "synopsis": {
            "vi": "Quy trình 138.81M Top 1 / 4500 điểm Cực Hoang Khô Lâu [Chú Thuật] (dùng chung cho Cuồng Phong / Đấu Hồn / Xảo Kình): BẮT BUỘC tháo bỏ nội tại Điều Luật Nhuận Tâm của Fujiwara và nâng tốc Sakuya lên 234.5–237.5 (0% Kháng) dưới Kannazuki (238–240 tốc) để thanh hành động của Kuzunoha (121.8–123 tốc) khớp khít 100% với nhịp Độc Vụ của bậc Chú Thuật!",
            "en": "138.81M Rank-1 / 4500-pt Ultra Odokuro [Curse Spell] guide (universal across Gale / Fighting Soul / Skillful): MUST unequip Fujiwara's Harmonious Tuning passive and raise Sakuya to 234.5–237.5 SPD (0% RES) behind 238–240 SPD Kannazuki so 121.8–123 SPD Kuzunoha aligns seamlessly with Curse's Poison Mist timing!",
            "zh": "极·荒骷髅【咒术】1.388亿断层第一4500分流程（咒术/狂风/斗魂/巧劲通用）：务必卸下藤原道长「调律润心」被动，并将0抵抗咲耶提至234.5～237.5速紧随238～240速神无月，让121.8～123速葛叶完美契合毒雾轴！",
        },
        "subtitles": [
            cue(
                10,
                "Pha 1 • Mở Màn Trục Sakuya 235 Tốc",
                "Phase 1 • 235-SPD Sakuya Axis",
                "P1 · 卸载调律235速咲耶开局",
                "Mở màn trục tốc Chú Thuật (Fujiwara đã tháo nội tại Điều Luật Nhuận Tâm): Kannazuki (238–240 tốc) > Sakuya (234.5–237.5 tốc, 0% Kháng) > SP Enmusubi (180–185 tốc, Trân Châu + Thận Khí Lâu) > Sasori (150–152 tốc, Hỏa Linh + Thận Khí Lâu) > Fujiwara (142) > Kuzunoha (121.8–123).",
                "Curse opener (with Fujiwara's Harmonious Tuning passive unequipped): Kannazuki (238–240) > Sakuya (234.5–237.5, 0% RES) > SP Enmusubi (180–185, Pearl + Shinkirou) > Sasori (150–152, Azure + Shinkirou) > Fujiwara (142) > Kuzunoha (121.8–123).",
                "卸载调律被动开局配速：神无月（238～240）> 0抵抗咲耶（234.5～237.5）> 珍珠大缘（180～185）> 火灵蝎女（150～152）> 藤原（142）> 葛叶（121.8～123）。",
            ),
            cue(
                30,
                "Sasori Phá Giáp & Chống Song Đao",
                "DEF Shred & Dual-Slash Shield",
                "蝎女破防与珍珠护盾",
                "Sasori gắn độc trừ giáp sớm trước lượt Fujiwara; khiên Trân Châu của SP Enmusubi bảo vệ toàn đội qua cú chém Song Đao mà vẫn giữ mức máu đẹp kích sát thương Khế Linh Tomb Guard.",
                "Sasori plants DEF-shredding venom ahead of Fujiwara while SP Enmusubi's Pearl shield cushions Dual Slash cleanly.",
                "蝎女前置挂毒破防，大缘珍珠护盾稳接双刀并维持镇墓兽增伤收益。",
            ),
            cue(
                60,
                "Kuzunoha Soán Vị Khớp Chuẩn Độc Vụ",
                "Usurp Synced With Poison Mist",
                "葛叶篡位完美契合毒雾",
                "Nhờ gỡ bỏ nội tại hồi máu/kéo tốc Điều Luật của Fujiwara, Kuzunoha hoàn tất Soán Vị lúc 01:00 và xoay vòng hành động khớp khít với chu kỳ Độc Vụ ở bậc Chú Thuật.",
                "With Fujiwara's healing/pull passive removed, Kuzunoha completes Usurp at 01:00 and stays locked in rhythm across Curse's Poison Mist cycles.",
                "卸除调律被动后，葛叶于01:00完成篡位，行动条与咒术词条毒雾节奏严丝合缝。",
            ),
            cue(
                90,
                "Dọn Bộ Hạ Đầu Tiên",
                "Clear 1st Minion Wave",
                "琴月清场首波部下",
                "Đợt bộ hạ đầu tiên xuất hiện: Kuzunoha hưởng Cầm Nguyệt Tề Minh quét gọn quái con và dồn sát thương nổ Thổ Tri Thù lên 40M+ trước mốc 80% máu.",
                "First minion wave arrives: Moontune-buffed Kuzunoha wipes the adds and pushes damage past 40M+ heading into 80% HP.",
                "01:30首波部下入场，葛叶吃满琴月增益横扫小怪将伤害推至4000万+。",
            ),
            cue(
                140,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Soldiers",
                "80%血真假话阶段",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: chấm mục tiêu vào lính nói thật để dồn sát thương; canh trước nhịp Độc Vụ lúc 03:38–03:48 chuyển Bấm Tay điều tiết lượt Kuzunoha.",
                "80% HP True/False Soldiers: focus-fire the truth-telling soldier and briefly toggle Manual around 03:38–03:48 ahead of Poison Mist to keep turn order tight.",
                "02:19进入80%血真假话阶段锁定真怪输出，并在03:38～03:48毒雾前手动微调葛叶拉条。",
            ),
            cue(
                239,
                "Phá Hộ Vệ & Quét Đợt 30% Máu",
                "Guard Broken & 30% HP Wave",
                "破除护佑与30%血双怪",
                "Hạ gục lính hộ vệ lúc 03:58 và quét sạch đợt bộ hạ đồng thời ở mốc 30% máu lúc 04:28, bứt tốc sát thương lên 138M+!",
                "Break the guard phase at 03:58 and wipe the 30% HP duo adds at 04:28, surging past 138M+ damage!",
                "03:58击破护佑、04:28秒清30%血双部下，伤害一路飙破1.38亿！",
            ),
            cue(
                318,
                "Tổng Kết 138.81M Top 1 & Kỹ Năng Fujiwara",
                "138.81M Rank 1 & Fujiwara Panel",
                "1.388亿第一与藤原技能页",
                "Kết thúc đạt 138.81M sát thương — độc chiếm Top 1 bỏ xa hạng 2 hơn 22M với 4500 điểm hạng S (05:37 mở trực tiếp trang Kỹ Năng Fujiwara xác nhận tháo bỏ ô nội tại giữa Điều Luật Nhuận Tâm!).",
                "Finishes at 138.81M damage — Rank 1 by over 22M with 4500 S-rank points (05:37 shows Fujiwara's skill screen confirming the middle passive Harmonious Tuning is unequipped!).",
                "狂砍1亿3881万领先第二名逾2200万斩获4500满分（05:37直接展示藤原技能页确认卸下中间被动调律润心！）。",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [MENGHUO / MẠNH HỎA]
    # =========================================================================
    "BV1Yksh6GEpU": {
        "synopsis": {
            "vi": "Quy trình SP Enmusubi × Kuzunoha Cuồng Thổ đạt Top 1 / 4500 điểm Cực Hoang Khô Lâu [Mạnh Hỏa]: Kannazuki (245–255 tốc, Hỏa Linh + Thận Khí Lâu) đi cùng Sasori (108–115 tốc, Di Niệm Hỏa + Thận Khí Lâu) giữ đầy lửa để Kuzunoha (Cuồng Cốt + Thổ Tri Thù) ăn trọn thưởng sát thương Mạnh Hỏa. Mẹo nhớ Độc Vụ ở Mạnh Hỏa: ngay sau đòn Đánh Thường của Boss thì 2 lượt kế tiếp chắc chắn là Độc Vụ!",
            "en": "Rank-1 / 4500-pt SP Enmusubi × Kyokotsu Kuzunoha guide for Ultra Odokuro [Strong Fire]: Azure+Shinkirou Kannazuki (245–255 SPD) and Wispzoa+Shinkirou Sasori (108–115 SPD) sustain full Orbs so Kyokotsu+Tsuchigumo Kuzunoha double-dips Strong Fire's bonus. Easy Strong Fire tell: 2 turns after Odokuro's vertical Basic Attack is ALWAYS Poison Mist!",
            "zh": "极·荒骷髅【猛火】缘葛狂土早班车第一4500分流程：火灵神无月（245～255速）配遗念火蝎女（108～115速）稳住高耗火，让狂土葛叶吃满猛火与狂骨双增伤。猛火记轴口诀：BOSS普攻（竖劈）后的下下轮必定是毒雾！",
        },
        "subtitles": [
            cue(
                8,
                "Pha 1 • Mở Màn Mạnh Hỏa",
                "Phase 1 • Strong Fire Opener",
                "P1 · 猛火控火开局",
                "Vào trận Mạnh Hỏa: Kannazuki (245–255 tốc, Hỏa Linh + Thận Khí Lâu) + Sakuya (205–212 tốc, Đạo Hà Tuệ Tiễn + Thận Khí Lâu, 0% Kháng) + SP Enmusubi (179.5–181 tốc, Trân Châu + Thận Khí Lâu) + Fujiwara (142) + Kuzunoha (121–123, Cuồng Cốt + Thổ Tri Thù) + Sasori (108–115, Di Niệm Hỏa + Thận Khí Lâu).",
                "Strong Fire opener: Kannazuki (245–255, Azure + Shinkirou) + Sakuya (205–212, Prosperity Arrow + Shinkirou, 0% RES) + SP Enmusubi (179.5–181, Pearl + Shinkirou) + Fujiwara (142) + Kuzunoha (121–123, Kyokotsu + Tsuchigumo) + Sasori (108–115, Wispzoa + Shinkirou).",
                "猛火开局：火蜃神无月（245～255）> 稻荷蜃咲耶（205～212）> 珍珠蜃大缘（179.5～181）> 藤原（142）> 狂土葛叶（121～123）> 遗念火蜃蝎女（108～115）。",
            ),
            cue(
                29,
                "Tích Tầng & Nhớ Nhịp Độc Vụ",
                "Stacking & Poison Mist Tell",
                "叠层与猛火毒雾口诀",
                "SP Enmusubi kéo Kuzunoha mở đại chiêu rồi Kuzunoha kéo Fujiwara tích tầng. Mẹo nhớ Độc Vụ cực dễ ở bậc Mạnh Hỏa: hễ thấy Hoang Khô Lâu dùng Đánh Thường (vung kiếm chém dọc) thì 2 lượt kế tiếp của Boss chắc chắn là Độc Vụ!",
                "SP Enmusubi pulls Kuzunoha for Skill 3, then Kuzunoha pulls Fujiwara. Easy Strong Fire tell: whenever Odokuro uses Basic Attack (vertical overhead chop), the boss's turn after next is guaranteed to be Poison Mist!",
                "大缘拉葛叶开大后切2拉藤原。猛火记轴口诀：只要看到荒骷髅打出竖劈普攻，它的下下轮行动必定是毒雾！",
            ),
            cue(
                65,
                "Kuzunoha Soán Vị Fujiwara",
                "Kuzunoha Usurps Fujiwara",
                "葛叶完成篡位",
                "Kuzunoha kích hoạt Soán Vị (Huyền Hóa) thế chỗ Fujiwara lúc 01:04, hưởng trọn nhân sát thương kép từ Cuồng Cốt đầy lửa và từ tố Mạnh Hỏa.",
                "Kuzunoha triggers Usurp onto Fujiwara at 01:04, double-dipping full-Orb Kyokotsu and Strong Fire multipliers.",
                "01:04葛叶完成篡位，开始享受满火狂骨与猛火词缀双乘区爆发。",
            ),
            cue(
                86,
                "Dọn Bộ Hạ Đầu Tiên",
                "Clear 1st Minion Wave",
                "秒清首波部下",
                "Đợt bộ hạ đầu tiên xuất hiện: đại chiêu của Kuzunoha ăn buff Cầm Nguyệt Tề Minh quét sạch sân trong nháy mắt.",
                "First minion wave arrives: Kuzunoha's Moontune-boosted AoE sweeps the adds immediately.",
                "01:26首波部下出场，葛叶吃琴月增益瞬间清场。",
            ),
            cue(
                115,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Phase",
                "80%血真假话点杀",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: đọc hội thoại chọn đúng lính nói thật để dồn hỏa lực; trước nhịp Độc Vụ lúc 03:05–03:12 điều tiết kỹ năng Kuzunoha giữ chuẩn thanh tốc.",
                "80% HP True/False Soldiers: focus-fire the truth-telling soldier and control Kuzunoha's pull at 03:05–03:12 right before Poison Mist.",
                "01:54进入80%血真假话阶段锁定真怪，03:05～03:12毒雾前微调技能防乱速。",
            ),
            cue(
                200,
                "Phá Hộ Vệ & Quét Đợt 30% Máu",
                "Guard Broken & 30% HP Wave",
                "破护佑与30%血双怪",
                "Hạ xong hộ vệ lúc 03:12 và tự động dọn đồng loạt 2 bộ hạ ở mốc 30% máu lúc 03:41.",
                "Break the guard phase at 03:12 and sweep both 30% HP adds simultaneously on Auto at 03:41.",
                "03:12击破护佑，03:41全自动同时秒掉30%血双部下。",
            ),
            cue(
                250,
                "Tổng Kết 04:03 Top 1 • 4500 Điểm",
                "04:03 Rank 1 • 4500 Points",
                "4分03秒第一4500满分",
                "Cán đích trên chuyến xe sớm 04:03 với 94.77M sát thương — đứng Top 1 toàn phòng và đạt trọn 4500 điểm hạng S!",
                "Wraps up an early fast lobby in 04:03 with 94.77M damage — claiming Rank 1 and a full 4500 S-rank score!",
                "早班快车4分03秒砍下9477.7万夺得第一名4500满分！",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [JIXING / TẬT HÀNH]
    # =========================================================================
    "BV1qeCjzKEmj": {
        "synopsis": {
            "vi": "Đội hình bán treo máy siêu dễ riêng cho từ tố [Tật Hành] (101.48M Top 1 • 03:15 • 4500 điểm): dùng Sasori 2★ (Hỏa Linh, 190–193 tốc) gắn độc trừ giáp đầu trận rồi tự hiến tế, giúp Kuzunoha mở Ảo Hóa bảo vệ TOÀN BỘ đồng đội còn lại trên sân (đi kèm Sakuya Phụng Hải Đồ + Inaba Kaguya Du Xích Tử nên bất tử, không bao giờ sợ chết lẻ như đội SP Enmusubi)!",
            "en": "Ultra-easy semi-auto [Swift] team (101.48M Rank 1 • 03:15 • 4500 pts): runs a 2★ Azure Basan Sasori (190–193 SPD) who plants permanent DEF-shredding venom then sacrifices herself early, letting Kuzunoha's Illusion cloak ALL remaining allies (paired with Fenghaitu Sakuya + Abura-akago Inaba Kaguya for zero death risk)!",
            "zh": "极·荒骷髅【疾行】超简单半挂机1.01亿第一4500分流程：采用二星火灵献祭蝎女（190～193速）开局挂毒后自动退场，让葛叶幻化庇护全场所有队友（配合奉海图咲耶+油赤子因幡全程零减员风险，解放双手）！",
        },
        "subtitles": [
            cue(
                7,
                "Pha 1 • Đội Hình Hiến Tế Bọ Cạp 2★",
                "Phase 1 • 2★ Sasori Sacrifice Setup",
                "P1 · 二星献祭蝎女开局",
                "Trục tốc bán treo máy Tật Hành: Kannazuki (195–197.7 tốc, Đạo Hà Tuệ Tiễn + Thận Khí Lâu) > Sakuya (190–193, Phụng Hải Đồ + Thận Khí Lâu) & Sasori 2★ (190–193, Hỏa Linh) > Fujiwara (142, Lunar Lepus 3 Cầm Nguyệt) & Kuzunoha (135–145) > Inaba Kaguya (<120 tốc, Du Xích Tử + Thận Khí Lâu, khóa Chiêu 2).",
                "Semi-auto Swift speed axis: Kannazuki (195–197.7, Prosperity Arrow + Shinkirou) > Sakuya (190–193, Fenghaitu + Shinkirou) & 2★ Sasori (190–193, Azure) > Fujiwara (142, 3x Moontune Lunar Lepus) & Kuzunoha (135–145) > Inaba Kaguya (<120, Abura-akago + Shinkirou, lock Skill 2).",
                "疾行半挂机配速：稻荷蜃神无月（195～197.7）> 奉海图蜃咲耶与二星火灵蝎女（190～193）> 藤原（142月魔兔）与葛叶（135～145）> 底速油赤子蜃因幡（锁2）。",
            ),
            cue(
                20,
                "Sasori 2★ Gắn Độc & Tự Rời Sân",
                "2★ Sasori Venom & Exit",
                "二星蝎女挂毒退场",
                "Sasori 2★ thả Kỹ Năng 3 gắn độc trừ giáp vĩnh viễn lên Hoang Khô Lâu rồi tự hiến tế dưới đòn đánh của Boss lúc 00:26, để lại đúng 5 đồng đội trên sân!",
                "2★ Sasori casts Skill 3 to apply permanent DEF-shredding venom onto Odokuro, then exits at 00:26 under boss AoE — leaving 5 allies on field!",
                "二星蝎女放完大招挂好破防毒伤后于00:26顺势退场，场上恰好保留5名核心成员！",
            ),
            cue(
                51,
                "Kuzunoha Ảo Hóa Toàn Đội • Bất Tử",
                "Full-Team Illusion • Zero Death Risk",
                "葛叶全员幻化零减员",
                "Nhờ Sasori 2★ đã nhường chỗ, Kuzunoha mở Ảo Hóa bao phủ bảo vệ TOÀN BỘ đồng đội trên sân — kết hợp giảm sát thương từ Phụng Hải Đồ của Sakuya giúp treo máy cực kỳ an toàn!",
                "With 2★ Sasori gone, Kuzunoha's Illusion cloaks EVERY remaining ally on field — combined with Sakuya's Fenghaitu mitigation, nobody can get sniped!",
                "00:51葛叶开启幻化覆盖保护全场队友，搭配奉海图减伤彻底告别减员翻车！",
            ),
            cue(
                83,
                "Treo Máy Tự Động Dọn Bộ Hạ",
                "Full Auto Minion Sweep",
                "半挂机横扫首波部下",
                "Đặt Dấu Xanh vào Kuzunoha và bật Tự Động hoàn toàn: Kuzunoha quét bay đợt bộ hạ đầu tiên lúc 01:22 và dồn độc Thổ Tri Thù lên Boss.",
                "Keep Green Mark on Kuzunoha on Full Auto: Kuzunoha wipes the 1st minion wave at 01:22 and stacks Tsuchigumo poison effortlessly.",
                "绿标葛叶全程自动输出，01:22轻松秒清首波部下。",
            ),
            cue(
                108,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Soldiers",
                "80%血标记真话小怪",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: chỉ cần đọc lời thoại chấm Dấu Đỏ vào đúng lính nói thật (tạm chỉnh nhịp nhẹ lúc 02:32 trước Độc Vụ) để phá hộ vệ lúc 02:44.",
                "80% HP True/False Soldiers: simply Red-Mark the truth-telling soldier to break Odokuro's guard cleanly by 02:44.",
                "01:48进入80%血真假话阶段，红标真话小骷髅并于02:44击破护佑。",
            ),
            cue(
                184,
                "Đợt Quái 30% Máu & Nước Rút",
                "30% HP Wave & Final Sprint",
                "30%血双怪与收尾冲刺",
                "Mốc 30% máu (03:03): sát thương diện rộng của Kuzunoha tự động dọn đồng thời cả 2 bộ hạ và rút cạn cây máu cuối của Boss.",
                "30% HP wave (03:03): Kuzunoha's AoE automatically clears both adds together and finishes off Odokuro.",
                "03:03自动平推30%血双部下并完成收尾爆发。",
            ),
            cue(
                203,
                "Tổng Kết 03:15 Top 1 • 4500 Điểm",
                "03:15 Rank 1 • 4500 Points",
                "3分15秒1.01亿断层第一",
                "Kết thúc siêu tốc trong 03:15 với 101.48M sát thương — độc chiếm Top 1 bỏ xa hạng 2 gần 17M với 4500 điểm hạng S (03:35 mở bảng Ngự Hồn Kannazuki Đạo Hà Tuệ Tiễn + Thận Khí Lâu tốc 197, Kháng 168%).",
                "Blistering 03:15 finish with 101.48M damage — Rank 1 by nearly 17M with 4500 S-rank points (03:35 shows 197-SPD, 168%-RES Prosperity Arrow + Shinkirou Kannazuki).",
                "仅耗时3分15秒砍下1亿0148万领先第二名近1700万拿满4500分（03:35展示197速高抗稻荷蜃神无月面板）。",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [QIAOJIN / XẢO KÌNH]
    # =========================================================================
    "BV1SvmdzkEqL": {
        "synopsis": {
            "vi": "Quy trình Himiko thay SP Enmusubi đạt kỷ lục 162.30M Top 1 / 4500 điểm Cực Hoang Khô Lâu [Xảo Kình] (dùng chung được cho cả Đấu Hồn / Chú Thuật / Cuồng Phong): BẮT BUỘC giữ Himiko (218.5–218.8 tốc, Điếu Bình Hỏa + Thận Khí Lâu) có Tấn Công thấp nhất đội! Mẹo né Độc Vụ: ngay sau chuỗi chiêu Hoa Hải Đột Thích → Đánh Thường của Boss thì lượt kế là Độc Vụ, hãy cho Kuzunoha dùng Chiêu 2 kéo Himiko!",
            "en": "Record-breaking 162.30M Rank-1 / 4500-pt Himiko × Kuzunoha Ultra Odokuro [Skillful] guide (reusable on Fighting Soul / Curse / Gale): Himiko (218.5–218.8 SPD, Dangler + Shinkirou) MUST hold the team's lowest ATK! Poison Mist dodge rule: right after Odokuro casts Flower Spikes → Basic Attack, the next boss turn is Poison Mist — have Kuzunoha cast Skill 2 on Himiko!",
            "zh": "极·荒骷髅【巧劲】卑葛王朝1.623亿第一4500分流程（巧劲/斗魂/咒术/狂风通用）：卑弥呼（218.5～218.8速钓瓶火+蜃气楼）必须全队最低攻！防毒雾口诀：BOSS放完「花海突刺→普攻」后下一动必为毒雾，此时让葛叶用2技能拉卑弥呼防乱轴！",
        },
        "subtitles": [
            cue(
                8,
                "Pha 1 • Mở Màn Himiko × Kuzunoha",
                "Phase 1 • Himiko × Kuzunoha Opener",
                "P1 · 卑葛新体系开局",
                "Trục tốc Xảo Kình: Himiko (218.5–218.8 tốc, Điếu Bình Hỏa + Thận Khí Lâu, Công thấp nhất đội!) > Sakuya (199.6–202.8, Hỏa Linh + Thận Khí Lâu, 0% Kháng) > Kannazuki (195–199.5, Luân Nhập Đạo + Thận Khí Lâu) > Sasori (190–195, Du Xích Tử + Thận Khí Lâu) > Fujiwara (142, Soul Edge) > Kuzunoha (122.5–128, Ẩn Niệm + Thổ Tri Thù).",
                "Skillful speed axis: Himiko (218.5–218.8, Dangler + Shinkirou, lowest team ATK!) > Sakuya (199.6–202.8, Azure + Shinkirou, 0% RES) > Kannazuki (195–199.5, Soultaker + Shinkirou) > Sasori (190–195, Abura-akago + Shinkirou) > Fujiwara (142, Soul Edge) > Kuzunoha (122.5–128, Possessor + Tsuchigumo).",
                "卑葛配速：最低攻钓瓶火蜃卑弥呼（218.5～218.8）> 0抵抗火蜃咲耶（199.6～202.8）> 轮蜃神无月（195～199.5）> 油蜃蝎女（190～195）> 藤原（142薙魂）> 隐土葛叶（122.5～128）。",
            ),
            cue(
                24,
                "Kéo Tầng Fujiwara & Ảo Hóa Toàn Đội",
                "Pull Fujiwara & Full-Team Illusion",
                "拉藤原叠层与全员幻化",
                "Đầu trận Himiko dùng Chiêu 2 kéo Kuzunoha → đặt Dấu Xanh vào Fujiwara để Kuzunoha & Sakuya kéo Fujiwara tích tầng → Himiko kéo Kannazuki 1 nhịp rồi quay lại kéo Kuzunoha mở Ảo Hóa bảo vệ toàn đội!",
                "Turn-1 Himiko pulls Kuzunoha → Green-Mark Fujiwara so Kuzunoha & Sakuya pull Fujiwara → Himiko pulls Kannazuki once, then pulls Kuzunoha to activate full-team Illusion!",
                "开局卑弥呼2拉葛叶→绿标藤原让葛叶与咲耶拉条叠层→卑弥呼拉一次神无月后转拉葛叶开启全员幻化！",
            ),
            cue(
                64,
                "Bứt Tốc Sát Thương Với Himiko",
                "High-Frequency Himiko Pulls",
                "卑弥呼高频拉条爆发",
                "Sasori gắn đầy độc trừ giáp + Du Xích Tử lên Boss; Himiko liên tục kéo Kuzunoha xả hồ hỏa giúp sát thương vọt qua 56M ngay trước mốc 80% máu!",
                "With Sasori's DEF shred + Abura-akago active, Himiko chain-pulls Kuzunoha past 56M damage even before the 80% HP phase!",
                "蝎女挂满破防与油赤子易伤后，卑弥呼高频拉条葛叶在进80%血前便轰出5600万+高伤！",
            ),
            cue(
                120,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Soldiers",
                "80%血真假话集火",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: xác định đúng lính nói thật để chấm Dấu Đỏ tập trung hỏa lực.",
                "80% HP True/False Soldiers: spot the truth-telling soldier and Red-Mark it for focused burst.",
                "01:59进入80%血真假话阶段，红标真话小怪集中输出。",
            ),
            cue(
                167,
                "Mẹo Kéo Himiko Né Độc Vụ",
                "Pull Himiko Before Poison Mist",
                "花海普攻后拉卑防毒雾",
                "Quy tắc né Độc Vụ chuẩn xác: ngay sau khi Hoang Khô Lâu dùng *Hoa Hải Đột Thích → Đánh Thường* thì nhịp kế là Độc Vụ — chuyển Bấm Tay cho Kuzunoha dùng Chiêu 2 kéo Himiko (02:46–03:02) để giữ nguyên trục tốc!",
                "Poison Mist dodge rule: right after Odokuro casts *Flower Spikes → Basic Attack*, its next turn is Poison Mist — have Kuzunoha cast Skill 2 on Himiko (02:46–03:02) to keep your move bar clean!",
                "防毒雾铁律：荒骷髅打出「花海突刺→普攻」后下一动必放毒雾，于02:46～03:02切手动让葛叶2技能拉卑弥呼稳住行动轴！",
            ),
            cue(
                198,
                "Phá Hộ Vệ & Quét Đợt 30% Máu",
                "Guard Broken & 30% HP Wave",
                "破护佑与30%血双部下",
                "Hạ xong lính hộ vệ lúc 03:18 và tự động quét đồng loạt 2 bộ hạ ở mốc 30% máu lúc 03:42, nổ đủ 3 ấn Thổ Tri Thù mỗi chu kỳ vọt lên 162M+!",
                "Break guard at 03:18 and sweep the 30% HP duo adds at 03:42, popping 3x Tsuchigumo marks per cycle past 162M+!",
                "03:18击破护佑、03:42横扫30%血双部下，稳定三土爆发冲破1.62亿！",
            ),
            cue(
                254,
                "Tổng Kết 162.30M Top 1 & Bảng Ngự",
                "162.30M Rank 1 & Kuzunoha Stats",
                "1.623亿第一与葛叶面板",
                "Kết thúc sau 04:05 đạt 162.30M sát thương — giành Top 1 và 4500 điểm hạng S (04:29 mở bảng chỉ số Kuzunoha Ẩn Niệm + Thổ Tri Thù tốc 123, 100% CM, 276% STCM).",
                "Cleared in 04:05 with 162.30M damage — Rank 1 and 4500 S-rank points (04:29 shows Kuzunoha's 123-SPD, 276%-CDMG Possessor + Tsuchigumo panel).",
                "4分05秒狂砍1亿6230万夺得第一名4500满分（04:29展示123速276%爆伤隐土葛叶面板）。",
            ),
        ],
    },
    # =========================================================================
    # THURSDAY (T5) — ULTRA ODOKURO [YISUI / DỄ VỠ]
    # =========================================================================
    "BV1SjSxzcE19": {
        "synopsis": {
            "vi": "Quy trình Himiko ~250 tốc × Kuzunoha Ẩn Hoang × Shokurei chuyên trị từ tố [Dễ Vỡ] (141.52M Top 1 • 03:59 • 4500 điểm): do Dễ Vỡ miễn nhiễm hoàn toàn sát thương gián tiếp (Thổ Tri Thù & độc Sasori vô tác dụng!), đội hình bỏ Sasori thay bằng Shokurei (Đồ Phật + Đạo Hà Tuệ Tiễn) và đổi Kuzunoha sang mang Ẩn Niệm + Hoang Khô Lâu!",
            "en": "~250-SPD Himiko × Possessor-Odokuro Kuzunoha × Shokurei rotation built specifically for [Fragile] (141.52M Rank 1 • 03:59 • 4500 pts): because Fragile is immune to indirect damage (Tsuchigumo & Sasori poison fail!), replace Sasori with Shokurei (Nuribotoke + Prosperity Arrow) and equip Kuzunoha with Possessor + Odokuro!",
            "zh": "极·荒骷髅【易碎】250速卑弥呼×隐荒葛叶×食灵3分59秒1.415亿第一4500分流程：因易碎免疫间接伤害（土蜘蛛与蝎女毒伤失效），用涂佛稻荷穗箭食灵替换蝎女，葛叶两件套必换荒骷髅（隐荒）！",
        },
        "subtitles": [
            cue(
                8,
                "Chuẩn Dễ Vỡ • Thay Shokurei & Hoang Khô Lâu",
                "Fragile Setup • Shokurei & Odokuro",
                "易碎专属 · 食灵与隐荒葛叶",
                "Từ tố Dễ Vỡ miễn nhiễm sát thương gián tiếp: dùng Kuzunoha mang Ẩn Niệm + Hoang Khô Lâu kết hợp Shokurei (119–124.6 tốc, Đồ Phật + Đạo Hà Tuệ Tiễn), Himiko (247.9–252.6 tốc, Điếu Bình Hỏa + Thận Khí Lâu, Công thấp nhất đội!), Kannazuki (214–229, Luân Nhập Đạo + Thận Khí Lâu), Sakuya (187.5–208, Du Xích Tử + Thận Khí Lâu, 0% Kháng) và Fujiwara (142, Lunar Lepus 3 Cầm Nguyệt).",
                "Fragile ignores indirect damage: run Possessor + Odokuro Kuzunoha with Shokurei (119–124.6, Nuribotoke + Prosperity Arrow), Himiko (247.9–252.6, Dangler + Shinkirou, lowest team ATK!), Kannazuki (214–229, Soultaker + Shinkirou), Sakuya (187.5–208, Abura-akago + Shinkirou, 0% RES), and Fujiwara (142, 3x Moontune Lunar Lepus).",
                "易碎免疫间伤：采用隐荒葛叶搭配涂佛稻荷食灵（119～124.6）、最低攻钓瓶火蜃卑弥呼（247.9～252.6）、轮蜃神无月（214～229）、0抵抗油蜃咲耶（187.5～208）及月魔兔藤原（142）。",
            ),
            cue(
                24,
                "Tích Tầng & Ảo Hóa Toàn Đội",
                "Stacking & Full-Team Illusion",
                "叠层与完美全员幻化",
                "Đầu trận kéo Fujiwara tích tầng để Kuzunoha kích hoạt Ảo Hóa bao phủ bảo vệ toàn bộ 5 thức thần trên sân hoàn hảo lúc 00:46!",
                "Pull Fujiwara early to build stacks so Kuzunoha activates full-team Illusion protecting all 5 allies cleanly by 00:46!",
                "开局拉条藤原快速叠层，00:46葛叶完美开启全员幻化护航全场！",
            ),
            cue(
                61,
                "Shokurei Đồ Phật + Kéo Tốc Fujiwara",
                "Shokurei Nuribotoke + Pull",
                "食灵涂佛增伤与拉条",
                "Shokurei đánh thường vừa duy trì Đồ Phật tăng sát thương trực diện vừa kích Đạo Hà Tuệ Tiễn kéo Fujiwara, giúp Kuzunoha (Ẩn Niệm + Hoang Khô Lâu) quạt thẳng 4.2M+ mỗi nhịp!",
                "Shokurei's Basic Attacks maintain Nuribotoke's direct-DMG buff while proccing Prosperity Arrow to pull Fujiwara, letting Possessor+Odokuro Kuzunoha blast 4.2M+ direct hits!",
                "食灵普攻全程覆盖涂佛直伤加成并触发稻荷穗箭拉藤原，隐荒葛叶每轮直伤狂轰420万+！",
            ),
            cue(
                114,
                "Pha Lính Thật Giả 80% Máu",
                "80% HP True/False Soldiers",
                "80%血真假话直伤速破",
                "Mốc 80% máu Boss gọi 6 Tiểu Khô Lâu: mở bảng hội thoại (02:01) xác định lính nói thật và chấm Dấu Đỏ để dồn sát thương trực diện.",
                "80% HP True/False Soldiers: check the clue log (02:01) to spot the truth-telling soldier and Red-Mark it for direct burst.",
                "01:53进入80%血真假话阶段，查看线索板（02:01）红标真话小骷髅直伤猛攻。",
            ),
            cue(
                158,
                "Điều Tiết Lượt Trước Độc Vụ",
                "Poison Mist Turn Control",
                "毒雾前微调防乱轴",
                "Trước nhịp Độc Vụ lúc 02:38–03:01, tạm chuyển Bấm Tay điều tiết lượt kéo của Kuzunoha / Himiko để giữ mượt chuỗi hành động khi phá xong hộ vệ lúc 03:08.",
                "Around 02:38–03:01 ahead of Poison Mist, briefly toggle Manual on Kuzunoha / Himiko to keep turn order locked as the guard breaks at 03:08.",
                "02:38～03:01毒雾回合前切手动微调拉条，03:08顺滑击破护佑。",
            ),
            cue(
                211,
                "Đợt Quái 30% Máu & Nước Rút 141M",
                "30% HP Wave & 141M Sprint",
                "30%血双怪与1.41亿冲刺",
                "Mốc 30% máu (03:31): Kuzunoha quét bay đồng thời cả 2 bộ hạ, tiếp tục nhận lượt kéo từ Himiko ~250 tốc dứt điểm Boss.",
                "30% HP wave (03:31): Kuzunoha sweeps both adds simultaneously as ~250-SPD Himiko chain-pulls her to the finish.",
                "03:31群攻同时秒杀30%血双部下，250速卑弥呼连续拉条冲刺收尾。",
            ),
            cue(
                248,
                "Tổng Kết 03:59 • 141.52M Top 1",
                "03:59 Clear • 141.52M Rank 1",
                "3分59秒1.415亿断层第一",
                "Cán đích siêu tốc 03:59 với 141.52M sát thương — độc chiếm Top 1 bỏ xa hạng 2 hơn 20M với 4500 điểm hạng S (04:16 xác nhận bảng Kỹ Năng Fujiwara tháo Điều Luật + gắn Lunar Lepus).",
                "Blistering 03:59 finish at 141.52M damage — Rank 1 by over 20M with 4500 S-rank points (04:16 confirms Fujiwara's unequipped Harmonious Tuning passive + Lunar Lepus Bondling).",
                "3分59秒超快车狂砍1亿4152万领先第二名逾2000万拿满4500分（04:16展示藤原卸除调律被动+月魔兔契灵）。",
            ),
        ],
    },
}


def validate_all():
    for bvid, entry in WED_THU_THEATERS.items():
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
    with open(PUB_HUB, encoding="utf-8") as f:
        hub = json.load(f)

    patched = 0
    for b in hub.get("encounter_bosses", []):
        for tm in b.get("normal_teams", []):
            bvid = tm.get("bvid", "")
            if bvid in WED_THU_THEATERS:
                vt = WED_THU_THEATERS[bvid]
                tm["video_streams"] = {
                    "1080p": f"{REL_BASE}/{bvid}_1080p.mp4",
                    "720p": f"{REL_BASE}/{bvid}_720p.mp4",
                }
                tm["video_synopsis"] = vt["synopsis"]
                tm["video_subtitles"] = vt["subtitles"]
                patched += 1
        for bs in b.get("buff_steps", []):
            for tm in bs.get("teams", []):
                bvid = tm.get("bvid", "")
                if bvid in WED_THU_THEATERS:
                    vt = WED_THU_THEATERS[bvid]
                    tm["video_streams"] = {
                        "1080p": f"{REL_BASE}/{bvid}_1080p.mp4",
                        "720p": f"{REL_BASE}/{bvid}_720p.mp4",
                    }
                    tm["video_synopsis"] = vt["synopsis"]
                    tm["video_subtitles"] = vt["subtitles"]
                    patched += 1

    assert patched == 8, f"Expected to patch 8 Wed+Thu teams, got {patched}"

    with open(PUB_HUB, "w", encoding="utf-8") as f:
        json.dump(hub, f, ensure_ascii=False, indent=2)
    shutil.copy2(PUB_HUB, DAT_HUB)
    print(f"[OK] Injected 1080p/720p streams & trilingual timestamped actions into {patched} Wednesday + Thursday Encounter Boss videos.")


if __name__ == "__main__":
    main()
