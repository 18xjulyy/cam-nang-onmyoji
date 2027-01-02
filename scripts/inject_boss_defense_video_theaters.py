# -*- coding: utf-8 -*-
"""
Injects untouched 1080p & 720p GitHub Release `video_streams`, trilingual `video_synopsis`,
and frame-accurate timestamped `video_subtitles` (with 100% original Shikigami & Onmyoji names,
0% song lyrics, 0% co-op player nicknames, and 100% pure single-language VI / EN / ZH)
into all 8 Boss Defense videos across `public/data/boss_defense_i18n.json` and `public/boss_defense_data.js`.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "public", "data", "boss_defense_i18n.json")
JS_PATH = os.path.join(ROOT, "public", "boss_defense_data.js")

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


VIDEO_THEATERS = {
    "BV1f2jH6MEyL": {
        "synopsis": {
            "vi": "Thực chiến 1 đội hình duy nhất treo máy xuyên suốt cả 3 đợt Boss Defense Thứ Bảy (Black Ghost → Greedy Tesso → Hungry Nen) không đổi Ngự Hồn. Lưu ý duy nhất: đầu ải Greedy Tesso chấm Dấu Đỏ 1 lần vào Đại Thiết Thử chính giữa.",
            "en": "Full 3-wave Saturday Boss Defense run using a single Full-Auto preset across Black Ghost, Greedy Tesso, and Hungry Nen with zero Soul swapping. Only manual input: Red-Mark the main Greedy Tesso in the center at the start of Wave 2.",
            "zh": "周六首领退治一套阵容全自动连打三波首领（冥界小鬼 → 铁鼠 → 年兽）零换御魂实录。唯一细节：铁鼠关卡开场红标一次中间的大铁鼠即可。",
        },
        "subtitles": [
            cue(
                1,
                "Chuẩn bị",
                "Prep",
                "集结准备",
                "Mở sảnh tập kết Boss Defense Thứ Bảy — dùng 1 đội hình duy nhất treo máy xuyên suốt cả 3 Boss liên tiếp không cần đổi Ngự Hồn.",
                "Saturday Boss Defense assembly lobby — running a single Full-Auto lineup straight through all 3 consecutive bosses with zero Soul swaps.",
                "进入周六首领退治集结大厅——采用单套阵容全程挂机连打三波首领，无需中途更换御魂。",
            ),
            cue(
                9,
                "Ải 1 • Black Ghost",
                "Wave 1 • Black Ghost",
                "第一波 · 冥界小鬼",
                "Vào trận Black Ghost: vị trí hồi lửa/hỗ trợ chỉ cần chọn 1 trong 2 giữa Inaba Kaguya hoặc SP Ebisu (giữ nguyên dùng chung với ải Greedy Tesso).",
                "Entering Black Ghost: run either Inaba Kaguya or SP Ebisu in the orb/buffer slot (shared directly with the Greedy Tesso wave).",
                "第一波迎战冥界小鬼：因幡辉夜姬和SP惠比寿只需要带其中一个，与铁鼠关卡直接共用。",
            ),
            cue(
                14,
                "Nối Người Rơm",
                "Straw Doll",
                "草人连线",
                "Ushi no Toki nối Người Rơm, Izanami phá giáp và gắn Hủy Diệt cho chủ lực, SP Enmusubi kéo lượt liên hoàn trên chế độ Tự Động.",
                "Ushi no Toki links Straw Doll while Izanami shreds DEF and grants Destruction, letting SP Enmusubi chain-pull the carry on Full Auto.",
                "丑时之女连上草人，伊邪那美破防并赋予主C毁灭，纺愿缘结神全自动拉条连动。",
            ),
            cue(
                19,
                "Mốc 70% Máu",
                "70% HP Split",
                "70%血量分身",
                "Black Ghost tách 5 phân thân ở mốc 70% máu — sát thương dồn qua Người Rơm giúp dọn gọn lên mốc 6.11M trước khi chuyển ải.",
                "Black Ghost splits into 5 clones at 70% HP — Straw Doll funneling pushes damage cleanly to 6.11M as the wave wraps up.",
                "冥界小鬼70%血量分裂分身，依靠草人传导高额爆发迅速打满611.7万进入下一关。",
            ),
            cue(
                33,
                "Ải 2 • Greedy Tesso",
                "Wave 2 • Greedy Tesso",
                "第二波 · 铁鼠",
                "Sang ải Greedy Tesso: vừa vào trận cần chấm Dấu Đỏ 1 lần vào con Greedy Tesso lớn đứng chính giữa để Người Rơm và chủ lực khóa chuẩn mục tiêu.",
                "Entering Greedy Tesso: Red-Mark the main Greedy Tesso in the center right at the start so Straw Doll and your carry lock onto the boss.",
                "第二波铁鼠开场需要红标一下中间的大铁鼠，确保草人与主C火力精准锁定本体。",
            ),
            cue(
                41,
                "Xả Sát Thương",
                "AoE Burst",
                "疾风连轰",
                "Chủ lực nhận Tật Phong từ Kagura và kết duyên từ SP Enmusubi quét toàn sân quái, đẩy tổng sát thương vọt lên 17.58M.",
                "Kagura's Channel: Storm and SP Enmusubi's turn-advance fuel back-to-back AoE sweeps, surging total damage to 17.58M.",
                "主C吃神乐疾风与纺愿缘结神拉条连续群攻清场，累计伤害飙升至1758.1万。",
            ),
            cue(
                55,
                "Ải 3 • Hungry Nen",
                "Wave 3 • Hungry Nen",
                "第三波 · 年兽",
                "Bước vào ải cuối Hungry Nen: giữ nguyên chế độ Tự Động, Ushi no Toki tự động cắm Người Rơm thẳng vào Hungry Nen.",
                "Entering the final wave against Hungry Nen: leave Full Auto untouched as Ushi no Toki links Straw Doll straight onto Hungry Nen.",
                "第三波进入饥饿的年兽：保持全自动挂机，丑时之女自动将草人连在年兽本体上。",
            ),
            cue(
                63,
                "Dồn Kết Liễu",
                "Final Burst",
                "收尾爆发",
                "Kagura nhường lượt Tật Phong giúp chủ lực xả 2 đợt chiêu cuối liên tiếp trước khi Hungry Nen kịp đóng băng đội hình.",
                "Kagura grants Channel: Storm for a double ultimate burst before Hungry Nen can freeze the team.",
                "神乐疾风再动主C连轰两轮大招，在年兽冰冻控制生效前抢满收尾伤害。",
            ),
            cue(
                71,
                "Tổng Kết Top 1",
                "Rank 1 Result",
                "结算登顶",
                "Hoàn thành trọn 3 đợt Boss Defense trong 01:39 — đạt 22.49M sát thương đứng Top 1 Âm Dương Liêu chỉ với 1 đội treo máy.",
                "All 3 Boss Defense waves cleared in 01:39 — finishing Rank 1 in the Guild with 22.49M total damage on a single Auto team.",
                "总耗时1分39秒通关三波首领退治——单队挂机砍下2249.2万伤害稳居寮内第一。",
            ),
        ],
    },
    "BV1NH4y1f71y": {
        "synopsis": {
            "vi": "Minh họa bảng chỉ số Amaterasu quốc dân đánh Boss Hội dài hơi cùng nhịp vận hành dây liên kết Sao Chép và chống khống chế: Amaterasu 100% Chí Mạng (~275% STCM, Công cao nhất đội) đi kèm Izanami phá giáp và hỗ trợ giải hiệu ứng (Cộng Tiềm hoặc Yao Bikuni khóa Dự Tri).",
            "en": "Showcases the staple Amaterasu Guild Boss stat benchmark, 2-turn Damage Copy link rhythm, and anti-CC sustain: 100% CRIT (~275% CRIT DMG, #1 ATK) Amaterasu paired with Izanami DEF shred and cleanse/heal support (Merrow or Yao Bikuni Starlight).",
            "zh": "展示国民天照长线首领面板参考、双回合神光连线控火节奏与驱散续航细节：满暴高爆伤一攻天照配合伊邪那美破防及共潜/八百比丘尼预知防控。",
        },
        "subtitles": [
            cue(
                4,
                "Chỉ Số Amaterasu",
                "Amaterasu Stats",
                "天照面板",
                "Bảng chỉ số mẫu cho Amaterasu chủ lực đánh Boss Hội: Công / Công / ST Chí Mạng (100% Chí Mạng, ~275% STCM, Tấn Công cao nhất toàn đội).",
                "Benchmark Guild Boss stats for main carry Amaterasu: ATK / ATK / CRIT DMG (100% CRIT, ~275% CRIT DMG, Highest ATK on the team).",
                "高面板主C天照属性展示：攻/攻/暴伤满暴约275%爆伤，全队第一高攻稳定吃先机增益。",
            ),
            cue(
                8,
                "Giải Khống Chế",
                "Anti-CC & Sustain",
                "驱散与续航",
                "Khi gặp Boss Hội có đòn đóng băng/khống chế (như Hungry Nen), ưu tiên trang bị Cộng Tiềm trên hỗ trợ hoặc dùng Yao Bikuni khóa Dự Tri (3 Dự Tri) để vừa giải khống vừa hồi máu khi chí mạng.",
                "Against Guild Bosses with freeze or stun CC (such as Hungry Nen), run Merrow on a fast support or lock Yao Bikuni on Starlight (3x Starlight) for cleanse plus CRIT healing.",
                "应对带控制的首领（如年兽冰冻）时，推荐辅助携带共潜或阴阳师选用3预知八百比丘尼兼顾驱散与暴击回血。",
            ),
            cue(
                27,
                "Nhịp Dây Sao Chép",
                "Copy Link Rhythm",
                "连线与控火",
                "Dây liên kết Sao Chép từ đại chiêu của Amaterasu duy trì trong 2 hiệp — khi dùng Cuồng Cốt nên đi kèm Senhime + Inaba Kaguya để luôn giữ đầy thanh Quỷ Hỏa.",
                "Amaterasu's Divine Light copy link lasts for 2 turns — pair Kyokotsu Amaterasu with Senhime + Inaba Kaguya to keep your Orb bar topped up every turn.",
                "天照大招连线可持续两回合——携带狂骨时搭配千姬与因幡辉夜姬即可全程保持满火高增伤。",
            ),
            cue(
                39,
                "Izanami Hủy Diệt",
                "Izanami Synergy",
                "那美破防配合",
                "Izanami trừ giáp và gắn Hủy Diệt lên Amaterasu giúp mỗi nhịp Thần Quang kích nổ thêm sát thương sao chép liên hoàn.",
                "Izanami applies DEF shred and Destruction onto Amaterasu, amplifying every Divine Light sweep and copied follow-up burst.",
                "伊邪那美破防并赋予天照毁灭印记，大幅放大天照每轮大招与连线复制伤害。",
            ),
            cue(
                58,
                "Giai Đoạn Phân Thân",
                "Split Phase",
                "分身阶段注意",
                "Khi Boss chuyển giai đoạn triệu hồi phân thân: chú ý ở Black Ghost mốc 70% máu (5 Hắc Bao Tử) phải tạm chuyển Amaterasu sang Đánh Thường để không kích hoạt hồi máu ngược!",
                "During boss clone phases: remember on Black Ghost's 70% HP split (5 Black Buns) to toggle Amaterasu to Basic Attack until the split clears so AoE hits never heal the boss!",
                "首领召唤分身阶段提示：在首领退治打冥界小鬼70%血黑包子分身时，务必将天照临时切普攻防止群攻回血！",
            ),
            cue(
                69,
                "Khóa Kỹ Năng",
                "Skill Lock",
                "锁定技能挂机",
                "Khóa cố định kỹ năng tăng sát thương cho Âm Dương Sư và Kỹ Năng 2 cho Inaba Kaguya để đội hình tự động duy trì sát thương ổn định.",
                "Lock your Onmyoji's buff skill and Inaba Kaguya's Skill 2 so the team sustains peak automated damage through the second half.",
                "锁定阴阳师增益技能与因幡辉夜姬二技能，后半程即可稳定自动循环输出。",
            ),
            cue(
                104,
                "Tổng Kết",
                "Summary",
                "实战总结",
                "Tổng kết: tận dụng nguyên bộ Ngự Hồn Amaterasu dùng hàng ngày ở Phùng Ma vẫn dễ dàng càn quét hạng cao trong các hoạt động Boss Hội.",
                "Summary: reusing your everyday Encounter Amaterasu Soul set still secures top-tier Guild Boss rankings with zero extra investment.",
                "总结：直接复用日常逢魔天照御魂预设，无需额外投资2026新卡也能轻松拿下寮内前列奖励。",
            ),
        ],
    },
    "BV1gHtKecEGs": {
        "synopsis": {
            "vi": "Tổ hợp 6 thức thần xoay quanh SP Ebisu × Izanami (>260.1 tốc, Công số 2): 4 hỗ trợ giữ nguyên 100%, đánh Greedy Tesso dùng Amaterasu (127 tốc, Công số 1), đánh Black Ghost & Hungry Nen đổi đúng ô đó sang Susanoo (127 tốc). Phù hợp Hội đánh từ 1 phút 40 giây trở lên; nhớ chỉnh sẵn khóa kỹ năng ở Daruma trước giờ mở Boss!",
            "en": "6-Shikigami zero-conflict system built around SP Ebisu × >260.1 SPD Izanami (#2 ATK): 4 supports never change—slot Amaterasu (127 SPD, #1 ATK) on Greedy Tesso, and swap that single slot to Susanoo (127 SPD) on Black Ghost & Hungry Nen. Ideal for Guilds clearing in ≥1m40s; pre-set skill locks on Daruma before Boss Defense starts!",
            "zh": "SP晨晖惠比寿 × >260.1速二攻那美6式神零冲突体系：四辅助固定不动，铁鼠上127速镇土天照，冥界小鬼与年兽仅需把天照位换成127速镇土须佐（适用≥1分40秒寮，开战前务必先打达摩锁好技能！）。",
        },
        "subtitles": [
            cue(
                10,
                "Khung 6 Tướng",
                "6-Hero Core",
                "6式神体系",
                "Giới thiệu tổ hợp 6 thức thần xoay quanh SP Ebisu đánh trọn Boss Defense: 4 hỗ trợ dùng chung 100%, chỉ đổi 1 ô chủ lực giữa Susanoo và Amaterasu.",
                "6-Shikigami Boss Defense core featuring SP Ebisu: 4 supports stay identical across all waves while swapping 1 carry slot between Susanoo and Amaterasu.",
                "单SP惠比寿6式神首领退治体系：四名辅助完全共用，仅在须佐之男与天照之间切换一个输出位。",
            ),
            cue(
                15,
                "Ải 1 • Black Ghost",
                "Wave 1 • Black Ghost",
                "第一波 · 冥界小鬼",
                "Đánh Black Ghost & Hungry Nen dùng đội Izanami + SP Ebisu + Susanoo + Inaba Kaguya + SP Shuten: đặt Dấu Xanh Susanoo, Izanami khóa Chiêu 2, Kagura khóa Tật Phong, SP Ebisu & SP Shuten khóa Đánh Thường.",
                "For Black Ghost & Hungry Nen, run Izanami + SP Ebisu + Susanoo + Inaba Kaguya + SP Shuten: Green-Mark Susanoo, lock Izanami Skill 2, Kagura Storm, and SP Ebisu + SP Shuten Basic Attack.",
                "年兽与冥界小鬼用美惠须因吞：绿标须佐，那美锁2技能，神乐锁疾风，SP惠比寿与鬼吞全程锁普攻。",
            ),
            cue(
                20,
                "Mẹo Khóa Trước Giờ",
                "Pre-Lock Tip",
                "开打前锁技能",
                "Quan trọng: trước giờ mở Boss Defense bắt buộc vào đánh thử Daruma để chỉnh sẵn khóa kỹ năng — vào trận mới chỉnh tay sẽ không kịp!",
                "Crucial tip: enter a Daruma practice fight before Boss Defense starts to pre-save all skill locks — toggling skills mid-raid wastes precious seconds!",
                "开打前一定要先去打武士达摩预设好锁定技能，正式开打后再切技能就来不及了！",
            ),
            cue(
                25,
                "Nhịp Thiên Uy Kép",
                "Double Susanoo",
                "双轮天威与土蜘蛛",
                "Izanami (>260.1 tốc) kéo Susanoo (127 tốc) vượt qua Kagura (128 tốc) bắn liền 2 đợt Thiên Uy; lưu ý muốn nổ trọn độc Thổ Tri Thù cần Hội đánh từ 1 phút 40 giây trở lên.",
                "Izanami (>260.1 SPD) pulls 127 SPD Susanoo ahead of 128 SPD Kagura for back-to-back ultimates; note that Tsuchigumo poison needs ≥1m40s total raid duration to detonate fully.",
                "那美拉起须佐超车神乐连放两次大招；若寮退治快于1分半，第二次大招与土蜘蛛伤害可能来不及结算。",
            ),
            cue(
                35,
                "Ải 2 • Greedy Tesso",
                "Wave 2 • Greedy Tesso",
                "第二波 · 铁鼠",
                "Sang ải Greedy Tesso: chỉ cần đổi ô Susanoo thành Amaterasu, đặt Dấu Xanh vào Amaterasu và chấm Dấu Đỏ vào Greedy Tesso chính giữa.",
                "Switching to Greedy Tesso: swap Susanoo for Amaterasu, Green-Mark Amaterasu, and Red-Mark the main Greedy Tesso.",
                "铁鼠阵容只需将须佐换成天照，开场绿标天照、红标大铁鼠即可。",
            ),
            cue(
                45,
                "1 Vòng 7.00M",
                "7.00M Per Cycle",
                "单波700万爆发",
                "Riêng 1 chu kỳ ra đòn ở Black Ghost gây tới 7.00M sát thương (nếu Boss bốc hơi quá nhanh sẽ bị lố sát thương chưa kịp tổng kết).",
                "A single rotation on Black Ghost outputs 7.00M damage (in ultra-fast lobbies the boss may die before Tsuchigumo ticks finish).",
                "冥界小鬼单波即可打出700万伤害（快寮打太快会导致部分土蜘蛛结算变成无效伤害）。",
            ),
            cue(
                50,
                "Công Số 2 & Thận Khí Lâu",
                "#2 ATK & Shinkirou",
                "二攻连线与蜃气楼",
                "Izanami giữ Tấn Công cao thứ 2 toàn đội để ăn dây sao chép của Amaterasu; vòng 3 Izanami mở chiêu giúp nổ Thổ Tri Thù lên quái nhiều máu. Greedy Tesso có AoE gây choáng nên Izanami rất nên mang bộ 2 Thận Khí Lâu!",
                "Izanami holds #2 highest ATK to receive Amaterasu's copy tether; Greedy Tesso has an AoE stun, so equipping 2-piece Shinkirou on Izanami prevents CC disruptions!",
                "那美攻击全队第二吃天照连线并引爆高血小怪土蜘蛛；大铁鼠AOE带眩晕，那美最好带蜃气楼两件套防控。",
            ),
            cue(
                69,
                "Ải 3 • Hungry Nen",
                "Wave 3 • Hungry Nen",
                "第三波 · 年兽",
                "Sang ải Hungry Nen: đổi Amaterasu về lại Susanoo, thao tác giữ nguyên y hệt ải Black Ghost.",
                "Entering Hungry Nen: swap Amaterasu back to Susanoo with the exact same locks as Black Ghost.",
                "打年兽将天照换回须佐之男，操作与冥界小鬼完全一致。",
            ),
            cue(
                84,
                "Nổ Độc Thổ Tri Thù",
                "Tsuchigumo Pop",
                "年兽结算土蜘蛛",
                "Hungry Nen trụ lâu hơn nên kịp tổng kết trọn vẹn sát thương nổ Thổ Tri Thù, cán đích Top 2 Hội (17.92M chỉ trong 85 giây; Hội ≥1m40s đạt 22M–25M+).",
                "Hungry Nen survives long enough for Tsuchigumo poison to detonate cleanly, wrapping up at 17.92M in an 85s lobby (22M–25M+ in ≥1m40s Guilds).",
                "年兽血量充足可完整结算土蜘蛛炸伤，85秒快寮砍下1792万（1分40秒以上寮稳定2000万+）。",
            ),
            cue(
                99,
                "Trục Tốc Chuẩn",
                "Speed Formula",
                "核心配速公式",
                "Công thức trục tốc: Izanami Ngự Lẻ (>2 lần tốc chủ lực, >260.1) > SP Ebisu Đồ Phật + Thổ Tri Thù (>157.4) > Amaterasu / Susanoo Trấn Mộ Thú + Thổ Tri Thù (127) > Kagura Tật Phong (128) > Inaba Kaguya Ngự Lẻ & SP Shuten Hỏa Linh (<126).",
                "Speed formula: Broken-SPD Izanami (>2x carry SPD, >260.1) > Nuribotoke+Tsuchigumo SP Ebisu (>157.4) > Tomb Guard+Tsuchigumo Amaterasu / Susanoo (127) > Storm Kagura (128) > Broken Inaba Kaguya & Azure Basan SP Shuten (<126).",
                "配速公式：散件那美（>输出2倍速且>260.1）> 涂土SP惠比寿（>157.4）> 镇土天照/须佐 > 神乐疾风（128）> 散件因幡、火灵鬼吞（<126）。",
            ),
            cue(
                109,
                "Khế Linh & Thứ Tự Công",
                "Bondling & ATK",
                "攻击排序与契灵",
                "Amaterasu / Susanoo Tấn Công số 1 toàn đội, Izanami Tấn Công số 2; Khế Linh dùng Tomb Guard hoặc Ibaraki Ball có ấn 3 Tật Phong; Inaba Kaguya tối đa ST Chí Mạng.",
                "Amaterasu / Susanoo holds #1 ATK and Izanami holds #2 ATK; run a 3x Storm Tomb Guard or Ibaraki Ball Bondling; maximize CRIT DMG on Inaba Kaguya.",
                "天照/须佐攻击全队最高、那美攻击第二，契灵带3疾风镇墓兽或茨球，因幡极限爆伤。",
            ),
            cue(
                119,
                "Chỉ Số SP Ebisu",
                "SP Ebisu Specs",
                "SP惠比寿配置",
                "SP Ebisu yêu cầu Kỹ Năng 2 từ cấp 4 trở lên, tốc >157.4 (có thể lên 100% Chí Mạng để phụ thêm sát thương đánh thường).",
                "SP Ebisu needs Skill 2 at Lv.4+ and SPD >157.4 (optionally build 100% CRIT to add extra chip damage on Basic Attacks).",
                "SP惠比寿二技能≥4级、速度>157.4即可，有条件可满暴堆输出补充普攻伤害。",
            ),
            cue(
                133,
                "Bảng Đổi Tốc Izanami",
                "Izanami Speed Chart",
                "那美超车速表",
                "Bảng quy đổi tốc Izanami để chủ lực tự vượt Kagura 128: Izanami 260.1 → chủ lực 127 tốc; 264.4 → 126 tốc; 269.0 → 125 tốc; 273.7 → chủ lực chỉ cần 124 tốc! Làm ngự Amaterasu trước rồi mới ghép bộ Susanoo.",
                "Izanami speed breakpoints to pull carry past 128 Kagura: 260.1 Izanami → 127 carry; 264.4 → 126 carry; 269.0 → 125 carry; 273.7 → 124 carry! Build Amaterasu's Soul set first, then Susanoo's.",
                "那美超车对照：260.1美配127输出、264.4美配126输出、269美配125输出、273.7美仅需124输出；先做天照御魂再做须佐避免冲突。",
            ),
        ],
    },
    "BV1qiu36SEAR": {
        "synopsis": {
            "vi": "Kỷ lục 79 giây 24.74M Top 1 Boss Defense: ải Greedy Tesso dùng SP Suzuka (>150, Đạo Hà Tuệ Tiễn, STCM số 1) + Yorimitsu (142 tốc, Moon Rabbit, khóa Quỷ Thần Chi Sách trừ 175 Thủ lên quái 176 Thủ, bắt buộc tháo Kiếm Chi Lũy!) + Amaterasu + Himiko + Shokurei + Omoikane/Inaba; ải Black Ghost & Hungry Nen dùng Ushi no Toki + Magatsuhi (Đạo Hà Tuệ Tiễn) + Susanoo (>150.3) + Kagura (Moon Rabbit).",
            "en": "79-second 24.74M Rank-1 Boss Defense record: Greedy Tesso runs buffed SP Suzuka (>150, Prosperity Arrow, #1 CRIT DMG) + Yorimitsu (142 SPD, Moon Rabbit, lock Weaponized Demon for -175 DEF vs 176 DEF mobs, unequip Fortress of Blades!) + Amaterasu + Himiko + Shokurei + Omoikane/Inaba; Black Ghost & Hungry Nen run Ushi no Toki + Magatsuhi (Prosperity Arrow) + Susanoo (>150.3) + Kagura (Moon Rabbit).",
            "zh": "79秒2474万登顶首领退治纪录：铁鼠采用加强版SP铃鹿（>150速涂佛稻荷穗箭，全队最高爆伤）+142速源赖光（月魔兔锁鬼神之策减175防，卸剑之垒）+天照+卑弥呼+食灵+思金神/因幡；冥界小鬼与年兽采用丑女+稻荷穗箭祸津神+须佐（>150.3速）+疾风神乐。",
        },
        "subtitles": [
            cue(
                9,
                "Mở Đầu",
                "Intro",
                "开篇导览",
                "Giáo án đua Top 1 Boss Defense mới nhất sau khi SP Suzuka được tăng sức mạnh — đạt kỷ lục 24.74M sát thương trong 79 giây.",
                "Latest Rank-1 Boss Defense speed-scoring guide featuring buffed SP Suzuka — hitting 24.74M damage in just 79 seconds.",
                "SP铃鹿御前加强后最新首领退治抢伤攻略——79秒狂砍2474万伤害断层登顶。",
            ),
            cue(
                13,
                "Ải 1 • Black Ghost",
                "Wave 1 • Black Ghost",
                "第一波 · 冥界小鬼",
                "Ở Black Ghost & Hungry Nen: sử dụng đội Ushi no Toki + Susanoo đơn điểm tuyệt đối để không bao giờ đánh lan trúng phân thân gây hồi máu.",
                "On Black Ghost & Hungry Nen: deploy the pure single-target Ushi no Toki + Susanoo team so zero AoE splash ever triggers clone healing.",
                "冥界小鬼（包子）与年兽统一采用丑女+须佐纯单体阵容，彻底杜绝群攻回血。",
            ),
            cue(
                17,
                "Chuỗi Kéo Tốc Susanoo",
                "Susanoo Pull Chain",
                "丑须双拉节奏",
                "Tốc 1 Ushi no Toki cắm Người Rơm kết hợp Moon Rabbit tăng tốc; Tốc 2 hỗ trợ kích Đạo Hà Tuệ Tiễn kéo Kagura vượt tốc Boss; Susanoo (>150.3 tốc) giật đại chiêu → Kagura Tật Phong cho Susanoo giật đại chiêu lần 2!",
                "1st-SPD Ushi no Toki plants Straw Doll with Moon Rabbit haste; 2nd-SPD support procs Prosperity Arrow to pull Kagura past the boss; >150.3 SPD Susanoo fires ultimate → Kagura Storm grants Susanoo an immediate 2nd ultimate!",
                "一速丑女连草人配合月魔兔加速，二速辅助触发稻荷穗箭拉神乐超车BOSS，须佐开大后接神乐疾风连轰第二发大招！",
            ),
            cue(
                33,
                "Ải 2 • Greedy Tesso",
                "Wave 2 • Greedy Tesso",
                "第二波 · 铁鼠",
                "Sang ải Greedy Tesso: chuyển sang đội SP Suzuka + Yorimitsu + Amaterasu + Himiko + Shokurei + Omoikane (hoặc Inaba Kaguya).",
                "Entering Greedy Tesso: switch to SP Suzuka + Yorimitsu + Amaterasu + Himiko + Shokurei + Omoikane (or Inaba Kaguya).",
                "第二波迎战铁鼠：切换为SP铃鹿+源赖光+天照+卑弥呼+食灵+思金神（或因幡）阵容。",
            ),
            cue(
                37,
                "Thao Tác Greedy Tesso",
                "Greedy Tesso Inputs",
                "铁鼠实战操作",
                "Thao tác: chấm Dấu Đỏ vào 1 quái nhỏ → SP Suzuka đánh thường quái nhỏ gọi Shokurei hiệp chiến gắn Dễ Tổn Thương; Yorimitsu khóa Quỷ Thần Chi Sách (-175 Thủ lên quái 176 Thủ!); các tướng còn lại để Yêu Thuật.",
                "Inputs: Red-Mark a side mob → SP Suzuka Basic Attacks it to trigger Shokurei's co-op vulnerability debuff; lock Yorimitsu on Weaponized Demon (-175 DEF against 176 DEF mobs!); leave everyone else on Auto Skill.",
                "操作：红标小怪，SP铃鹿普攻小怪触发食灵协战上易伤，源赖光锁鬼神之策（退治怪176防直接减175防！），其余妖术挂机。",
            ),
            cue(
                42,
                "Đại Chiêu Kép Amaterasu",
                "Double Amaterasu Nuke",
                "双拉双大机制",
                "Chuỗi kéo tốc: SP Suzuka kích Đạo Hà Tuệ Tiễn kéo Yorimitsu (142 tốc) vượt qua Greedy Tesso → Moon Rabbit kéo tiếp Amaterasu → Amaterasu mở đại chiêu kéo Himiko → Himiko khóa Chiêu 2 kéo Amaterasu nổ đại chiêu lần 2!",
                "Relay chain: SP Suzuka procs Prosperity Arrow to pull 142 SPD Yorimitsu ahead of Greedy Tesso → Moon Rabbit pulls Amaterasu → Amaterasu ultimate pulls Himiko → Himiko Skill 2 grants Amaterasu an instant 2nd ultimate!",
                "SP铃鹿行动后稻荷穗箭拉源赖光超车大铁鼠，源赖光行动后月魔兔拉天照开大拉卑弥呼，卑弥呼锁2技能再拉天照轰出第二发！",
            ),
            cue(
                67,
                "Ải 3 • Hungry Nen",
                "Wave 3 • Hungry Nen",
                "第三波 · 年兽",
                "Sang ải cuối Hungry Nen: mở Đội Dự Thiết chọn lại đội Ushi no Toki + Susanoo.",
                "Entering the final wave Hungry Nen: select your saved Ushi no Toki + Susanoo preset.",
                "第三波年兽准备阶段：打开预设列表切回年兽包子丑须阵容。",
            ),
            cue(
                75,
                "Bản Global Dùng Magatsuhi",
                "Global Magatsuhi Slot",
                "国际服祸津神替换",
                "Lưu ý chuẩn bản Global: vị trí kéo tốc số 2 dùng trực tiếp Magatsuhi mang Du Xích Tử + Đạo Hà Tuệ Tiễn (để Yêu Thuật, chỉ cần đặt Dấu Xanh vào Susanoo là tự động kéo Kagura vượt tốc cực mượt!).",
                "Global Server adaptation: run Magatsuhi on Abura-akago + Prosperity Arrow in the #2 SPD slot (leave on Auto Skill and simply Green-Mark Susanoo to pull Kagura past the boss cleanly!).",
                "国际服适配：二速位直接使用油赤子+稻荷穗箭祸津神（开妖术，仅需绿标须佐即可稳定拉起神乐超车！）。",
            ),
            cue(
                87,
                "Kỷ Lục 79s 24.74M",
                "79s 24.74M Top 1",
                "79秒2474万登顶",
                "Tổng kết sau 79 giây chinh phục cả 3 Boss: đạt 24.74M sát thương, giành Top 1 bỏ xa người thứ 2 hơn 9.4M sát thương.",
                "Final scoreboard after 79 seconds across all 3 bosses: 24.74M damage for an overwhelming Rank-1 finish (+9.4M ahead of #2).",
                "总耗时79秒打完三波首领：砍下2474.5万伤害断层第一。",
            ),
            cue(
                99,
                "Loại Trừ Trùng Ngự",
                "Exclude Shared Souls",
                "排除御魂防冲突",
                "Mẹo ghép Ngự Hồn 2 đội không bị trùng: vào Trợ Lý Đội Hình → bấm Loại Trừ Ngự Hồn góc dưới bên trái → chọn loại trừ đội 1 rồi mới bấm tính toán mã đội hình thứ 2.",
                "Zero-conflict gearing tip: open Lineup Assistant → tap Exclude Souls at bottom-left → exclude Preset 1's equipped Souls before auto-calculating Preset 2.",
                "双阵容防冲突技巧：在阵容助手左下角点排除御魂，先排除第一套阵容御魂再计算第二套阵容。",
            ),
            cue(
                104,
                "Bảng Tốc Đội Susanoo",
                "Susanoo Team Specs",
                "丑须阵容配速",
                "Trục tốc đội Black Ghost & Hungry Nen: 198.3 > Ushi no Toki (Phiến Diệp + Hoang Khô Lâu) > 196 > Magatsuhi (Đạo Hà Tuệ Tiễn) > Susanoo (>150.3, Phiến Diệp/Ẩn Niệm + Thiên Vũ Vũ Trảm) > Kagura Tật Phong (Moon Rabbit) > Inaba Kaguya (Hỏa Linh) & Fukengaku (Ngự Lẻ Thủ).",
                "Black Ghost & Hungry Nen speed axis: 198.3 > Ushi no Toki (One-Leaf + Odokuro) > 196 > Magatsuhi (Prosperity Arrow) > Susanoo (>150.3, One-Leaf/Possessor + Ame-no-Habakiri) > Storm Kagura (Moon Rabbit) > Inaba Kaguya (Azure Basan) & Fukengaku (Broken DEF).",
                "年兽包子配速：198.3 > 片荒丑女 > 196 > 稻荷穗箭祸津神 > 须佐（>150.3，片叶/隐念+天羽羽斩）> 神乐疾风（月魔兔）> 火灵因幡、散件防御不见岳。",
            ),
            cue(
                116,
                "Bảng Tốc Đội Greedy Tesso",
                "Greedy Tesso Specs",
                "铁鼠阵容配速",
                "Trục tốc đội Greedy Tesso: SP Suzuka (>150, Đồ Phật + Đạo Hà Tuệ Tiễn, STCM cao nhất đội) > Yorimitsu (142 tốc, Moon Rabbit, bắt buộc tháo Kiếm Chi Lũy!) > Amaterasu (Công số 1) > Himiko (≥120, Hỏa Linh, Công số 2), Shokurei (Du Xích Tử), Omoikane (Ẩn Niệm + Ca Kỹ, không có Omoikane thì thay bằng Inaba Kaguya).",
                "Greedy Tesso speed axis: SP Suzuka (>150, Nuribotoke + Prosperity Arrow, #1 CRIT DMG) > Yorimitsu (142 SPD, Moon Rabbit, MUST unequip Fortress of Blades!) > Amaterasu (#1 ATK) > Himiko (≥120, Azure Basan, #2 ATK), Shokurei (Abura-akago), Omoikane (Possessor + Songstress, or swap to shared Inaba Kaguya).",
                "铁鼠配速：SP铃鹿（>150涂佛稻荷穗箭，全队最高爆伤）> 142速源赖光（月魔兔，务必卸剑之垒）> 一攻天照 > 二攻火灵卑弥呼（≥120）、油赤子食灵、隐歌思金神（可换共用因幡）。",
            ),
        ],
    },
    "BV1Vb4y1u7CP": {
        "synopsis": {
            "vi": "Minh họa chuẩn cơ chế vận hành bộ khung 100% Đơn Điểm (SP Momiji + SP Menreiki + Shokurei + Kosode no Te + Taishakuten + Yao Bikuni): SP Menreiki giữ ST Chí Mạng cao nhất đội để Shokurei tự đút Hiệp Thực. Toàn bộ sát thương nổ thuần đơn mục tiêu nên khi đánh Black Ghost tuyệt đối không kích hoạt hồi máu ở mốc 70% máu (5 Hắc Bao Tử)!",
            "en": "Demonstrates the exact input & speed rotation for the 100% Single-Target SP Menreiki × Shokurei × SP Momiji engine: SP Menreiki holds #1 CRIT DMG so Shokurei auto-feeds Feasts. Because every hit and detonation is strictly single-target, running this on Black Ghost never triggers 70% HP Black Bun AoE healing!",
            "zh": "纯单体「空面+食灵+SP红叶+小袖+帝释天+八百」运转教学：空相面灵气保持全队最高爆伤吃食灵自动喂饭，全程零AOE溅射，用于首领退治冥界小鬼可完美无视70%血黑包子群攻回血机制！",
        },
        "subtitles": [
            cue(
                7,
                "Chấm Đỏ Mục Tiêu",
                "Red-Mark Target",
                "开局红标目标",
                "Vừa vào trận: chấm Dấu Đỏ ngay vào Boss chính (ở ải Black Ghost khi tách phân thân thì chấm Đỏ từng con từ trái sang phải hoặc chấm thẳng Bạch Bao Tử thật ở 30% máu).",
                "Battle start: Red-Mark the primary boss immediately (on Black Ghost's split phases, Red-Mark one bun at a time or lock onto the true White Bun at 30% HP).",
                "开局第一时间红标首领目标（打冥界小鬼分身阶段按顺序红标单点，绝不触发群攻回血）。",
            ),
            cue(
                19,
                "Taishakuten Gắn Kim Liên",
                "Taishakuten Lotus",
                "帝释天挂莲切普攻",
                "Taishakuten dùng Kỹ Năng 2 gắn Kim Liên lên Boss đúng 1 lần rồi chuyển sang khóa Đánh Thường để tiết kiệm lửa (nếu SP Momiji mang Điếu Bình Hỏa thì Taishakuten để khóa Chiêu 2 treo máy 100%).",
                "Taishakuten casts Skill 2 once to plant Golden Lotus on the boss, then switches to Basic Attack to save Orbs (or leave locked on Skill 2 for 100% Full Auto if SP Momiji wears Dangler).",
                "帝释天开局放一次二技能挂上金莲后切普攻省火（若SP红叶带钓瓶火供火，帝释天可直接锁二技能全自动）。",
            ),
            cue(
                25,
                "Dấu Xanh SP Menreiki",
                "Green-Mark SP Menreiki",
                "绿标空面挂机",
                "Đặt Dấu Xanh vào SP Menreiki (có ST Chí Mạng cao nhất đội để Shokurei luôn tự động đút Hiệp Thực) — từ đây về sau treo máy Tự Động hoàn toàn!",
                "Green-Mark SP Menreiki (built with #1 CRIT DMG on the team so Shokurei auto-feeds her) — from this point on the rotation runs completely hands-free!",
                "绿标全队最高爆伤的空相面灵气（食灵自动喂饭），后续即可全程自动挂机输出！",
            ),
            cue(
                37,
                "Hiệp Chiến Tích Tầng",
                "Single-Target Stacking",
                "普攻连针攒伤",
                "SP Momiji khóa Đánh Thường bắn lá phong + Kosode no Te khóa Kỹ Năng 2 nối kim chỉ giúp nạp đầy sát thương ghi nhớ vào Mặt Nạ SP Menreiki và Bữa Ăn Shokurei mà không tạo bất kỳ sát thương lan nào.",
                "SP Momiji (locked on Basic Attack) and Kosode no Te (locked on Skill 2 needle link) rapidly charge SP Menreiki's mask and Shokurei's Feast with zero AoE splash.",
                "SP红叶锁普攻配合小袖之手锁二技能连针，高频纯单体攻击快速叠满空面一线目与食灵飨食记录。",
            ),
            cue(
                61,
                "Nổ Đơn Điểm Tuyệt Đối",
                "Zero-AoE Detonation",
                "纯单体核爆结算",
                "Bữa Ăn Shokurei và Nhất Tuyến Mục của SP Menreiki kích nổ hàng triệu sát thương thuần đơn mục tiêu — khắc tinh hoàn hảo của cơ chế cấm AoE hồi máu!",
                "Shokurei's Feast and SP Menreiki's single-target detonation unleash multi-million burst onto one target — the safest possible counter to anti-AoE heal mechanics!",
                "食灵喂饭结算与空面一线目连环爆出百万级纯单体伤害，彻底克制一切受群攻回血机制！",
            ),
            cue(
                73,
                "Yao Bikuni Khóa Dự Tri",
                "Yao Bikuni Starlight",
                "八百锁定预知",
                "Yao Bikuni khóa Kỹ Năng Dự Tri giúp toàn đội tự hồi máu mỗi khi đánh chí mạng, đảm bảo an toàn tuyệt đối trong các Hội đánh dài hơi.",
                "Yao Bikuni locked on Starlight heals allies on every critical hit, keeping the entire squad healthy throughout longer Guild fights.",
                "八百比丘尼全程锁定星之咒·预知，依靠暴击回血稳保长线作战全员血线。",
            ),
            cue(
                121,
                "Trục Tốc Tổng Kết",
                "Speed Axis Summary",
                "标准配速汇总",
                "Trục tốc chuẩn: SP Momiji (>185, Cuồng Cốt/Điếu Bình Hỏa, khóa Đánh Thường) > SP Menreiki (>180, Hải Nguyệt, STCM số 1) > Shokurei (>176, Hỏa Linh/Di Niệm Hỏa) > Yao Bikuni (128, Dự Tri) > Kosode no Te (Đồ Phật, khóa Chiêu 2) > Taishakuten (Cộng Tiềm).",
                "Standard speed axis: SP Momiji (>185, Kyokotsu/Dangler, lock Basic) > SP Menreiki (>180, Sea Moon, #1 CRIT DMG) > Shokurei (>176, Azure/Wispzoa) > Yao Bikuni (128, Starlight) > Kosode no Te (Nuribotoke, lock Skill 2) > Taishakuten (Merrow).",
                "配速汇总：SP红叶（>185锁普攻）> 空面（>180全队一爆伤）> 食灵（>176）> 八百预知（128）> 涂佛小袖（锁2）> 共潜帝释天。",
            ),
        ],
    },
    "BV1CP4H6PEVW": {
        "synopsis": {
            "vi": "Thực chiến 22.94M độc chiếm Top 1 Boss Defense kèm mở chi tiết từng bảng Ngự Hồn cuối video: ải Greedy Tesso chấm Đỏ con Thiết Thử nhỏ gần Shokurei nhất (1 ải nổ 10.77M!); sang Black Ghost & Hungry Nen chỉ cần đổi đội 1 lần sang Ushi no Toki + Susanoo và chấm Đỏ vào Người Rơm.",
            "en": "Full 22.94M Rank-1 Boss Defense run with complete end-of-video Soul panel inspection: on Greedy Tesso, Red-Mark the small Tesso closest to Shokurei (10.77M in Wave 1 alone!); then swap once to Ushi no Toki + Susanoo for both Black Ghost & Hungry Nen and Red-Mark the Straw Doll.",
            "zh": "2294.5万断层第一首领退治全程实录（附片尾完整御魂面板展示）：铁鼠关红标离食灵最近的小铁鼠单波狂砍1077万；随后仅换一次丑须队连打冥界小鬼与年兽，全程红标草人即可。",
        },
        "subtitles": [
            cue(
                8,
                "Ải 1 • Greedy Tesso",
                "Wave 1 • Greedy Tesso",
                "第一波 · 铁鼠",
                "Gặp Greedy Tesso ngay đợt 1: chấm Dấu Đỏ vào con Thiết Thử nhỏ đứng gần Shokurei nhất để SP Suzuka đánh thường gọi Shokurei hiệp chiến gắn Dễ Tổn Thương.",
                "Wave 1 Greedy Tesso: Red-Mark the small Tesso standing closest to Shokurei so SP Suzuka's Basic Attack triggers Shokurei's co-op vulnerability debuff.",
                "第一波对战铁鼠时：只需红标离食灵最近的小铁鼠，让SP铃鹿普攻触发食灵协战挂易伤。",
            ),
            cue(
                15,
                "Yorimitsu Phá 175 Thủ",
                "Yorimitsu DEF Shred",
                "源赖光超车破防",
                "SP Suzuka kích Đạo Hà Tuệ Tiễn kéo Yorimitsu vượt lên thả Quỷ Thần Chi Sách (-175 Thủ), nối tiếp Moon Rabbit kéo Amaterasu + Himiko xả 2 đợt đại chiêu đạt 10.77M ngay ở ải 1!",
                "SP Suzuka procs Prosperity Arrow to pull Yorimitsu for Weaponized Demon (-175 DEF), chaining Moon Rabbit into Amaterasu + Himiko's double nuke for 10.77M in Wave 1 alone!",
                "SP铃鹿触发稻荷穗箭拉源赖光超车施放鬼神之策减防，衔接月魔兔拉天照与卑弥呼双大招，单关砍出1077.1万！",
            ),
            cue(
                33,
                "Ải 2 • Black Ghost",
                "Wave 2 • Black Ghost",
                "第二波 · 冥界小鬼",
                "Gặp Greedy Tesso ở đợt 1 cực kỳ nhàn vì sang đợt 2 (Black Ghost) và đợt 3 (Hungry Nen) chỉ cần đổi đội đúng 1 lần duy nhất sang tổ hợp Ushi no Toki + Susanoo!",
                "Rolling Greedy Tesso on Wave 1 is super convenient: swap once to Ushi no Toki + Susanoo and ride it straight through both Black Ghost and Hungry Nen!",
                "P1遇到铁鼠非常省心，接下来打冥界小鬼和年兽只需要更换这一次丑须阵容即可通吃！",
            ),
            cue(
                37,
                "Chấm Đỏ Người Rơm",
                "Red-Mark Straw Doll",
                "红标草人单点",
                "Thao tác chung cho cả Black Ghost lẫn Hungry Nen: chờ Ushi no Toki cắm Người Rơm xong chấm Dấu Đỏ vào Người Rơm để Susanoo giật trọn 12 tia sét đơn điểm lên 16.63M.",
                "Shared input for Black Ghost & Hungry Nen: once Ushi no Toki plants the Straw Doll, Red-Mark the Straw Doll so Susanoo funnels all 12 lightning strikes into 16.63M cumulative damage.",
                "打冥界小鬼和年兽均是同一操作：丑女插完草人后红标草人即可，累计伤害升至1663.7万。",
            ),
            cue(
                55,
                "Ải 3 • Hungry Nen",
                "Wave 3 • Hungry Nen",
                "第三波 · 年兽",
                "Giữ nguyên đội vào thẳng đợt 3 Hungry Nen — chấm Đỏ Người Rơm dứt điểm cả 3 Boss ở mốc 22.94M sát thương, độc chiếm Top 1 bỏ xa hạng 2 hơn 7M!",
                "Stay on the exact same preset into Wave 3 Hungry Nen — Red-Mark the Straw Doll to finish all 3 waves at 22.94M damage, taking Rank 1 by over 7M!",
                "第三波年兽原阵直入红标草人，最终以2294.5万伤害断层登顶寮内第一！",
            ),
            cue(
                73,
                "Ngự Hồn Amaterasu",
                "Amaterasu Souls",
                "天照御魂面板",
                "Bảng ngự Amaterasu: Phiến Diệp (hoặc Phá Thế / Ẩn Niệm) + Hoang Khô Lâu, có tốc nhẹ (119+11) để chạy trước Himiko, 100% Chí Mạng, Tấn Công số 1 toàn đội.",
                "Amaterasu Soul panel: One-Leaf (or Shadow / Possessor) + Odokuro with slight SPD (119+11) to act ahead of Himiko, 100% CRIT, #1 Highest ATK on team.",
                "天照面板：片叶/破势/隐念+荒骷髅，非零速快于卑弥呼，满暴且全队攻击最高。",
            ),
            cue(
                77,
                "Ngự Hồn SP Suzuka",
                "SP Suzuka Souls",
                "SP铃鹿面板",
                "Bảng ngự SP Suzuka: Đồ Phật + bộ 2 Đạo Hà Tuệ Tiễn, tốc > 150, ST Chí Mạng cao nhất toàn đội (351%) để cố định nhận hiệp chiến của Shokurei.",
                "SP Suzuka Soul panel: Nuribotoke + 2-piece Prosperity Arrow, SPD > 150, #1 Highest CRIT DMG on team (351%) to guarantee Shokurei's co-op assist.",
                "SP铃鹿御前面板：涂佛+稻荷穗箭，速度大于150，全队爆伤最高（351%）稳定吃食灵协战。",
            ),
            cue(
                84,
                "Himiko, Shokurei & Omoikane",
                "Himiko, Shokurei & Omoikane",
                "卑弥呼食灵思金神",
                "Himiko mang Hỏa Linh có tốc nhẹ (chậm hơn Amaterasu, Công số 2 toàn đội để nhận dây Amaterasu); Shokurei mang Du Xích Tử tốc gốc; Omoikane mang Ẩn Niệm + Ca Kỹ (hoặc thay bằng Inaba Kaguya).",
                "Himiko runs slightly-speeded Azure Basan (slower than Amaterasu, #2 ATK for Amaterasu's link); Shokurei runs base-SPD Abura-akago; Omoikane runs Possessor + Songstress (or swap to Inaba Kaguya).",
                "卑弥呼非零速火灵（全队二攻吃天照连线）；食灵零速油赤子；思金神带隐念歌伎（无思金神可换因幡）。",
            ),
            cue(
                91,
                "Yorimitsu & Susanoo",
                "Yorimitsu & Susanoo",
                "源赖光神乐与须佐",
                "Yorimitsu gắn Moon Rabbit (ấn 3 Quỷ Thần Chi Sách, tháo Kiếm Chi Lũy); Susanoo đội 2 mang Phiến Diệp / Ẩn Niệm (+ Thiên Vũ Vũ Trảm nếu có), tốc > 150.3 đi cùng Kagura gắn Moon Rabbit.",
                "Yorimitsu equips Moon Rabbit (3x Weaponized Demon, unequip Fortress of Blades); Preset-2 Susanoo runs One-Leaf / Possessor (+ Ame-no-Habakiri if owned) at >150.3 SPD with Moon Rabbit Kagura.",
                "源赖光带月魔兔（三鬼神之策）；二队神乐同样带月魔兔疾风，须佐片叶/隐念（有条件带天羽羽斩）速度>150.3。",
            ),
            cue(
                98,
                "Inaba, Fukengaku & Magatsuhi",
                "Supports & Global Slot",
                "因岳祸丑细节",
                "Inaba Kaguya và Fukengaku tốc thấp (1 trong 2 mang Hỏa Linh); vị trí kéo tốc 2 trên Global dùng Magatsuhi hoặc SSR Orochi (mang Du Xích Tử + Đạo Hà Tuệ Tiễn, tốc > Susanoo); Ushi no Toki Phiến Diệp + Hoang Khô Lâu tốc 196–198.3 ưu tiên Chính Xác.",
                "Base-SPD Inaba Kaguya + Fukengaku (one wears Azure Basan); Global #2 SPD puller uses Magatsuhi or SSR Orochi (Abura-akago + Prosperity Arrow, faster than Susanoo); Ushi no Toki runs One-Leaf + Odokuro at 196–198.3 SPD stacking Effect HIT.",
                "因幡不见岳沉底（其一带火灵）；国际服二速位可换油赤子+稻荷穗箭祸津神或SSR大蛇（快于须佐）；丑女片荒卡196～198.3速堆命中。",
            ),
        ],
    },
    "BV1PuNSeUEu7": {
        "synopsis": {
            "vi": "Giáo án đua Top 1 (64.67M!) dành cho Hội đánh vừa và chậm (≥2.5–3 phút): ở Black Ghost & Hungry Nen dùng SP Enmusubi + Izanami + SP Kinnara + Inaba Kaguya + Fukengaku (Song Cộng Tiềm >100% Kháng tự giải sạch băng của Hungry Nen, 1 vòng nổ 8M+!); ở Greedy Tesso dùng Izanami (>267 tốc) + Kujaku Myoo (chỉ cần 60% Chí Mạng!) + SSR Orochi + SP Shuten + Inaba Kaguya.",
            "en": "64.67M Rank-1 marathon guide for mid/slow Guilds (≥2.5–3 minutes): Black Ghost & Hungry Nen run SP Enmusubi + Izanami + SP Kinnara + Inaba Kaguya + Fukengaku (Dual 100%+ RES Merrow auto-cleanses Hungry Nen's freeze for 8M+/round!); Greedy Tesso runs >267 SPD Izanami + 60%-CRIT Kujaku Myoo + SSR Orochi + SP Shuten + Inaba Kaguya.",
            "zh": "中慢寮（≥2.5～3分钟）6467万断层第一冲榜指南：冥界小鬼与年兽用双百抗共潜护航「缘+美+SP瑶音紧那罗+因+岳」一轮狂轰800万+无视冰冻；铁鼠用>267速那美+60暴镇土孔雀明王+大蛇+鬼吞+因幡。",
        },
        "subtitles": [
            cue(
                8,
                "Hội Vừa & Chậm ≥3 Phút",
                "Mid/Slow ≥3m Guilds",
                "慢寮冲榜导览",
                "Giáo án chuyên biệt cho các Âm Dương Liêu đánh từ 2.5–3 phút trở lên: sử dụng tổ hợp SP Enmusubi + Izanami + SP Kinnara chinh phục Black Ghost & Hungry Nen.",
                "Tailored for Guilds taking ≥2.5–3 minutes: deploying the SP Enmusubi + Izanami + SP Kinnara engine against Black Ghost & Hungry Nen.",
                "专为≥3分钟中慢寮打造的首领退治冲榜体系：采用纺愿缘+伊邪那美+SP瑶音紧那罗迎战冥界小鬼与年兽。",
            ),
            cue(
                16,
                "Thao Tác Mở Màn SP Kinnara",
                "SP Kinnara Opener",
                "缘美紧开场操作",
                "Vào trận Black Ghost: đặt Dấu Xanh vào SP Kinnara, khóa Đánh Thường cho Izanami (tùy nhịp mới bấm Kỹ Năng 3), khóa Tinh cho Seimei và khóa Kỹ Năng 2 cho Inaba Kaguya.",
                "Black Ghost opener: Green-Mark SP Kinnara, lock Izanami on Basic Attack (cast Skill 3 selectively), lock Seimei on Star, and lock Inaba Kaguya on Skill 2.",
                "开场操作：绿标SP紧那罗，那美锁普攻看情况开3技能，晴明锁星，因幡辉夜姬锁2技能。",
            ),
            cue(
                31,
                "Lưu Ý Giai Đoạn Phân Thân",
                "Split Timing Note",
                "分身转阶段注意",
                "Black Ghost tách phân thân ở 70% máu — chuẩn bị sẵn đội từ trước để không mất giây đổi đội đầu trận, giúp Thổ Tri Thù trên SP Kinnara kịp nổ trọn trước khi chuyển giai đoạn.",
                "Black Ghost splits at 70% HP — pre-equip the lineup before entering so Tsuchigumo on SP Kinnara has full time to detonate before phase transition.",
                "提前备好预设避免开场换阵浪费时间，确保SP紧那罗在转阶段前稳稳炸出土蜘蛛高伤。",
            ),
            cue(
                39,
                "Mẹo Canh Hết Phân Thân",
                "Phase Transition Tip",
                "手动拖拍卡本体",
                "Mẹo tối ưu điểm: khi đợt phân thân sắp bị diệt hết, các tướng đi trước SP Enmusubi có thể bấm tay chờ vài giây cho Boss chính xuất hiện lại rồi mới bật Tự Động để dồn đại chiêu thẳng vào Boss.",
                "Pro scoring trick: right as the clone wave is about to die, briefly hold manual input on units acting before SP Enmusubi until the main boss reappears, then toggle Auto.",
                "小怪分身快结束时，大缘前置式神可手动稍拖几秒等BOSS本体重现后再切回自动，避免大招空放。",
            ),
            cue(
                62,
                "Ải Hungry Nen • Song Cộng Tiềm",
                "Hungry Nen • Dual Merrow",
                "年兽双共潜驱散",
                "Sang ải Hungry Nen: Fukengaku Đồ Phật đánh thường tăng ST, kết hợp bộ đôi SP Enmusubi (Cộng Tiềm + Thận Khí Lâu) và Inaba Kaguya (Cộng Tiềm >100% Kháng) tự động giải sạch đóng băng ngay sau lượt!",
                "Against Hungry Nen: Nuribotoke Fukengaku buffs via Basic Attack while dual Merrow supports (SP Enmusubi + 100%+ RES Inaba Kaguya) automatically dispel freeze debuffs every turn!",
                "迎战年兽：涂佛不见岳普攻增伤，共蜃大缘与百抗共潜因幡行动后自动驱散年兽冰冻控制！",
            ),
            cue(
                77,
                "1 Vòng 8.00M+ ST",
                "8.00M+ Per Cycle",
                "一轮800万+爆发",
                "Mỗi vòng kéo lượt của SP Enmusubi + Izanami giúp SP Kinnara bùng nổ trên 8.00M sát thương không sợ ngắt mạch bởi tuyết băng.",
                "Each SP Enmusubi + Izanami rotation fuels over 8.00M burst from SP Kinnara without losing a single beat to freeze CC.",
                "纺愿缘结神配合那美加成，SP紧那罗单轮爆发高达800万+伤害！",
            ),
            cue(
                85,
                "Xử Lý Bánh Bao Hungry Nen",
                "Hungry Nen Baozi Tip",
                "年兽包子阶段技巧",
                "Khi Hungry Nen gọi 6 loại Bánh Bao và hiện bong bóng thoại đòi ăn (như Ngạ Quỷ / Lạc Tân Phụ): chấm Đỏ diệt đúng chiếc Bánh Bao đó để làm choáng Boss, hoặc canh giữ chiêu Izanami chờ Boss lộ diện.",
                "When Hungry Nen spawns 6 Baozi and announces the craved type in its speech bubble: Red-Mark that exact Baozi to stun Hungry Nen, or hold Izanami's skill for the boss re-entry.",
                "年兽召唤包子并冒气泡点名想吃的种类时：红标对应包子击破致晕，或让那美卡条等BOSS重现爆发更高。",
            ),
            cue(
                123,
                "Ải Greedy Tesso • Kujaku 60% CM",
                "Greedy Tesso • Kujaku",
                "铁鼠美孔蛇吞因操作",
                "Sang ải Greedy Tesso dùng đội Izanami + Kujaku Myoo + SSR Orochi + SP Shuten + Inaba Kaguya: đặt Dấu Xanh Kujaku Myoo, Orochi khóa Chiêu 2, SP Shuten & Kujaku để Yêu Thuật, Izanami thả 2 lần Chiêu 2 xong chuyển về Yêu Thuật, Inaba đánh thường 1 lần rồi khóa Chiêu 2, Seimei dán Diệt xong khóa Tinh!",
                "For Greedy Tesso, run Izanami + Kujaku Myoo + SSR Orochi + SP Shuten + Inaba Kaguya: Green-Mark Kujaku Myoo, lock Orochi Skill 2, leave SP Shuten & Kujaku on Skill, cast Izanami Skill 2 twice then switch to Auto Skill, Inaba Basic once then lock Skill 2, Seimei Death once then lock Star!",
                "铁鼠换美孔蛇吞因：绿标孔雀明王、大蛇锁2、鬼吞孔雀妖术、那美放两次2技能后切回妖术、因幡普攻一次后锁2、晴明贴灭后锁星！",
            ),
            cue(
                168,
                "Kỷ Lục 64.67M Top 1",
                "64.67M Rank 1",
                "6467万拿下第一",
                "Tổng kết 3 đợt Boss Defense ở Hội đánh dài hơi: đạt kỷ lục 64.67M sát thương độc chiếm Top 1 toàn Hội!",
                "Final 3-wave total in a longer Guild raid: 64.67M damage for an undisputed Rank-1 finish!",
                "三关总计轰出6467万伤害稳稳拿下阴阳寮第一！",
            ),
            cue(
                176,
                "Trục Tốc Đội Kujaku Myoo",
                "Kujaku Speed & 60% CRIT",
                "铁鼠孔雀面板配速",
                "Trục tốc Greedy Tesso: Izanami (>267, Ngự Lẻ Tốc/Công/Công) > Kujaku Myoo (Trấn Mộ Thú + Thổ Tri Thù, chỉ cần 60% Chí Mạng, Công cao hơn Orochi/SP Shuten/Inaba!) > SSR Orochi (>157, Hỏa Linh) > SP Shuten (>150, Di Niệm Hỏa) > Inaba Kaguya (>50% tốc Izanami, Đồ Phật) > Seimei (Tinh + Diệt, Khế Linh 3 Diệt).",
                "Greedy Tesso speed axis: Izanami (>267, Broken SPD/ATK/ATK) > Kujaku Myoo (Tomb Guard + Tsuchigumo, only 60% CRIT needed, higher ATK than Orochi/SP Shuten/Inaba!) > SSR Orochi (>157, Azure Basan) > SP Shuten (>150, Wispzoa) > Inaba Kaguya (>50% of Izanami SPD, Nuribotoke) > Seimei (Star + Death, 3x Death Bondling).",
                "铁鼠配速：那美（>267）> 60暴镇土孔雀（攻击高于蛇吞因）> 火灵大蛇（>157）> 遗念火鬼吞（>150）> 涂佛因幡（>那美半速）> 晴明星灭（3灭契灵）。",
            ),
            cue(
                199,
                "Bảng Chỉ Số Đội SP Kinnara",
                "SP Kinnara Team Specs",
                "缘美紧面板汇总",
                "Trục tốc đội SP Kinnara: Seimei (Tinh + Diệt) & Fukengaku (Đồ Phật, tối đa Thủ) > SP Enmusubi (Cộng Tiềm + Thận Khí Lâu, 100% CM + Kháng cao) > SP Kinnara (Ẩn Niệm/Hải Nguyệt + Thổ Tri Thù, 95–100% CM, Công < 8824) & Inaba Kaguya (Cộng Tiềm >100% Kháng, tối đa STCM); Izanami giữ Tấn Công > 8824 để ăn Huyền Tượng của SP Kinnara.",
                "SP Kinnara team specs: Seimei (Star + Death) & Fukengaku (Nuribotoke, max DEF) > SP Enmusubi (Merrow + Shinkirou, 100% CRIT + high RES) > SP Kinnara (Possessor/Sea Moon + Tsuchigumo, 95–100% CRIT, ATK < 8824) & Inaba Kaguya (100%+ RES Merrow, max CRIT DMG); keep Izanami ATK > 8824 to receive SP Kinnara's chord buff.",
                "缘美紧面板：晴明星灭、涂佛岳 > 百抗满暴共蜃大缘 > 隐土/海土SP紧（攻击<8824）与百抗共潜因幡；那美攻击>8824稳定吃紧那罗玄象。",
            ),
        ],
    },
    "BV1ZCDzYCEYa": {
        "synopsis": {
            "vi": "Giáo án tốc kích chuyên trị các Hội siêu đông kết thúc Boss chỉ trong 60–70 giây: ở Black Ghost & Hungry Nen dùng Ushi no Toki + Susanoo (>150 tốc) + Yorimitsu + SP Suzuka + Inaba Kaguya cướp thẳng 3.00M sát thương mỗi 10 giây (không sợ Boss chết trước khi nổ Thổ Tri Thù!); ở Greedy Tesso dùng Izanami (>260.1) + SP Ebisu + Amaterasu.",
            "en": "Hyper-fast blitz guide built specifically for stacked Guilds that melt bosses in 60–70 seconds: Black Ghost & Hungry Nen deploy Ushi no Toki + >150 SPD Susanoo + Yorimitsu + SP Suzuka + Inaba Kaguya to snatch 3.00M instant damage every 10 seconds (zero delayed poison loss!); Greedy Tesso runs >260.1 SPD Izanami + SP Ebisu + Amaterasu.",
            "zh": "专为60～70秒极速顺位寮打造的抢伤指南：冥界小鬼与年兽采用丑女+>150速须佐+源赖光+SP铃鹿+因幡，10秒直抢300万伤害无惧BOSS秒融化；铁鼠采用>260速那美+SP惠比寿+镇土天照。",
        },
        "subtitles": [
            cue(
                11,
                "Hội Siêu Tốc 60–70s",
                "60–70s Hyper-Fast Guilds",
                "60秒快寮导览",
                "Giáo án chuyên trị các Âm Dương Liêu siêu đông dọn xong Boss trong 60–70 giây — khi các đội tích tầng hoặc nổ độc trễ không kịp tổng kết sát thương.",
                "Designed specifically for stacked Guilds clearing waves in 60–70 seconds — where delayed Tsuchigumo poison teams run out of time to detonate.",
                "专为六七十秒极速结束战斗的顺位寮打造——解决传统慢热土蜘蛛阵容来不及结算完伤害的痛点。",
            ),
            cue(
                16,
                "10 Giây Cướp 3.00M ST",
                "3.00M in 10 Seconds",
                "10秒狂抢300万",
                "Vào trận Black Ghost: Ushi no Toki tốc 1 thả Người Rơm ngay lập tức để Susanoo (>150 tốc) cùng Yorimitsu xả sét đơn điểm — chỉ 10 giây cướp thẳng 3.00M sát thương (nhanh hơn đội SP Ebisu 2 giây mỗi vòng!).",
                "Black Ghost blitz: 1st-SPD Ushi no Toki drops Straw Doll immediately so >150 SPD Susanoo + Yorimitsu burst straight away — snatching 3.00M damage in 10 seconds (2s faster per cycle than SP Ebisu!).",
                "丑女开场插草人衔接150+速须佐与源赖光直接爆发——仅10秒狂抢300.2万伤害，比铃惠阵容快整整两秒！",
            ),
            cue(
                37,
                "Ải 2 • Greedy Tesso",
                "Wave 2 • Greedy Tesso",
                "第二波 · 铁鼠",
                "Sang ải Greedy Tesso: chuyển sang đội Izanami (>260.1 tốc) + Amaterasu + SP Ebisu + Inaba Kaguya + SP Shuten.",
                "Wave 2 Greedy Tesso: switch to >260.1 SPD Izanami + Amaterasu + SP Ebisu + Inaba Kaguya + SP Shuten.",
                "第二波铁鼠切换为高配一速那美+天照+SP惠比寿+因幡+鬼吞阵容。",
            ),
            cue(
                42,
                "Khóa Kỹ Năng Greedy Tesso",
                "Greedy Tesso Locks",
                "铁鼠技能锁定",
                "Thao tác Greedy Tesso: đặt Dấu Xanh vào Amaterasu, chấm Dấu Đỏ vào Đại Thiết Thử, Izanami khóa Kỹ Năng 2, Kagura khóa Tật Phong, SP Ebisu và SP Shuten khóa Đánh Thường.",
                "Greedy Tesso locks: Green-Mark Amaterasu, Red-Mark main Greedy Tesso, lock Izanami Skill 2, Kagura Channel: Storm, and both SP Ebisu + SP Shuten on Basic Attack.",
                "铁鼠操作：绿标天照、红标大铁鼠，那美锁2技能、神乐锁疾风、SP惠比寿和鬼吞全程锁普攻。",
            ),
            cue(
                63,
                "Ải 3 • Hungry Nen",
                "Wave 3 • Hungry Nen",
                "第三波 · 年兽",
                "Sang ải cuối Hungry Nen: đổi nhanh về đội Ushi no Toki + Susanoo + Yorimitsu + SP Suzuka + Inaba Kaguya để cướp sát thương tức thì trước khi Boss bốc hơi.",
                "Wave 3 Hungry Nen: swap back to the Ushi no Toki + Susanoo + Yorimitsu + SP Suzuka + Inaba Kaguya blitz preset.",
                "第三波年兽换回丑女+须佐+源赖光+SP铃鹿+因幡极速抢伤阵容。",
            ),
            cue(
                84,
                "01:18 Đạt Top 1 Hội",
                "01:18 Rank 1 Finish",
                "1分18秒拿下第一",
                "Cả Âm Dương Liêu dọn sạch 3 Boss chỉ trong 01:18 — đội hình tốc kích kịp cướp trọn 15.79M sát thương giành Top 1 tuyệt đối!",
                "Even in a blistering 01:18 full-Guild clear across all 3 bosses, this front-loaded blitz team secures Rank 1 with 15.79M damage!",
                "全寮仅1分18秒速通三波首领——凭借极致前置爆发抢下1579.0万伤害稳拿第一！",
            ),
            cue(
                100,
                "Trục Tốc Đội Tốc Kích",
                "Blitz Team Speed Axis",
                "快寮抢伤配速",
                "Trục tốc Black Ghost & Hungry Nen: Ushi no Toki (Ẩn Niệm/Phá Thế + Hoang Khô Lâu) > Susanoo (>150 tốc, Phá Thế / Ẩn Niệm / Hải Nguyệt) > Yorimitsu (142 tốc), đi kèm Inaba Kaguya Ngự Lẻ + SP Suzuka Hỏa Linh (hoặc Inaba Hỏa Linh + Fukengaku Ngự Lẻ).",
                "Black Ghost & Hungry Nen speed axis: Ushi no Toki (Possessor/Shadow + Odokuro) > Susanoo (>150 SPD, Shadow / Possessor / Sea Moon) > Yorimitsu (142 SPD), paired with Broken Inaba Kaguya + Azure Basan SP Suzuka (or Azure Inaba + Broken Fukengaku).",
                "年兽小鬼配速：隐荒/破荒丑女 > 破势/隐念/海月须佐（>150速）> 142速源赖光、散件因幡+火灵SP铃鹿（或火灵因幡+散件不见岳）。",
            ),
            cue(
                105,
                "Khế Linh & Chỉ Số Susanoo",
                "Bondling & Susanoo",
                "契灵与须佐面板",
                "Nếu Susanoo dùng Hải Nguyệt Hỏa Ngọc thì Yorimitsu gắn Khế Linh ấn Hỏa Linh; dùng Phá Thế / Ẩn Niệm thì không bắt buộc Khế Linh. Susanoo 100% Chí Mạng (điền cộng thêm 120% STCM khi tính ngự).",
                "If Susanoo wears Sea Moon, equip an Azure Basan Bondling on Yorimitsu; Shadow / Possessor Susanoo needs no specific Bondling. Build 100% CRIT on Susanoo (+120% bonus CRIT DMG in calculator).",
                "用海月须佐需带火灵契灵，破势/隐念须佐可不挑契灵；须佐满暴输出（计算器额外属性填120爆伤）。",
            ),
            cue(
                115,
                "Ushi, SP Suzuka & Inaba",
                "Ushi, SP Suzuka & Inaba",
                "丑女铃鹿因幡细节",
                "Ushi no Toki ưu tiên Tốc / Chính Xác / Máu; Inaba Kaguya tối đa ST Chí Mạng; SP Suzuka tối đa Tấn Công và bắt buộc Kỹ Năng 2 đạt cấp tối đa (nếu chưa tối đa Chiêu 2 thì thay bằng Fukengaku Ngự Lẻ Thủ).",
                "Ushi no Toki stacks Effect HIT; Inaba Kaguya maximizes CRIT DMG; SP Suzuka maximizes ATK with Skill 2 maxed at Lv.5 (if SP Suzuka Skill 2 isn't maxed, substitute Broken-DEF Fukengaku).",
                "丑女速命生堆命中，因幡极限爆伤；龙吟铃鹿堆高攻且二技能需满级（不满级则换散件防御不见岳+火灵因幡）。",
            ),
            cue(
                131,
                "Bảng Tốc Greedy Tesso",
                "Greedy Tesso Speed Chart",
                "铁鼠超车面板",
                "Trục tốc Greedy Tesso: Izanami Ngự Lẻ (>260.1 tốc, Công số 2 toàn đội; 270 tốc đi được với Amaterasu 124.77 tốc, 260 tốc đi với Amaterasu 127.03 tốc) > SP Ebisu Đồ Phật + Thổ Tri Thù (>157.4, Chiêu 2 ≥ cấp 2) > Amaterasu Trấn Mộ Thú + Thổ Tri Thù & Kagura Tật Phong > Inaba Kaguya & SP Shuten Hỏa Linh.",
                "Greedy Tesso speed chart: Broken-SPD Izanami (>260.1 SPD, #2 ATK; 270 Izanami pairs with 124.77 Amaterasu, 260 pairs with 127.03 Amaterasu) > Nuribotoke+Tsuchigumo SP Ebisu (>157.4) > Tomb Guard+Tsuchigumo Amaterasu & Storm Kagura > Inaba Kaguya & Azure Basan SP Shuten.",
                "铁鼠配速：散件二攻那美（270美可配124.77速天照，260美配127.03速天照）> 涂土SP惠比寿（>157.4）> 镇土天照与疾风神乐 > 散件因幡与火灵鬼吞。",
            ),
        ],
    },
}


def validate_theaters():
    for bvid, entry in VIDEO_THEATERS.items():
        syn = entry["synopsis"]
        assert not HANZI_RE.search(syn["vi"]), f"Hanzi leak in {bvid} synopsis.vi: {syn['vi']}"
        assert not HANZI_RE.search(syn["en"]), f"Hanzi leak in {bvid} synopsis.en: {syn['en']}"
        assert not VI_DIACRITIC_RE.search(syn["en"]), f"VI leak in {bvid} synopsis.en: {syn['en']}"
        assert not VI_DIACRITIC_RE.search(syn["zh"]), f"VI leak in {bvid} synopsis.zh: {syn['zh']}"
        prev_s = -1
        for idx, c in enumerate(entry["subtitles"]):
            assert c["start"] > prev_s, f"Non-increasing timestamp in {bvid} cue #{idx}: {c['start']} <= {prev_s}"
            prev_s = c["start"]
            for fld in (c["tag"], c):
                assert not HANZI_RE.search(fld["vi"]), f"Hanzi leak in {bvid} cue #{idx} vi: {fld['vi']}"
                assert not HANZI_RE.search(fld["en"]), f"Hanzi leak in {bvid} cue #{idx} en: {fld['en']}"
                assert not VI_DIACRITIC_RE.search(fld["en"]), f"VI leak in {bvid} cue #{idx} en: {fld['en']}"
                assert not VI_DIACRITIC_RE.search(fld["zh"]), f"VI leak in {bvid} cue #{idx} zh: {fld['zh']}"


def main():
    validate_theaters()
    with open(JSON_PATH, encoding="utf-8") as f:
        payload = json.load(f)

    injected_stages = 0
    for reg in payload.get("regions", []):
        for md in reg.get("modes", []):
            for st in md.get("stages", []):
                tm = st.get("team", {})
                bvid = tm.get("bvid", "")
                if bvid in VIDEO_THEATERS:
                    vt = VIDEO_THEATERS[bvid]
                    tm["video_streams"] = {
                        "1080p": f"{REL_BASE}/{bvid}_1080p.mp4",
                        "720p": f"{REL_BASE}/{bvid}_720p.mp4",
                    }
                    tm["video_synopsis"] = vt["synopsis"]
                    tm["video_subtitles"] = vt["subtitles"]
                    injected_stages += 1

    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    with open(JS_PATH, "w", encoding="utf-8") as f:
        f.write("/* Auto-generated Global-Ready Saturday Boss Defense Compendium (VI / EN / ZH) */\n")
        f.write("window.ONMYOJI_BOSS_DEFENSE = ")
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write(";\n")

    print(f"[OK] Injected 1080p/720p streams & trilingual timestamped actions into {injected_stages} Boss Defense stages ({len(VIDEO_THEATERS)} unique videos).")


if __name__ == "__main__":
    main()
