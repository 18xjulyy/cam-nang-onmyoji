# -*- coding: utf-8 -*-
"""
Injects untouched 1080p & 720p GitHub Release `video_streams`, trilingual `video_synopsis`,
and frame-accurate timestamped `video_subtitles` (100% original Shikigami & Onmyoji names,
0% song lyrics, 0% streamer banners, 100% pure single-language VI / EN / ZH) into
Monday (Ghostly Songstress: BV1eSCRzzER9) and Tuesday (Ultra Shinkirou all 7 weekly buffs:
BV11ZUPzfEBS, BV1wLCczPEG7, BV1oryfzsESw, BV1G81ezSEis, BV1gVU6ziEGB, BV1Gb2Kz6ETn, BV1L3sz6vERM)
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


MON_TUE_THEATERS = {
    # =========================================================================
    # MONDAY (T2) — GHOSTLY SONGSTRESS (Quỷ Linh Ca Kỹ)
    # =========================================================================
    "BV1eSCRzzER9": {
        "synopsis": {
            "vi": "Quy trình Yuki Gozen 200M–228M / 4500 điểm Quỷ Linh Ca Kỹ: đặt Dấu Xanh cố định lên Yuki Gozen. Ba thao tác cốt lõi: (1) Lượt đầu Izanami (tốc 1) đánh thường thẳng vào Boss để lấy ấn Mê Hoặc rồi mở lại Chiêu 3; (2) Vòng 2 chuyển Inaba Kaguya sang Đánh Thường và chấm Đỏ Boss để hút Mê Hoặc khỏi Izanami, hút xong trả Dấu Đỏ về Người Rơm & khóa Inaba ở Chiêu 2; (3) Sang Pha 2 chờ Izanami thả 1 lần Chiêu 3 rồi khóa Đánh Thường suốt phần còn lại!",
            "en": "200M–228M / 4500-pt Yuki Gozen Ghostly Songstress guide: keep Green Mark permanently on Yuki Gozen. Three core inputs: (1) Turn-1 Izanami (#1 SPD) Basic Attacks the boss to take Charm, then switches to Skill 3; (2) Round-2 Inaba Kaguya Basic Attacks the Red-Marked boss to steal Charm off Izanami, then return Red Mark to Straw Doll & lock Inaba on Skill 2; (3) In Phase 2, let clean Izanami cast Skill 3 once (not on Straw Doll), then lock her on Basic Attack for the rest of the fight!",
            "zh": "鬼灵歌伎快车雪御前2亿～2.28亿/4500分流程：全程绿标雪御前。三大核心操作：①一速那美开局普攻BOSS拿魅惑后切妖术，草人出现红标草人、晴明先缚再锁星；②第二轮因幡辉夜姬切普攻红标BOSS转走那美魅惑，转完立刻红标回草人并锁因幡二技能；③进P2那美放一次大招（拉除草人外任意单位）后切锁普攻到底！",
        },
        "subtitles": [
            cue(
                5,
                "Mở Đầu • Xe Nhanh Yuki Gozen",
                "Intro • Fast Yuki Gozen",
                "开篇 · 快车雪御前",
                "Quy trình đua Top 200M–228M / 4500 điểm Quỷ Linh Ca Kỹ bằng Yuki Gozen: đặt Dấu Xanh cố định lên Yuki Gozen xuyên suốt trận đấu.",
                "200M–228M / 4500-point Ghostly Songstress rush featuring Yuki Gozen: place the Green Mark permanently on Yuki Gozen all fight.",
                "鬼灵歌伎快车雪御前冲榜流程：开局绿标锁定雪御前贯穿全场。",
            ),
            cue(
                9,
                "Pha 1 • Izanami Lấy Mê Hoặc",
                "Phase 1 • Izanami Takes Charm",
                "P1 · 那美普攻拿魅惑",
                "Vào trận Pha 1: Izanami (tốc 1, 191 tốc) BẮT BUỘC bấm Đánh Thường thẳng vào Boss Ca Kỹ để nhận dấu Mê Hoặc đầu tiên → đánh xong chuyển Izanami về Yêu Thuật. Khi Ushi no Toki dựng Người Rơm thì chấm Đỏ Người Rơm; Seimei dán Phược (Trói) lên Người Rơm rồi khóa Tinh!",
                "Phase 1 opener: #1-SPD Izanami (191 SPD) MUST Basic Attack the Songstress boss directly to claim the 1st Charm mark → then switch Izanami to Auto Skill. Red-Mark Ushi no Toki's Straw Doll once planted; Seimei casts Bind once on the doll then locks Star!",
                "P1开局：一速那美必须普攻BOSS本体拿首层魅惑→随后切回妖术；丑女插草人后红标草人，晴明先贴一次缚再锁定星！",
            ),
            cue(
                23,
                "Lưu Ý Ngự Hồn Kannazuki",
                "Kannazuki Soul Note",
                "神无月御魂提示",
                "Kannazuki (152 tốc) chuẩn nhất nên mang Điếu Bình Hỏa (trận đầu tác giả thử nghiệm Luân Nhập Đạo sẽ hơi tốn hoạt ảnh ở xe nhanh; trận 2 lúc 01:24 dùng chuẩn Điếu Bình Hỏa).",
                "Kannazuki (152 SPD) performs best on Dangler (Run 1 tests Soultaker which adds extra animation in fast lobbies; Run 2 at 01:24 demonstrates standard Dangler Kannazuki).",
                "神无月推荐直接带钓瓶火（第一把测试轮入道在快车会略微拖慢节奏，01:24第二把展示标准钓瓶火神无月）。",
            ),
            cue(
                31,
                "Vòng 2 • Inaba Hút Mê Hoặc",
                "Round 2 • Inaba Steals Charm",
                "第二轮 · 因幡普攻转魅惑",
                "Tới lượt thứ 2 của Inaba Kaguya: chuyển Inaba sang Đánh Thường và chấm Dấu Đỏ vào Boss Ca Kỹ để Inaba gõ Boss hút dấu Mê Hoặc khỏi Izanami → gõ xong lập tức chấm Dấu Đỏ trả về Người Rơm!",
                "On Inaba Kaguya's 2nd turn: switch Inaba to Basic Attack and Red-Mark the Songstress boss so Inaba steals Charm off Izanami → immediately move the Red Mark back onto the Straw Doll right after!",
                "注意第二轮因幡辉夜姬切普攻并红标BOSS，必须普攻BOSS才能转走那美身上的魅惑→普攻后立刻标记回草人！",
            ),
            cue(
                40,
                "Pha 2 • Khóa Kỹ Năng",
                "Phase 2 • Skill Locks",
                "P2 · 那美开大后锁普攻",
                "Sang Pha 2: khóa Inaba Kaguya lại Kỹ Năng 2; ở lượt Izanami (đã sạch Mê Hoặc), thả 1 lần Kỹ Năng 3 kéo đơn vị bất kỳ NGOÀI Người Rơm rồi khóa Izanami về Đánh Thường suốt phần còn lại!",
                "Entering Phase 2: lock Inaba Kaguya back on Skill 2; on clean Izanami's turn, cast Skill 3 once targeting any enemy EXCEPT the Straw Doll, then lock Izanami on Basic Attack for the rest of the match!",
                "因幡锁回二技能；那美回合放一次大招（拉除草人外的任意单位即可），随后那美切锁普攻到底！",
            ),
            cue(
                53,
                "Pha 3 • Chấm Đỏ Người Rơm",
                "Phase 3 • Red-Mark Straw Doll",
                "P3 · 红标草人冲刺",
                "Sang Pha 3 (Ca Kỹ cầm ô): giữ nguyên Dấu Xanh Yuki Gozen, hễ Ushi no Toki cắm Người Rơm lên Boss thì chấm Dấu Đỏ vào Người Rơm để Yuki Gozen xả 228.68M sát thương!",
                "Phase 3 (Umbrella boss): keep Yuki Gozen Green-Marked and Red-Mark the Straw Doll on the boss so Yuki Gozen shreds straight to 228.68M damage!",
                "进入P3持伞本体阶段：盯紧丑女草人及时红标草人，雪御前连环爆发直冲2.28亿！",
            ),
            cue(
                63,
                "Tổng Kết Trận 1 • 228.68M",
                "Run 1 Result • 228.68M",
                "第一局结算 · 2.286亿",
                "Kết thúc trận 1 chỉ sau 01:59 đạt kỷ lục 228.68M sát thương đứng Top 1 toàn phòng.",
                "Run 1 wraps up in 01:59 at a massive 228.68M damage for Rank 1.",
                "第一局耗时1分59秒砍出2亿2868万伤害拿下第一。",
            ),
            cue(
                71,
                "Bảng Ngự Ushi & Seimei",
                "Ushi & Seimei Setup",
                "丑女与晴明配置",
                "Bảng ngự Ushi no Toki: Cuồng Cốt + Hoang Khô Lâu (tốc 131, Chính Xác +177%); Seimei mang Tinh + Phược gắn Khế Linh Tomb Guard (3 ấn Tinh).",
                "Ushi no Toki panel: Kyokotsu + Odokuro (131 SPD, +177% Effect HIT); Seimei equips Star + Bind with a 3x Star Tomb Guard Bondling.",
                "丑时之女面板：狂骨+荒骷髅（131速、+177%命中）；晴明携带星+缚与3星镇墓兽契灵。",
            ),
            cue(
                85,
                "Trận 2 • Kannazuki Điếu Bình Hỏa",
                "Run 2 • Dangler Kannazuki",
                "第二局 · 钓瓶火神无月实录",
                "Thực chiến trận 2 trên máy chủ chính thức với Kannazuki mang Điếu Bình Hỏa: đầu trận Izanami đánh thường Boss lấy Mê Hoặc → chấm Đỏ Người Rơm → Seimei dán Phược rồi khóa Tinh.",
                "Full live-server Run 2 running standard Dangler Kannazuki: Turn-1 Izanami Basic Attacks boss for Charm → Red-Mark Straw Doll → Seimei casts Bind then locks Star.",
                "正式服第二局（钓瓶火神无月标准流程）：开局那美普攻BOSS拿魅惑→红标草人→晴明先缚后锁星。",
            ),
            cue(
                107,
                "Chuyển Mê Hoặc & Vào Pha 2",
                "Charm Transfer & Phase 2",
                "转魅惑无缝进P2",
                "Vòng 2 Inaba Kaguya đánh thường Boss hút sạch Mê Hoặc khỏi Izanami → trả Dấu Đỏ về Người Rơm & khóa Inaba Chiêu 2 → sang Pha 2 Izanami mở 1 lần Chiêu 3 rồi khóa Đánh Thường.",
                "Round-2 Inaba Kaguya Basic Attacks boss to absorb Charm → return Red Mark to Straw Doll & lock Inaba Skill 2 → Phase-2 Izanami casts Skill 3 once then locks Basic Attack.",
                "第二轮因幡普攻BOSS转走魅惑→红标回草人并锁二技能→P2那美开一次大后切普攻挂机。",
            ),
            cue(
                142,
                "Đạt Trọn 4500 Điểm Top 1",
                "4500-Point Rank 1 Finish",
                "2.075亿满分4500登顶",
                "Kết thúc trận 2 sau 01:59 với 207.53M sát thương — đạt điểm tuyệt đối 4500 hạng S Top 1!",
                "Run 2 finishes in 01:59 with 207.53M damage — securing a perfect 4500 S-rank #1 score!",
                "第二局1分59秒打出2亿0753万伤害，稳稳斩获4500满分第一！",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [DOUHUN / ĐẤU HỒN]
    # =========================================================================
    "BV11ZUPzfEBS": {
        "synopsis": {
            "vi": "Quy trình 195.5M Top 1 / 4500 điểm Cực Thận Khí Lâu [Đấu Hồn] (dùng chung được cho Chú Thuật & Cuồng Phong): Shokurei giữ Tấn Công cao nhất toàn đội để kích Huyền Tượng phá khiên; Kannazuki Ngự Lẻ có ST Chí Mạng cao hơn Kinnara để ngăn khiên trắng lúc Boss hạ chìm (tránh mất 30M độc Thổ Tri Thù!). Fujiwara mang Cầm Nguyệt (cấp 5) + Vịnh Thán + Chư Luật (cấp 5) + Dư Âm (cấp 6), gắn Khế Linh Soul Edge (Thế Hồn, ưu tiên nhiều ấn Cầm Nguyệt, không lấy ấn Điều Luật).",
            "en": "195.5M Rank-1 / 4500-pt Ultra Shinkirou [Fighting Soul] rotation (also compatible with Curse & Gale): Shokurei holds #1 Highest Team ATK to proc Kinnara's shield-breaking chord; Broken-set Kannazuki has higher CRIT DMG than Kinnara to prevent white shields during Sinking (saving ~30M Tsuchigumo damage!). Fujiwara runs Moontune + Elegant Chant + Rhythm Mastery + Lv.6 Lingering Sound with a Soul Edge Bondling.",
            "zh": "极·蜃气楼【斗魂】3分18秒1.95亿4500登顶流程（咒术/狂风通用）：食灵全队一攻稳定触发玄象破盾，散件神无月爆伤高于紧那罗避免下沉出白盾损失3000万土蜘蛛；藤原带琴月+咏叹+诸律+6级余音，配满级薙魂契灵（优选多琴月印记，勿带调律）。",
        },
        "subtitles": [
            cue(
                6,
                "Pha 1 • Mở Màn Phá Khiên",
                "Phase 1 • Shield Break Opener",
                "P1 · 开局玄象破盾",
                "Vào trận để Bấm Tay (Thủ Động): Himiko (200–202.8 tốc) dùng Chiêu 2 kéo Izanami → Izanami đánh thường → Boss hành động → Kinnara, Fujiwara và Shokurei (Tấn Công cao nhất đội!) lần lượt đánh thường kích Huyền Tượng phá vỡ khiên Boss.",
                "Start on Manual: Himiko (200–202.8 SPD) casts Skill 2 to pull Izanami → Izanami Basic Attacks → Boss acts → Kinnara, Fujiwara, and Shokurei (#1 Team ATK!) Basic Attack to proc Kinnara's chord and shatter the boss shield.",
                "开局手动：卑弥呼（200～202.8速）二技能拉那美→那美普攻→BOSS行动→紧那罗、藤原、食灵（全队一攻）依次普攻触发玄象破盾。",
            ),
            cue(
                24,
                "Rút Máu Fujiwara Đợt 1",
                "1st Fujiwara HP Burn",
                "首次连烧藤原压血",
                "Kannazuki cấp Chiêu 3 cho Izanami → Izanami dùng Chiêu 2 rút máu Fujiwara → Himiko kéo Izanami → Izanami tiếp tục dùng Chiêu 2 rút máu Fujiwara lần 2 (nếu trước đó chưa vỡ khiên thì Himiko mở Chiêu 3 phá khiên).",
                "Kannazuki casts Skill 3 on Izanami → Izanami Skill 2 burns Fujiwara's HP → Himiko pulls Izanami → Izanami casts Skill 2 on Fujiwara again (if the shield wasn't broken yet, Himiko casts Skill 3 first).",
                "神无月技能给那美→那美二技能烧藤原→卑弥呼拉那美→那美再二技能烧藤原（若此前未破盾则卑弥呼开三破盾）。",
            ),
            cue(
                41,
                "Canh Lượt Fujiwara Đón Tôm Binh",
                "Hold Fujiwara for Shrimp Adds",
                "卡藤原回合等虾兵",
                "Boss hành động xong, Kinnara đánh thường → dừng tay canh giữ lượt ở Fujiwara chờ đàn Tôm Binh (Đại Tướng Thận Khí Lâu) xuất hiện đẩy lùi lượt Fujiwara.",
                "After the boss acts, Kinnara Basic Attacks → hold turn on Fujiwara until the Shrimp General adds spawn and push Fujiwara's turn back.",
                "BOSS行动后紧那罗普攻→卡条停在藤原回合等待虾兵出现顶掉藤原回合。",
            ),
            cue(
                59,
                "Phá Khiên Lần 2 & Đốt Sát Đáy",
                "2nd Shield Break & 1-HP Burn",
                "二次破盾与烧至丝血",
                "Tôm Binh vừa ra: Shokurei đánh thường thẳng vào Bản Thể Boss kích Huyền Tượng phá khiên lần 2 → Kannazuki cấp Chiêu 3 cho Izanami → Izanami rút máu Fujiwara xuống sát đáy!",
                "Once Shrimp adds spawn: Shokurei Basic Attacks the main boss to shatter the 2nd shield → Kannazuki casts Skill 3 on Izanami → Izanami burns Fujiwara down to a sliver of HP!",
                "虾兵出场后：食灵普攻BOSS本体触发玄象二次破盾→神无月技能给那美→那美将藤原烧至丝血！",
            ),
            cue(
                76,
                "Chuyển Ấn Hủy Diệt Sang Kinnara",
                "Transfer Destruction to Kinnara",
                "毁灭印记转给紧那罗",
                "Himiko kéo Izanami → Izanami dùng Chiêu 2 chuyển Ấn Hủy Diệt (đã tích tối đa sát thương theo máu thấp) sang Kinnara! Từ nhịp này trở đi tuyệt đối KHÔNG đánh vào Bản Thể Boss nữa!",
                "Himiko pulls Izanami → Izanami casts Skill 2 onto Kinnara to transfer the maxed low-HP Destruction mark! Stop hitting the main boss body from this point until Mirror Phase!",
                "卑弥呼拉那美→那美将满额毁灭印记转给紧那罗！此后切勿再打BOSS本体！",
            ),
            cue(
                88,
                "Gõ Tôm Binh & Giải Khống",
                "Hit Shrimp Adds & Cleanse",
                "转打虾兵与琴月解控",
                "Kinnara và Fujiwara chuyển sang gõ Tôm Binh (nếu xe quá nhanh có thể giữ lượt Fujiwara chờ Tôm Binh biến mất); Himiko kéo Kannazuki → Kannazuki cấp Chiêu 3 cho Shokurei → Boss kẹp càng lớn xong thì Fujiwara mở Cầm Nguyệt Tề Minh giải khống + tăng Tấn Công!",
                "Kinnara and Fujiwara tap Shrimp adds instead; Himiko pulls Kannazuki → Kannazuki buffs Shokurei → right after the boss's heavy claw slam, Fujiwara casts Moontune Resonance to cleanse CC and buff ATK!",
                "紧那罗与藤原改打虾兵，卑弥呼拉神无月给食灵技能；BOSS大钳子后藤原开琴月齐鸣解控并加攻！",
            ),
            cue(
                105,
                "Giữ Lượt Kinnara Vào Pha Gương",
                "Hold Kinnara Into Mirror Phase",
                "固定卡紧那罗进镜像",
                "Shokurei đánh thường xong → cố định dừng tay giữ lượt ở Kinnara chờ Boss lặn xuống mở Pha Gương (Ảo Ảnh).",
                "After Shokurei Basic Attacks → hold turn strictly on Kinnara until Shinkirou dives into Mirror Phase.",
                "食灵普攻后固定卡住紧那罗回合等待进入海市蜃楼镜像阶段。",
            ),
            cue(
                111,
                "Pha Gương • Bật Tự Động",
                "Mirror Phase • Enable Auto",
                "镜像阶段切自动",
                "Vừa vào Pha Gương lập tức bật Tự Động (đặt Dấu Xanh vào Kinnara): đội hình ăn thêm tầng tăng Công từ Vịnh Thán Xảo Vận và dọn cực nhanh ảo ảnh.",
                "As soon as Mirror Phase begins, switch to Full Auto (Green-Mark Kinnara): the squad benefits from Fujiwara's Elegant Chant ATK boost to shred the illusions.",
                "进入镜像阶段立即切换全自动（绿标紧那罗），吃满咏叹加攻光速击破幻象。",
            ),
            cue(
                134,
                "Izanami 2 Chiêu 3 Rồi Khóa Đánh Thường",
                "Izanami 2x Skill 3 Then Basic",
                "那美两发大招后锁普攻",
                "Sau khi Izanami thả đủ 2 lần Kỹ Năng 3 trong Pha Gương để kích tối đa Nguyên Hưng Tự → khóa Izanami sang Đánh Thường treo máy tới hết trận!",
                "Once Izanami casts Skill 3 twice in Mirror Phase to max out Gangoji's DMG buff → lock Izanami on Basic Attack for the rest of the match!",
                "那美在镜像阶段放满两次大招叠满元兴寺增伤后，立即切锁普攻挂机到底！",
            ),
            cue(
                152,
                "Hạ Chìm Vô Hạn Hỏa • Nổ 3 Ấn Thổ",
                "Sinking Phase • 3x Tsuchigumo",
                "下沉无限火炸满三土",
                "Giai đoạn Hạ Chìm (Vô Hạn Quỷ Hỏa): nhờ Kannazuki Ngự Lẻ có ST Chí Mạng cao hơn Kinnara nên không xuất hiện khiên trắng, giúp Kinnara nổ trọn vẹn 3 đợt độc Thổ Tri Thù cực lớn!",
                "Infinite-Orb Sinking Phase: because Broken-set Kannazuki holds higher CRIT DMG than Kinnara, zero white shields block Tsuchigumo's 3 massive poison detonations!",
                "下沉无限鬼火阶段：散件高爆伤神无月有效避免白盾，紧那罗稳稳炸满三轮高额土蜘蛛伤害！",
            ),
            cue(
                202,
                "Tổng Kết 195.51M Top 1 • 4500 Điểm",
                "195.51M Rank 1 • 4500 Pts",
                "1.955亿4500满分登顶",
                "Kết thúc sau 03:18 đạt 195.51M sát thương — giành Top 1 tuyệt đối và trọn vẹn 4500 điểm hạng S!",
                "Cleared in 03:18 with 195.51M damage — taking Rank 1 and a full 4500 S-rank score!",
                "3分18秒砍下1亿9551万伤害拿下第一名4500满分！",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [KUANGFENG / CUỒNG PHONG]
    # =========================================================================
    "BV1wLCczPEG7": {
        "synopsis": {
            "vi": "Quy trình Cực Thận Khí Lâu [Cuồng Phong] chuẩn 4400–4500 điểm với trục Kinnara 174.4–175 tốc: Himiko (214–215 tốc, giữ Tấn Công cao nhất toàn đội để kích Huyền Tượng phá khiên & ăn Dễ Tổn Thương Pha Gương!) > Kinnara (174.4–175) > Fujiwara (142) > Kannazuki (136.1–141) > Izanami (135.7–136.1) > Shokurei (135.4–135.7).",
            "en": "4400–4500-pt Ultra Shinkirou [Gale] rotation tuned around 174.4–175 SPD Kinnara: Himiko (214–215 SPD, #1 Highest Team ATK to break shields & capture Mirror vulnerability!) > Kinnara (174.4–175) > Fujiwara (142) > Kannazuki (136.1–141) > Izanami (135.7–136.1) > Shokurei (135.4–135.7).",
            "zh": "极·蜃气楼【狂风】174.4～175速紧那罗4400～4500分标准流程：卑弥呼（214～215速，全队一攻破盾吃镜像易伤）> 紧那罗（174.4～175）> 藤原（142）> 神无月（136.1～141）> 那美（135.7～136.1）> 食灵（135.4～135.7）。",
        },
        "subtitles": [
            cue(
                13,
                "Pha 1 • Mở Màn Cuồng Phong",
                "Phase 1 • Gale Opener",
                "P1 · 狂风174速开局",
                "Vào trận Bấm Tay với trục tốc Cuồng Phong (Himiko 214.5 tốc giữ Tấn Công số 1 toàn đội, Kinnara 174.5 tốc): lượt đầu Himiko dùng Chiêu 2 kéo Izanami đánh thường.",
                "Manual opener on the Gale speed axis (214.5 SPD Himiko at #1 Team ATK, 174.5 SPD Kinnara): Turn-1 Himiko casts Skill 2 to pull Izanami for a Basic Attack.",
                "狂风174.5速配速开局手动：一攻卑弥呼二技能拉那美普攻。",
            ),
            cue(
                25,
                "Phá Khiên & Đốt Máu Fujiwara",
                "Shield Break & Fujiwara Burn",
                "玄象破盾与压血",
                "Kích Huyền Tượng từ chỉ số Công số 1 của Himiko phá vỡ khiên Boss; Kannazuki (Hỏa Linh) cấp Chiêu 3 cho Izanami dùng Chiêu 2 hai lần rút thấp máu Fujiwara.",
                "Himiko's #1 ATK triggers Kinnara's chord to break the boss shield; Azure Basan Kannazuki casts Skill 3 on Izanami so Izanami burns Fujiwara's HP twice.",
                "依靠一攻卑弥呼触发玄象破盾；火灵神无月给那美三技能连续两次烧藤原压血。",
            ),
            cue(
                56,
                "Canh Lượt Đón Đàn Tôm Binh",
                "Hold Fujiwara for Shrimp Wave",
                "卡藤原等虾兵出场",
                "Kinnara đánh thường xong → dừng tay giữ thanh hành động ở Fujiwara chờ đàn Tôm Binh xuất hiện lúc 01:09.",
                "After Kinnara's Basic Attack → hold turn on Fujiwara until the Shrimp General wave spawns at 01:09.",
                "紧那罗普攻后停手卡住藤原回合，等待01:09虾兵召唤出场。",
            ),
            cue(
                69,
                "Chuyển Ấn Hủy Diệt Cho Kinnara",
                "Transfer Destruction to Kinnara",
                "二次破盾转毁灭印记",
                "Tôm Binh xuất hiện: phá khiên Boss lần 2, Izanami rút cạn máu Fujiwara rồi được Himiko kéo lượt bấm Chiêu 2 chuyển Ấn Hủy Diệt sang Kinnara!",
                "Shrimp wave spawns: break the 2nd boss shield, burn Fujiwara to 1 HP with Izanami, then pull Izanami with Himiko to transfer Destruction onto Kinnara!",
                "虾兵现身后二次破盾，那美将藤原烧至丝血并由卑弥呼拉条把毁灭印记转给紧那罗！",
            ),
            cue(
                94,
                "Gõ Phụ Tôm Binh & Giải Khống",
                "Tap Shrimp & Cleanse CC",
                "转打虾兵与琴月解控",
                "Ngừng đánh Bản Thể Boss (chỉ đánh vào Tôm Binh bên cạnh); sau đòn vung càng lớn của Boss, Fujiwara mở Cầm Nguyệt Tề Minh giải khống chế và cộng Tấn Công.",
                "Stop hitting the main boss (tap side Shrimp adds only); after the boss's claw slam, Fujiwara casts Moontune Resonance to cleanse CC and boost ATK.",
                "停手不打本体改点虾兵；待BOSS大钳子落下后藤原开琴月齐鸣解控加攻。",
            ),
            cue(
                106,
                "Canh Kinnara Vào Pha Gương",
                "Hold Kinnara Into Mirror Phase",
                "卡紧那罗进镜像",
                "Cố định dừng tay giữ lượt ở Kinnara chờ đàn Tôm Binh rút lui và Boss mở Pha Gương (Ảo Ảnh).",
                "Hold turn on Kinnara waiting for the boss to dive into Mirror Phase.",
                "固定卡住紧那罗行动条等待进入海市蜃楼镜像阶段。",
            ),
            cue(
                113,
                "Pha Gương • 2 Chiêu 3 Izanami",
                "Mirror Phase • 2x Izanami Ult",
                "镜像两发大招切普攻",
                "Vào Pha Gương bật Tự Động (Dấu Xanh Kinnara): Izanami thả đủ 2 đại chiêu kích tối đa Nguyên Hưng Tự rồi chuyển sang khóa Đánh Thường lúc 02:11.",
                "Enable Full Auto in Mirror Phase (Green-Mark Kinnara): let Izanami cast Skill 3 twice to max Gangoji, then lock Izanami on Basic Attack at 02:11.",
                "进镜像切自动（绿标紧那罗）：那美放完两次大招吃满元兴寺后于02:11切锁普攻。",
            ),
            cue(
                150,
                "Hạ Chìm • Nổ Chuẩn 3 Ấn Thổ",
                "Sinking • 3x Tsuchigumo Pops",
                "下沉阶段三土爆发",
                "Giai đoạn Hạ Chìm Vô Hạn Quỷ Hỏa: trục tốc 174.5 của Kinnara khớp chuẩn với tốc độ Cuồng Phong, giúp mỗi chu kỳ hạ chìm nổ trọn 3 ấn Thổ Tri Thù không bị đè ấn.",
                "Infinite-Orb Sinking Phase: 174.5 SPD Kinnara syncs cleanly with Gale's haste so every sinking window pops all 3 Tsuchigumo marks cleanly.",
                "下沉无限火阶段：174.5速紧那罗完美契合狂风加速节奏，稳定炸满三轮土蜘蛛。",
            ),
            cue(
                199,
                "Bảng Tra 6 Dải Tốc & Ngự Hồn",
                "Speed Tiers & Kinnara Panel",
                "六档配速表与面板",
                "Cuối video mở bảng đối chiếu các dải tốc Kinnara (172 / 174.5 / 176 / 179 / 180) và bảng chỉ số Kinnara Trấn Mộ Thú + Thổ Tri Thù (100% CM, Công +2827, STCM +122%).",
                "End-of-video reference sheet showing all Kinnara speed tiers (172 / 174.5 / 176 / 179 / 180) and Kinnara's Tomb Guard + Tsuchigumo stat panel.",
                "片尾展示172/174.5/176/179/180各档配速表与镇土紧那罗满暴面板。",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [ZHOUSHU / CHÚ THUẬT]
    # =========================================================================
    "BV1oryfzsESw": {
        "synopsis": {
            "vi": "Quy trình 150.45M Top 1 / 4500 điểm Cực Thận Khí Lâu [Chú Thuật] (tương thích cả Xảo Kình / Cuồng Phong / Đấu Hồn): Himiko (213.5–214 tốc) giữ Tấn Công cao nhất đội để phá khiên và nhận hiệu ứng Dễ Tổn Thương Pha Gương; Kinnara chuẩn 172 tốc đảm bảo mỗi nhịp Boss hạ chìm chắc chắn nổ đủ 3 ấn Thổ Tri Thù!",
            "en": "150.45M Rank-1 / 4500-pt Ultra Shinkirou [Curse Spell] workflow (universal across Skillful / Gale / Fighting Soul): Himiko (213.5–214 SPD) holds #1 Team ATK to break shields and capture Mirror Phase vulnerability; 172 SPD Kinnara guarantees 3 full Tsuchigumo poison pops during Sinking!",
            "zh": "极·蜃气楼【咒术】1.50亿第一4500分下沉必三土+镜像易伤流程（巧劲/狂风/斗魂通用）：卑弥呼（213.5～214速）全队一攻破盾并吃镜像易伤，172速紧那罗确保下沉阶段必定稳定炸满三土！",
        },
        "subtitles": [
            cue(
                6,
                "Pha 1 • Mở Màn Chú Thuật",
                "Phase 1 • Curse Opener",
                "P1 · 咒术172速开局",
                "Vào trận Bấm Tay với trục Kinnara 172 tốc và Himiko (213.5–214 tốc, Tấn Công cao nhất toàn đội!): lượt đầu Himiko dùng Chiêu 2 kéo Izanami đánh thường.",
                "Manual opener running 172 SPD Kinnara and 213.5–214 SPD Himiko (#1 Team ATK!): Turn-1 Himiko pulls Izanami for a Basic Attack.",
                "咒术172速流程开局手动：全队一攻卑弥呼二技能拉那美普攻。",
            ),
            cue(
                23,
                "Phá Khiên & Ép Máu Fujiwara",
                "Shield Break & HP Burn",
                "破盾与连烧藤原",
                "Kích Huyền Tượng phá vỡ khiên Boss; Kannazuki (Hỏa Linh) cấp Chiêu 3 cho Izanami dùng Chiêu 2 hai nhịp rút thấp máu Fujiwara tích sát thương Trấn Mộ Thú.",
                "Trigger Kinnara's chord to break the shield; Azure Basan Kannazuki grants Skill 3 to Izanami to burn Fujiwara's HP twice.",
                "触发玄象破盾后，火灵神无月给那美技能连续两次二技能烧藤原压低血线。",
            ),
            cue(
                46,
                "Canh Lượt Fujiwara Đón Tôm Binh",
                "Hold Fujiwara for Shrimp Adds",
                "卡藤原等虾兵",
                "Sau đòn đánh thường của Kinnara, dừng tay giữ lượt ở Fujiwara chờ đàn Tôm Binh xuất hiện lúc 00:58.",
                "After Kinnara's Basic Attack, hold turn on Fujiwara until the Shrimp General adds arrive at 00:58.",
                "紧那罗普攻后停手卡住藤原回合，等待00:58虾兵出现。",
            ),
            cue(
                64,
                "Chuyển Ấn Hủy Diệt Sang Kinnara",
                "Transfer Destruction to Kinnara",
                "二次破盾转印记",
                "Phá khiên Boss lần 2, Izanami đốt máu Fujiwara xuống đáy rồi được Himiko kéo lượt bấm Chiêu 2 chuyển Ấn Hủy Diệt sang Kinnara; sau đó chỉ đánh Tôm Binh không chạm Bản Thể.",
                "Break the 2nd shield, burn Fujiwara to 1 HP with Izanami, and pull Izanami via Himiko to transfer Destruction onto Kinnara; tap Shrimp adds only afterward.",
                "二次破盾后那美将藤原烧至丝血，卑弥呼拉那美把毁灭印记转给紧那罗，随后改打虾兵。",
            ),
            cue(
                86,
                "Fujiwara Giải Khống & Canh Kinnara",
                "Cleanse & Hold Kinnara",
                "琴月解控与卡紧那罗",
                "Sau cú kẹp càng của Boss, Fujiwara mở Cầm Nguyệt Tề Minh giải khống + buff Công → tới 01:43 dừng tay giữ lượt ở Kinnara đón Pha Gương.",
                "Following the boss's claw slam, Fujiwara casts Moontune Resonance to cleanse & buff ATK → hold turn on Kinnara at 01:43 entering Mirror Phase.",
                "BOSS大钳子后藤原开琴月解控加攻→01:43固定卡紧那罗回合进镜像。",
            ),
            cue(
                109,
                "Pha Gương • Ăn Dễ Tổn Thương",
                "Mirror Phase • Vulnerability",
                "镜像易伤与两发那美",
                "Vào Pha Gương bật Tự Động (Dấu Xanh Kinnara): tận dụng trọn hiệu ứng Dễ Tổn Thương Pha Gương; Izanami thả đủ 2 đại chiêu tích Nguyên Hưng Tự rồi khóa Đánh Thường lúc 02:12.",
                "Switch to Auto in Mirror Phase (Green-Mark Kinnara): capitalize on Mirror vulnerability while Izanami casts Skill 3 twice for Gangoji, then lock Izanami on Basic Attack at 02:12.",
                "进入镜像切自动吃满镜像易伤，那美放完两发大招后于02:12切锁普攻。",
            ),
            cue(
                144,
                "Hạ Chìm • Chắc Chắn 3 Ấn Thổ",
                "Sinking • Guaranteed 3x Pops",
                "下沉必定炸满三土",
                "Giai đoạn Hạ Chìm Vô Hạn Quỷ Hỏa: trục 172 tốc giúp Kinnara nổ chắc chắn đủ 3 lần độc Thổ Tri Thù trước khi Boss trồi lên mà không bao giờ bị đè ấn thứ 4.",
                "Infinite-Orb Sinking Phase: 172 SPD Kinnara guarantees 3 full Tsuchigumo poison detonations per sink cycle without ever overwriting the 3rd mark.",
                "下沉无限火阶段：172速紧那罗完美卡准节奏必定炸满三次土蜘蛛伤害。",
            ),
            cue(
                178,
                "Tổng Kết 150.45M Top 1 & Bảng Ngự",
                "150.45M Rank 1 & Soul Panel",
                "1.50亿登顶与面板",
                "Cán đích sau 02:54 trên chuyến xe sớm cực nhanh với 150.45M sát thương đứng Top 1 / 4500 điểm (03:14 mở bảng Ngự Hồn Izanami Nguyên Hưng Tự + Địa Chấn Niệm 100% CM).",
                "Finishes an ultra-fast 02:54 lobby at 150.45M damage for Rank 1 / 4500 points (03:14 shows Izanami's 100%-CRIT Gangoji + Namazu panel).",
                "2分54秒超快车砍下1亿5045万拿下第一4500分（03:14展示满暴元兴寺地震鲶那美面板）。",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [MENGHUO / MẠNH HỎA]
    # =========================================================================
    "BV1G81ezSEis": {
        "synopsis": {
            "vi": "Quy trình giới hạn riêng cho từ tố [Mạnh Hỏa] (185.12M Top 1 / 4500 điểm): do Mạnh Hỏa phạt tốn thêm Quỷ Hỏa nhưng cộng sát thương cực mạnh theo lượng lửa tiêu thụ, đội hình nâng tốc Kinnara lên 176.8–178 đi cùng Kannazuki Hỏa Linh và Himiko Di Niệm Hỏa (214.5–215 tốc, Công cao nhất đội).",
            "en": "Dedicated [Strong Fire] 4500-pt rotation (185.12M Rank 1): because Strong Fire increases Orb cost while scaling damage per Orb spent, Kinnara runs at 176.8–178 SPD alongside Azure Basan Kannazuki and Wispzoa Himiko (214.5–215 SPD, #1 Team ATK).",
            "zh": "极·蜃气楼【猛火】1.85亿第一4500分限定流程：针对猛火高耗火高增伤机制，采用176.8～178速紧那罗搭配火灵神无月与遗念火一攻卑弥呼（214.5～215速）稳定控火爆发。",
        },
        "subtitles": [
            cue(
                13,
                "Pha 1 • Mở Màn Mạnh Hỏa",
                "Phase 1 • Strong Fire Opener",
                "P1 · 猛火177速开局",
                "Vào trận Bấm Tay (Thủ Động) để kiểm soát chuẩn Quỷ Hỏa dưới hiệu ứng Mạnh Hỏa: Himiko (214.5–215 tốc, Di Niệm Hỏa, Công cao nhất đội) kéo Izanami đánh thường.",
                "Start on Manual to manage Orbs cleanly under Strong Fire's extra cost: Wispzoa Himiko (214.5–215 SPD, #1 Team ATK) pulls Izanami for a Basic Attack.",
                "猛火限定流程开局手动控火：遗念火一攻卑弥呼（214.5～215速）拉那美普攻。",
            ),
            cue(
                33,
                "Phá Khiên & Rút Máu Fujiwara",
                "Shield Break & HP Burn",
                "破盾与二次压血",
                "Phá vỡ khiên Boss nhờ Huyền Tượng; Kannazuki (Hỏa Linh) bù lửa đầu trận và cấp Chiêu 3 cho Izanami rút máu Fujiwara hai nhịp chuẩn xác.",
                "Break the boss shield via Kinnara's chord; Azure Basan Kannazuki offsets Strong Fire's Orb tax and grants Skill 3 so Izanami burns Fujiwara twice.",
                "触发玄象破盾后，火灵神无月稳住鬼火并给那美技能连烧两次藤原压血。",
            ),
            cue(
                58,
                "Giữ Lượt Fujiwara Đón Tôm Binh",
                "Hold Fujiwara for Shrimp Wave",
                "卡藤原等虾兵",
                "Sau nhịp đánh thường của Kinnara, dừng tay giữ lượt ở Fujiwara chờ đàn Tôm Binh xuất hiện lúc 01:11.",
                "After Kinnara's Basic Attack, hold turn on Fujiwara until the Shrimp General adds appear at 01:11.",
                "紧那罗普攻后停手卡住藤原回合，等待01:11虾兵入场。",
            ),
            cue(
                78,
                "Chuyển Ấn Hủy Diệt Sang Kinnara",
                "Transfer Destruction to Kinnara",
                "转毁灭印记给紧那罗",
                "Phá khiên Boss lần 2, Izanami rút cạn máu Fujiwara về đáy rồi được Himiko kéo lượt bấm Chiêu 2 chuyển Ấn Hủy Diệt sang Kinnara; sau đó chỉ đánh Tôm Binh.",
                "Shatter the 2nd shield, burn Fujiwara to 1 HP with Izanami, and pull Izanami with Himiko to pass Destruction onto Kinnara; hit Shrimp adds only afterward.",
                "二次破盾后那美烧残藤原并由卑弥呼拉条将毁灭印记转给紧那罗，随后转打虾兵。",
            ),
            cue(
                110,
                "Fujiwara Giải Khống & Canh Kinnara",
                "Cleanse & Hold Kinnara",
                "琴月解控卡紧那罗",
                "Fujiwara mở Cầm Nguyệt Tề Minh giải khống chế + tăng Tấn Công → lúc 01:56 dừng tay giữ lượt ở Kinnara chờ bước vào Pha Gương.",
                "Fujiwara casts Moontune Resonance to cleanse CC & boost ATK → hold turn on Kinnara at 01:56 waiting for Mirror Phase.",
                "藤原开琴月解控加攻→01:56固定卡紧那罗回合进镜像阶段。",
            ),
            cue(
                123,
                "Pha Gương • 2 Đại Chiêu Izanami",
                "Mirror Phase • 2x Izanami Ult",
                "镜像两发大招切普攻",
                "Vào Pha Gương bật Tự Động (Dấu Xanh Kinnara): Izanami thả đủ 2 lần Kỹ Năng 3 tích tối đa Nguyên Hưng Tự rồi chuyển sang khóa Đánh Thường.",
                "Enable Auto in Mirror Phase (Green-Mark Kinnara): let Izanami cast Skill 3 twice to max Gangoji, then lock Izanami on Basic Attack.",
                "进镜像切自动（绿标紧那罗），那美放满两次大招叠满元兴寺后切锁普攻。",
            ),
            cue(
                167,
                "Hạ Chìm Vô Hạn Hỏa • Bùng Nổ Mạnh Hỏa",
                "Sinking • Strong Fire Nuke",
                "下沉无限火+猛火核爆",
                "Giai đoạn Hạ Chìm Vô Hạn Quỷ Hỏa: không còn lo tốn lửa của Mạnh Hỏa mà lại hưởng trọn hệ số nhân sát thương Mạnh Hỏa, đẩy tổng sát thương từ 41M vọt thẳng lên 185M!",
                "Infinite-Orb Sinking Phase: zero Orb worries while enjoying Strong Fire's full damage multiplier, skyrocketing damage from 41M straight to 185M!",
                "下沉无限鬼火阶段：白嫖猛火高额增伤乘区，配合三土引爆总伤害从4100万狂飙至1.85亿！",
            ),
            cue(
                206,
                "Tổng Kết 185.12M Top 1 & Bảng Ngự",
                "185.12M Rank 1 & Kinnara Stats",
                "1.85亿第一与紧那罗面板",
                "Kết thúc sau 03:18 đạt 185.12M sát thương đứng Top 1 toàn phòng (03:38 hiển thị bảng chỉ số Kinnara tốc 177.37, 100% Chí Mạng, 287.46% STCM).",
                "Cleared in 03:18 at 185.12M damage for Rank 1 (03:38 shows Kinnara's 177.37 SPD, 100% CRIT, 287.46% CRIT DMG panel).",
                "3分18秒砍下1亿8512万夺得第一（03:38展示177.37速、287.46%爆伤紧那罗面板）。",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [JIXING / TẬT HÀNH]
    # =========================================================================
    "BV1gVU6ziEGB": {
        "synopsis": {
            "vi": "Quy trình Kuzunoha × Himiko chuyên trị [Tật Hành] (02:27 Top 1 • 4500 điểm): BẮT BUỘC giữ Tấn Công của Himiko thấp nhất toàn đội (<4450) và Senhime có Tấn Công >8000; Kannazuki bắt buộc mang bộ 2 Thận Khí Lâu chống choáng! Đặc quyền riêng Tật Hành: sẵn 1 tầng tốc nên ở vòng 6 Fujiwara mở Chiêu 3 xong CHỈ CẦN BẤM HỢP THỦ 1 LẦN rồi khóa Chiêu 2 treo máy tới cuối trận!",
            "en": "Dedicated [Swift] Kuzunoha × Himiko guide (02:27 Rank 1 • 4500 pts): Himiko MUST have the lowest ATK on the team (<4450) while Senhime has >8000 ATK; Kannazuki must wear 2-pc Shinkirou against stun! Swift perk: since Swift starts with 1 speed stack, in Round 6 Fujiwara casts Skill 3 + Co-Guard ONLY ONCE, then locks Skill 2 on Full Auto to the finish!",
            "zh": "极·蜃气楼【疾行】卑葛2分27秒4500登顶流程：务必保证卑弥呼全队最低攻（<4450）、千姬攻击>8000，神无月必带蜃气楼防肘击眩晕！疾行专属优势：自带1层加速，第六轮藤原开3后仅需合守1次即可锁2全程挂机！",
        },
        "subtitles": [
            cue(
                11,
                "Vòng 1 • Mở Màn Tật Hành",
                "Round 1 • Swift Opener",
                "第一轮 · 起手拉条",
                "Vòng 1: Shokurei khóa Hợp Thủ cả trận, Kannazuki & Senhime để Yêu Thuật. Kannazuki cấp Chiêu 3 cho Kuzunoha → Himiko (>252 tốc, Công <4450) dùng Chiêu 2 kéo Kuzunoha → Kuzunoha dùng Chiêu 2 kéo Fujiwara → Fujiwara bấm Chiêu 2 tọa địa.",
                "Round 1: lock Shokurei on Co-Guard all fight, leave Kannazuki & Senhime on Auto Skill. Kannazuki buffs Kuzunoha → Himiko (>252 SPD, <4450 ATK) Skill 2 pulls Kuzunoha → Kuzunoha Skill 2 pulls Fujiwara → Fujiwara casts Skill 2.",
                "第一轮（食灵全程锁合守，神无月千姬妖术）：神无月3技能给葛叶→最低攻卑弥呼2技能拉葛叶→葛叶2拉藤原→藤原2技能坐地。",
            ),
            cue(
                21,
                "Vòng 2 • Hợp Thủ & Mở Đại Chiêu",
                "Round 2 • Co-Guard & Kuzunoha Ult",
                "第二轮 · 插锤合守与开大",
                "Vòng 2: Boss đánh thường → Kuzunoha dùng Chiêu 2 kéo Fujiwara lần 2 (nếu Kannazuki <252 tốc thì kéo Kannazuki) → Kannazuki Chiêu 3 lên Fujiwara → Senhime cắm Chùy, Himiko bấm Hợp Thủ lần 1, Shokurei Hợp Thủ → Kuzunoha mở đại chiêu (Chiêu 3)!",
                "Round 2: Boss Basic Attacks → Kuzunoha Skill 2 pulls Fujiwara a 2nd time → Kannazuki buffs Fujiwara → Senhime plants Conch, Himiko casts Co-Guard #1, Shokurei Co-Guards → Kuzunoha casts Skill 3 ultimate!",
                "第二轮：BOSS普攻→葛叶2技能拉藤原→神无月3给藤原→千姬插锤、卑弥呼第1次合守、食灵合守→葛叶妖术开大！",
            ),
            cue(
                32,
                "Vòng 3 • Kuzunoha Soán Vị",
                "Round 3 • Kuzunoha Usurp",
                "第三轮 · 葛叶篡位藤原",
                "Vòng 3: Boss kẹp càng → Kannazuki Chiêu 3 lên Fujiwara → Himiko bấm Hợp Thủ lần 2 → Kuzunoha kích hoạt Soán Vị (Huyền Hóa) lên Fujiwara! Ngay lượt mới sau Soán Vị, Kuzunoha dùng Chiêu 2 kéo Fujiwara.",
                "Round 3: Boss claw slam → Kannazuki buffs Fujiwara → Himiko casts Co-Guard #2 → Kuzunoha triggers Usurp (Illusion) onto Fujiwara! On the immediate extra turn, Kuzunoha casts Skill 2 to pull Fujiwara.",
                "第三轮：BOSS大钳子→神无月3给藤原→卑弥呼第2次合守→葛叶篡位藤原！新回合葛叶立刻2技能拉藤原。",
            ),
            cue(
                42,
                "Vòng 4 • Khóa Himiko Kéo Kuzunoha",
                "Round 4 • Lock Himiko on Kuzunoha",
                "第四轮 · 卑弥呼合守后锁2",
                "Vòng 4: Boss kẹp càng → Himiko bấm Hợp Thủ lần 3 → Kuzunoha dùng Chiêu 2 kéo Fujiwara 2 nhịp → Himiko bấm Hợp Thủ lần 4 rồi chuyển sang khóa Kỹ Năng 2 và đặt Dấu Xanh cố định vào Kuzunoha!",
                "Round 4: Boss claw slam → Himiko casts Co-Guard #3 → Kuzunoha pulls Fujiwara twice with Skill 2 → Himiko casts Co-Guard #4, then locks Skill 2 with the Green Mark on Kuzunoha!",
                "第四轮：卑弥呼第3次合守→葛叶连续两次2拉藤原→卑弥呼第4次合守后切锁妖术2并绿标葛叶！",
            ),
            cue(
                53,
                "Vòng 5 • Đủ 10 Kiếm Vàng Mở AoE",
                "Round 5 • 10 Gold Swords AoE",
                "第五轮 · 满10剑切妖术",
                "Vòng 5 (Tôm Binh xuất hiện): Kuzunoha kéo Fujiwara đủ 10 thanh Kiếm Vàng trên đầu thì chuyển Kuzunoha sang khóa Yêu Thuật (AoE) → Fujiwara thả Cầm Nguyệt Tề Minh → Himiko kéo Kuzunoha quạt đại chiêu quét sạch Tôm Binh!",
                "Round 5 (Shrimp wave): once Kuzunoha reaches 10 Golden Swords overhead, lock Kuzunoha on Auto Skill (AoE) → Fujiwara casts Moontune Resonance → Himiko pulls Kuzunoha to wipe the Shrimp wave!",
                "第五轮：葛叶攒满头上10把金剑后切锁妖术→藤原开琴月齐鸣→卑弥呼2拉葛叶开大清场虾兵！",
            ),
            cue(
                69,
                "Vòng 6 • Đặc Quyền 1 Lần Hợp Thủ",
                "Round 6 • Only 1 Co-Guard Needed",
                "第六轮 · 疾行仅需1次合守",
                "Vòng 6 (Đặc quyền Tật Hành): sau đòn đánh 3 nhịp của Boss, Fujiwara mở Chiêu 3 tăng Công xong CHỈ CẦN BẤM HỢP THỦ ĐÚNG 1 LẦN (đủ 2 tầng tốc) → khóa Fujiwara ở Kỹ Năng 2 và treo máy Tự Động tới hết trận!",
                "Round 6 (Swift-only perk): after the boss's 3-hit combo, Fujiwara casts Skill 3 + Co-Guard ONLY ONCE (hitting 2 speed stacks) → lock Fujiwara on Skill 2 and leave on Full Auto to the end!",
                "第六轮（疾行专属）：BOSS三连击后藤原开3加攻，仅需放1次合守凑齐两层加速→随后藤原锁2全程挂机到底！",
            ),
            cue(
                105,
                "Pha Gương • Quét AoE Tự Động",
                "Mirror Phase • Auto AoE Sweep",
                "镜像阶段无脑群攻",
                "Vào Pha Gương: Kuzunoha quét sát thương diện rộng đều cả 5 Phân Thân nên tự động phá vỡ ảo ảnh chỉ trong 20 giây mà không cần dò gương thật/giả!",
                "Mirror Phase: Kuzunoha's AoE hits all 5 clones evenly, shattering the illusions automatically in ~20 seconds without guessing true/false mirrors!",
                "海市蜃楼镜像阶段：葛叶群体伤害平铺五只幻象，无需辨别真假自动光速击破！",
            ),
            cue(
                131,
                "Hạ Chìm Vô Hạn Hỏa • Về Đích",
                "Sinking Phase • Final Sprint",
                "下沉无限火冲刺",
                "Giai đoạn Hạ Chìm Vô Hạn Quỷ Hỏa: Himiko (>252 tốc) kéo Kuzunoha xả đại chiêu liên hoàn và kích nổ Thổ Tri Thù dứt điểm Boss.",
                "Infinite-Orb Sinking Phase: >252 SPD Himiko chain-pulls Kuzunoha for nonstop AoE bursts and Tsuchigumo detonations.",
                "下沉无限鬼火阶段：高速卑弥呼高频拉条葛叶连轰大招引爆土蜘蛛。",
            ),
            cue(
                157,
                "Tổng Kết 02:27 Top 1 & Bảng Ngự",
                "02:27 Rank 1 & Soul Panels",
                "2分27秒4500登顶与面板",
                "Cán đích siêu tốc 02:27 giành Top 1 và 4500 điểm hạng S (02:47–02:57 mở bảng Ngự Hồn Shokurei Phụng Hải Đồ, Himiko Bối Xuy Phường Công <4450 và Fujiwara gắn Khế Linh Tomb Guard 3 Cầm Nguyệt).",
                "Blistering 02:27 Rank-1 finish with 4500 S-rank points (02:47–02:57 shows Shokurei's Fenghaitu, <4450-ATK Shellblower Himiko, and Fujiwara's 3x Moontune Tomb Guard Bondling).",
                "2分27秒极速斩获第一名4500满分（片尾展示奉海图食灵、低攻贝吹坊卑弥呼及藤原3琴月镇墓兽配置）。",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [QIAOJIN / XẢO KÌNH]
    # =========================================================================
    "BV1Gb2Kz6ETn": {
        "synopsis": {
            "vi": "Quy trình Kuzunoha × Himiko cho từ tố [Xảo Kình] (150.37M • 4400–4500 điểm): giữ nguyên quy tắc Himiko (>252 tốc) có Tấn Công thấp nhất đội (<4450) và Senhime có Tấn Công >8000. Điểm khác biệt duy nhất so với Tật Hành: Xảo Kình không có sẵn tầng tốc nên sau khi đủ 10 Kiếm Vàng và Fujiwara mở Cầm Nguyệt, Fujiwara BẮT BUỘC BỒI ĐỦ 2 LẦN HỢP THỦ lấy 2 tầng tốc rồi mới khóa Kỹ Năng 2!",
            "en": "Kuzunoha × Himiko rotation for [Skillful] (150.37M • 4400–4500 pts): keep >252 SPD Himiko at the team's lowest ATK (<4450) and Senhime >8000 ATK. Single difference vs Swift: Skillful has no starting speed stack, so after 10 Golden Swords and Moontune, Fujiwara MUST CAST CO-GUARD TWICE for 2 speed stacks before locking Skill 2!",
            "zh": "极·蜃气楼【巧劲】卑葛1.50亿4400～4500通用流程：保持>252速卑弥呼全队最低攻（<4450）、千姬攻击>8000。与疾行唯一区别：巧劲无初始加速，攒满10剑且藤原开琴月后，藤原需补满2次合守拿齐两层加速再锁2挂机！",
        },
        "subtitles": [
            cue(
                11,
                "Vòng 1–2 • Kéo Lượt Khai Cuộc",
                "Rounds 1–2 • Opening Pulls",
                "开局拉条与铺垫",
                "Vào trận Xảo Kình: Shokurei khóa Hợp Thủ suốt trận, Kannazuki & Senhime để Yêu Thuật; Himiko (>252 tốc, Công <4450) dùng Chiêu 2 kéo Kuzunoha 1 nhịp rồi bấm Hợp Thủ, Kuzunoha dùng Chiêu 2 kéo Fujiwara 2 lần rồi mở đại chiêu.",
                "Skillful opener: lock Shokurei on Co-Guard, leave Kannazuki & Senhime on Auto Skill; >252 SPD Himiko (<4450 ATK) pulls Kuzunoha once with Skill 2 then Co-Guards, while Kuzunoha pulls Fujiwara twice then casts Skill 3.",
                "巧劲开局：食灵全程锁合守，神无月千姬妖术；最低攻卑弥呼首轮2拉葛叶后转合守，葛叶两次2拉藤原后开大。",
            ),
            cue(
                32,
                "Vòng 3 • Kuzunoha Soán Vị",
                "Round 3 • Kuzunoha Usurp",
                "葛叶篡位藤原",
                "Kuzunoha kích hoạt Soán Vị (Huyền Hóa) thế chỗ Fujiwara; ngay trong lượt mới sau Soán Vị, chuyển Kuzunoha về dùng Chiêu 2 kéo Fujiwara liên tục để tích Kiếm Vàng.",
                "Kuzunoha triggers Usurp (Illusion) onto Fujiwara; on her immediate extra turn, use Skill 2 repeatedly on Fujiwara to stack Golden Swords.",
                "葛叶触发篡位替代藤原，新回合立刻用2技能持续拉藤原叠金剑层数。",
            ),
            cue(
                48,
                "Tích Đủ 10 Thanh Kiếm Vàng",
                "Stack 10 Golden Swords",
                "攒满10把金剑",
                "Giữ nhịp Kuzunoha kéo Fujiwara cho tới khi trên đầu Kuzunoha đủ 10 thanh Kiếm Vàng; Himiko hoàn thành đủ 4 nhịp Hợp Thủ thì chuyển sang khóa Kỹ Năng 2 kéo Kuzunoha.",
                "Continue pulling Fujiwara until Kuzunoha displays 10 Golden Swords overhead; once Himiko finishes 4 Co-Guards, lock Himiko on Skill 2 targeting Kuzunoha.",
                "持续拉藤原直至葛叶头顶满10把金剑；卑弥呼补完4次合守后切锁二技能绿标葛叶。",
            ),
            cue(
                65,
                "Dọn Tôm Binh Bằng Đại Chiêu",
                "Clear Shrimp Wave",
                "切妖术清场虾兵",
                "Đàn Tôm Binh xuất hiện: chuyển Kuzunoha sang khóa Yêu Thuật (AoE) để quạt bay toàn bộ dàn Tôm Binh.",
                "Shrimp General wave spawns: switch Kuzunoha to Auto Skill (AoE) to sweep the adds clean.",
                "虾兵出场后将葛叶切为妖术群攻迅速清掉虾兵。",
            ),
            cue(
                86,
                "Xảo Kình • Bồi Đủ 2 Lần Hợp Thủ",
                "Skillful • Cast Co-Guard Twice",
                "巧劲专属 · 藤原补满2次合守",
                "Điểm mấu chốt của Xảo Kình: sau khi Fujiwara mở Cầm Nguyệt Tề Minh (01:25), Fujiwara BẮT BUỘC BẤM ĐỦ 2 LẦN HỢP THỦ (01:31 & 01:36) để lấy đủ 2 tầng tăng tốc rồi mới khóa Kỹ Năng 2 treo máy!",
                "Key Skillful rule: right after Fujiwara casts Moontune Resonance (01:25), Fujiwara MUST CAST CO-GUARD TWICE (01:31 & 01:36) to gain 2 speed stacks before locking Skill 2 on Auto!",
                "巧劲关键细节：藤原施放琴月齐鸣（01:25）后，必须连续放满2次合守（01:31与01:36）凑齐两层加速，再锁2技能挂机！",
            ),
            cue(
                112,
                "Pha Gương • Treo Máy Quét AoE",
                "Mirror Phase • Full Auto AoE",
                "镜像阶段全自动破幻象",
                "Vào Pha Gương trên chế độ Tự Động (Dấu Xanh Kuzunoha): sát thương diện rộng tự động phá vỡ ảo ảnh chỉ trong ~25 giây.",
                "Enter Mirror Phase on Full Auto (Green-Mark Kuzunoha): even AoE sweeps break the illusions automatically in ~25 seconds.",
                "全自动进入镜像阶段（绿标葛叶），群体爆发约25秒直接轰破幻象。",
            ),
            cue(
                144,
                "Hạ Chìm Vô Hạn Hỏa • Nước Rút",
                "Sinking Phase • 150M+ Burst",
                "下沉无限火冲刺1.5亿+",
                "Giai đoạn Hạ Chìm Vô Hạn Quỷ Hỏa: chấm Dấu Đỏ Bản Thể Boss để Kuzunoha xả liên hoàn kết hợp nổ Thổ Tri Thù vượt mốc 150.37M.",
                "Infinite-Orb Sinking Phase: Red-Mark the main boss body as Kuzunoha chains AoE nukes and Tsuchigumo pops past 150.37M.",
                "下沉无限火阶段红标本体，葛叶高频群攻引爆土蜘蛛冲上1.50亿+。",
            ),
            cue(
                183,
                "Tổng Kết 02:58 • 150.37M",
                "02:58 Result • 150.37M",
                "2分58秒1.50亿结算",
                "Hoàn thành trận đấu trong 02:58 với 150.37M sát thương — đạt mốc 4400–4500 điểm ổn định trên xe sớm.",
                "Cleared in 02:58 with 150.37M total damage — securing a consistent 4400–4500 score in early fast lobbies.",
                "耗时2分58秒打出1亿5037万伤害，早班快车稳拿4400+高分。",
            ),
        ],
    },
    # =========================================================================
    # TUESDAY (T3) — ULTRA SHINKIROU [YISUI / DỄ VỠ]
    # =========================================================================
    "BV1L3sz6vERM": {
        "synopsis": {
            "vi": "Quy trình bán treo máy Kuzunoha × Himiko cho từ tố [Dễ Vỡ] (131.02M Top 1 • 4500 điểm): LƯU Ý SỐNG CÒN — từ tố Dễ Vỡ miễn nhiễm hoàn toàn sát thương gián tiếp (Thổ Tri Thù = 0 sát thương!), do đó Kuzunoha BẮT BUỘC đổi bộ 2 món sang Hoang Khô Lâu (Ẩn Niệm / Cuồng Cốt + Hoang Khô Lâu)! Giữ nguyên Himiko (>252 tốc) Công thấp nhất đội (<4450) và Senhime Công >8000.",
            "en": "Semi-auto Kuzunoha × Himiko guide for [Fragile] (131.02M Rank 1 • 4500 pts): CRITICAL RULE — Fragile is 100% immune to indirect damage (Tsuchigumo deals 0 DMG!), so Kuzunoha MUST swap her 2-piece boss Soul to Odokuro (Possessor / Kyokotsu + Odokuro)! Keep >252 SPD Himiko at lowest team ATK (<4450) and Senhime >8000 ATK.",
            "zh": "极·蜃气楼【易碎】半挂机卑葛1.31亿第一4500分流程：核心铁律——易碎词缀免疫间接伤害（土蜘蛛=0伤害！），因此葛叶两件套必须换成荒骷髅（隐荒/狂荒）！保持>252速卑弥呼全队最低攻（<4450）、千姬攻击>8000。",
        },
        "subtitles": [
            cue(
                7,
                "Lưu Ý Sống Còn • Đổi Hoang Khô Lâu",
                "Critical Rule • Use Odokuro",
                "易碎铁律 · 必换荒骷髅",
                "Từ tố Dễ Vỡ miễn nhiễm sát thương gián tiếp (Thổ Tri Thù = 0 sát thương!), nên Kuzunoha bắt buộc mang Ẩn Niệm / Cuồng Cốt + Hoang Khô Lâu! Đầu trận Shokurei khóa Hợp Thủ, Kannazuki & Senhime để Yêu Thuật.",
                "Fragile is immune to indirect damage (Tsuchigumo = 0 DMG!), so Kuzunoha MUST run Possessor / Kyokotsu + Odokuro! Lock Shokurei on Co-Guard and leave Kannazuki & Senhime on Auto Skill.",
                "易碎词缀免疫间接伤害（土蜘蛛零伤），葛叶必须带隐荒或狂荒！开局食灵全程锁合守，神无月与千姬开妖术。",
            ),
            cue(
                19,
                "Vòng 1–3 • Kéo Lượt & Soán Vị",
                "Rounds 1–3 • Pull & Usurp",
                "拉条铺垫与篡位",
                "Himiko (>252 tốc, Công thấp nhất đội) dùng Chiêu 2 kéo Kuzunoha lượt đầu rồi chuyển sang Hợp Thủ; Kuzunoha dùng Chiêu 2 kéo Fujiwara tích nhịp và kích hoạt Soán Vị (Huyền Hóa) lúc 00:31.",
                ">252 SPD Himiko (lowest team ATK) pulls Kuzunoha on Turn 1 then switches to Co-Guard; Kuzunoha pulls Fujiwara and triggers Usurp (Illusion) onto Fujiwara at 00:31.",
                "最低攻卑弥呼首轮2拉葛叶后切合守；葛叶2技能拉藤原并在00:31完成篡位。",
            ),
            cue(
                43,
                "Tích Đủ 10 Thanh Kiếm Vàng",
                "Stack 10 Golden Swords",
                "叠满10把金剑",
                "Sau Soán Vị, Kuzunoha liên tục dùng Chiêu 2 kéo Fujiwara cho tới khi tích đủ 10 thanh Kiếm Vàng trên đầu; Himiko hoàn tất Hợp Thủ thì khóa lại Kỹ Năng 2 kéo Kuzunoha.",
                "Post-Usurp, Kuzunoha pulls Fujiwara with Skill 2 until 10 Golden Swords are stacked; once Himiko completes her Co-Guards, lock Himiko on Skill 2 targeting Kuzunoha.",
                "篡位后葛叶持续2拉藤原直至攒满10把金剑；卑弥呼合守完毕后切锁二技能绿标葛叶。",
            ),
            cue(
                61,
                "Dọn Tôm Binh & Bồi Hợp Thủ",
                "Clear Shrimp & Fujiwara Speed",
                "清虾兵与藤原合守挂机",
                "Tôm Binh xuất hiện: chuyển Kuzunoha sang Yêu Thuật (Dấu Xanh Kuzunoha) quét sạch Tôm Binh; Fujiwara mở Cầm Nguyệt Tề Minh + bồi Hợp Thủ lấy tốc rồi khóa Kỹ Năng 2 vào chế độ treo máy!",
                "Shrimp wave arrives: switch Green-Marked Kuzunoha to Auto Skill to wipe the adds; Fujiwara casts Moontune + Co-Guards for speed stacks, then locks Skill 2 for hands-free Auto!",
                "虾兵入场后葛叶切妖术绿标清场；藤原放完琴月与合守叠速后锁2技能进入全自动挂机！",
            ),
            cue(
                109,
                "Pha Gương • Hoang Khô Lâu Nổ Trực Diện",
                "Mirror Phase • Direct AoE Burst",
                "镜像阶段直伤速破",
                "Vào Pha Gương trên chế độ Tự Động: bộ 2 Hoang Khô Lâu khuếch đại thẳng sát thương trực diện giúp Kuzunoha phá tan ảo ảnh cực nhanh lúc 02:13.",
                "Mirror Phase on Full Auto: 2-piece Odokuro boosts direct AoE damage so Kuzunoha shatters the illusions cleanly by 02:13.",
                "全自动进入镜像阶段：荒骷髅高额直伤加成让葛叶于02:13迅速轰破幻象。",
            ),
            cue(
                139,
                "Hạ Chìm Vô Hạn Hỏa • Về Đích",
                "Sinking Phase • 131M+ Sprint",
                "下沉无限火冲上1.31亿",
                "Giai đoạn Hạ Chìm Vô Hạn Quỷ Hỏa: Himiko kéo Kuzunoha xả đại chiêu liên hoàn đẩy tổng sát thương vượt mốc 131.02M.",
                "Infinite-Orb Sinking Phase: Himiko chain-pulls Kuzunoha for nonstop direct AoE nukes climbing past 131.02M.",
                "下沉无限鬼火阶段：卑弥呼高频拉条葛叶直伤轰炸冲破1.31亿。",
            ),
            cue(
                187,
                "Tổng Kết 131.02M Top 1 & Bảng Ngự",
                "131.02M Rank 1 & Support Panels",
                "1.31亿断层第一与面板",
                "Kết thúc sau 03:04 đạt 131.02M sát thương — độc chiếm Top 1 bỏ xa hạng 2 hơn 11M với 4500 điểm hạng S (03:25–03:28 mở bảng Ngự Hồn Kannazuki Luân Nhập Đạo + Thận Khí Lâu tốc 235 và Senhime Công >8000).",
                "Cleared in 03:04 with 131.02M damage — Rank 1 by over 11M with a full 4500 S-rank score (03:25–03:28 shows 235-SPD Soultaker+Shinkirou Kannazuki and >8000-ATK Senhime).",
                "耗时3分04秒砍下1亿3102万断层第一4500满分（片尾展示235速轮入道蜃气楼神无月与>8000攻千姬面板）。",
            ),
        ],
    },
}


def validate_all():
    for bvid, entry in MON_TUE_THEATERS.items():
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
            if bvid in MON_TUE_THEATERS:
                vt = MON_TUE_THEATERS[bvid]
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
                if bvid in MON_TUE_THEATERS:
                    vt = MON_TUE_THEATERS[bvid]
                    tm["video_streams"] = {
                        "1080p": f"{REL_BASE}/{bvid}_1080p.mp4",
                        "720p": f"{REL_BASE}/{bvid}_720p.mp4",
                    }
                    tm["video_synopsis"] = vt["synopsis"]
                    tm["video_subtitles"] = vt["subtitles"]
                    patched += 1

    assert patched == 8, f"Expected to patch 8 Mon+Tue teams, got {patched}"

    with open(PUB_HUB, "w", encoding="utf-8") as f:
        json.dump(hub, f, ensure_ascii=False, indent=2)
    shutil.copy2(PUB_HUB, DAT_HUB)
    print(f"[OK] Injected 1080p/720p streams & trilingual timestamped actions into {patched} Monday + Tuesday Encounter Boss videos.")


if __name__ == "__main__":
    main()
