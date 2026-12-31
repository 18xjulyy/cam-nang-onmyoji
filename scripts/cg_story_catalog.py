# -*- coding: utf-8 -*-
"""
Thư viện 69 Phim Cắt Cảnh CG Cốt Truyện Chính Thức của Onmyoji (2017 – 12/2026)
kèm Bản Dịch Tiêu Đề Văn Học, Tóm Tắt Cốt Truyện và Lời Thoại Tiêu Biểu
thuần đơn ngữ 100% (Tiếng Việt / English / 简体中文).
"""

from __future__ import annotations

import json
import os

CG_CAT_LABELS_I18N = {
    "shikigami": {"vi": "CG Thức Thần", "en": "Shikigami CG", "zh": "式神CG"},
    "story": {"vi": "Cốt Truyện Chính", "en": "Main Story Arc", "zh": "主线剧情"},
    "collab": {"vi": "Liên Động & Kỷ Niệm", "en": "Collab & Anniversary", "zh": "联动与庆典"},
    "onmyoji": {"vi": "Âm Dương Sư", "en": "Onmyoji Masters", "zh": "阴阳师主角"},
}

# Danh sách 69 CG chính thức (id, cat, date, mp4, remote_cover, hero_cns, title_i18n, synopsis_i18n, dialogue_i18n)
OFFICIAL_CG_ARCHIVE_RAW = [
    (
        "cg_01", "shikigami", "2026-12-07",
        "https://yys.v.netease.com/r/video/20261207/f82b4df5-e480-4b9f-9d6e-38ca727e34d2.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video-big/025.jpg",
        ["刻世命"],
        {"vi": "Mệnh Cục Vô Quy — CG Khắc Thế Mệnh", "en": "Fate of No Return — Keshiming CG", "zh": "全新CG：命局无归"},
        {
            "vi": "Giữa vòng xoáy nhân quả của thời khắc chuyển giao vận mệnh, Khắc Thế Mệnh khắc từng đường tơ định mệnh lên bàn cờ thế gian, đối mặt với ván cờ không lối thoái lui để giành lại sinh cơ cho chúng sinh.",
            "en": "Amidst the turning wheel of karma, Keshiming carves threads of destiny across the mortal board, stepping into a game of no return to seize a sliver of hope for all living beings.",
            "zh": "因果轮转之际，刻世命以身入局，在无路可退的宿命棋盘之上刻下逆转生机的命轨。",
        },
        {
            "vi": [
                "「Ván cờ định mệnh một khi đã khai cuộc, vốn dĩ chẳng có đường quay đầu.」",
                "「Nếu thiên mệnh đã khép lại mọi lối đi, ta sẽ tự tay khắc nên kết cục mới!」",
            ],
            "en": [
                "\"Once the game of fate begins, there is never a path back.\"",
                "\"If heaven seals every road ahead, I shall carve a new ending with my own hands!\"",
            ],
            "zh": [
                "「命局既启，本就无路可归。」",
                "「若天命封绝前路，我便亲手刻下新的终局！」",
            ],
        },
    ),
    (
        "cg_02", "shikigami", "2026-11-09",
        "https://yys.v.netease.com/r/video/20261109/565fe364-5ec1-4f45-bbba-9bb4d4f2ec59.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video-big/024.jpg",
        ["笼梦祸津神", "祸津神"],
        {"vi": "Họa Chí Vô Nhật — CG Lung Mộng Họa Tân Thần", "en": "Eclipse of Calamity — Dreamweaver Magatsuhi CG", "zh": "祸至无日"},
        {
            "vi": "Tai ương che khuất ánh mặt trời, Lung Mộng Họa Tân Thần dệt nên chiếc lồng mộng ảo ôm trọn những nỗi thống khổ và ác niệm của thế gian để ngăn thảm họa nhấn chìm thực tại.",
            "en": "As calamity blots out the sun, Dreamweaver Magatsuhi weaves a labyrinth of dreams to cage the world's malice and sorrow before catastrophe consumes reality.",
            "zh": "灾厄蔽日之时，笼梦祸津神以梦境为笼，将世间苦厄与恶念尽数收纳。",
        },
        {
            "vi": [
                "「Khi tai họa che lấp ánh nhật quang, hãy để giấc mộng này giam giữ mọi bi thương.」",
                "「Đừng sợ hãi bóng tối — trong lồng mộng của ta, ác mộng sẽ không thể chạm tới ngươi.」",
            ],
            "en": [
                "\"When calamity swallows the sunlight, let this dream cage every sorrow.\"",
                "\"Fear not the dark—within my woven dream, nightmares shall never reach you.\"",
            ],
            "zh": [
                "「祸至无日之时，便由这梦笼收尽悲欢。」",
                "「不必畏惧黑暗，在我的梦境之中，厄运再难触及你分毫。」",
            ],
        },
    ),
    (
        "cg_03", "shikigami", "2026-10-27",
        "https://yys.v.netease.com/r/video/20261027/73edbfed-c77f-4bd9-9ecb-91e62296529a.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/023-1.jpg",
        ["大天狗·高天铁羽", "大天狗"],
        {"vi": "Phi Vũ Lăng Vân — CG UR Đại Thiên Cẩu Cao Thiên Thiết Vũ", "en": "Iron Wings Above the Clouds — UR Takamagahara Ootengu CG", "zh": "飞羽凌云"},
        {
            "vi": "Khoác lên đôi cánh thép rèn từ phong lôi Cao Thiên Nguyên, Đại Thiên Cẩu xé toạc tầng mây bão tố, khẳng định đại nghĩa tự do không khuất phục trước bất kỳ xiềng xích thần quyền nào.",
            "en": "Clad in iron wings forged amidst Takamagahara's tempests, Ootengu pierces the storm clouds to uphold his own ideal of justice, unbound by divine chains.",
            "zh": "身披高天风雷铸就的铁羽，大天狗振翅冲破云霄风暴，以自由之风贯行心中大义。",
        },
        {
            "vi": [
                "「Đôi cánh thép này không vỗ vì thần linh, mà vỗ vì đại nghĩa trong tim ta!」",
                "「Dù cuồng phong vạn dặm cản lối, ta vẫn bay vút lên chín tầng mây!」",
            ],
            "en": [
                "\"These iron wings beat not for the gods, but for the justice within my heart!\"",
                "\"Even if ten thousand tempests bar my way, I shall soar beyond the clouds!\"",
            ],
            "zh": [
                "「此身铁羽，不为神明而振，只为吾心大义！」",
                "「纵使狂风万里阻道，亦当凌云直上！」",
            ],
        },
    ),
    (
        "cg_04", "shikigami", "2026-10-08",
        "https://yys.v.netease.com/r/video/20261008/09aa91b9-efb3-4fbd-b15b-057b690189fe.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/022-1.jpg",
        ["咲耶", "石长姬"],
        {"vi": "Thập Thử Nhất Thuấn — CG Tiếu Gia & Thạch Trường Cơ", "en": "To Cherish This Fleeting Instant — Sakuya & Iwanaga-hime CG", "zh": "拾此一瞬"},
        {
            "vi": "Một người rực rỡ nhưng mong manh như hoa anh đào nở rồi tàn, một người trường tồn bất diệt như đá núi cô độc — hai chị em Tiếu Gia và Thạch Trường Cơ tìm thấy ý nghĩa vĩnh cửu trong khoảnh khắc giao hòa ngắn ngủi.",
            "en": "One radiant yet ephemeral as cherry blossoms, the other enduring as eternal stone—sisters Sakuya and Iwanaga-hime discover eternity within a single shared fleeting moment.",
            "zh": "一人如繁花绚烂易逝，一人如磐石亘古长存——咲耶与石长姬在短暂交汇的一瞬寻得永恒。",
        },
        {
            "vi": [
                "「Hoa nở chỉ trong chốc lát, nhưng vẻ đẹp của khoảnh khắc ấy đủ sánh ngang vĩnh hằng.」",
                "「Đá núi ngàn năm lạnh lẽo, chỉ vì nâng niu một cánh hoa rơi mà biết thế nào là ấm áp.」",
            ],
            "en": [
                "\"A blossom blooms for a fleeting breath, yet its beauty rivals eternity.\"",
                "\"Cold stone endures a thousand years, learning warmth only to cradle a falling petal.\"",
            ],
            "zh": [
                "「花开虽只一瞬，其绚烂亦足以比肩永恒。」",
                "「磐石千年寂冷，只为拾起那一片落花而知晓温柔。」",
            ],
        },
    ),
    (
        "cg_05", "collab", "2026-09-07",
        "https://yys.v.netease.com/r/video/20260907/9a77a8ae-24c0-4c9f-9a4c-8520d644b458.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/021-1.jpg",
        ["葛叶", "天照", "不知火"],
        {"vi": "Thập Quang Vĩnh Hằng — Đại Lễ Kỷ Niệm Bình An Kinh", "en": "Eternal Gleam of Ten Years — Heian-Kyo Anniversary CG", "zh": "拾光永恒"},
        {
            "vi": "Thước phim kỷ niệm hành trình gắn kết giữa Âm Dương Sư và Bách Quỷ Bình An Kinh qua bao mùa xuân thu, nơi mỗi lời khế ước đều hóa thành ánh sáng vĩnh hằng.",
            "en": "An anniversary cinematic celebrating the enduring bond between Onmyoji Masters and the spirits of Heian-Kyo across the seasons, where every pact shines eternally.",
            "zh": "致敬平安京百鬼与阴阳师携手走过的漫长岁月，每一道契约之光皆化作永恒回忆。",
        },
        {
            "vi": [
                "「Năm tháng đổi dời, chỉ có khế ước giữa chúng ta mãi rực sáng nơi sân viện Bình An Kinh.」",
            ],
            "en": [
                "\"Seasons pass and change, yet our pact forever illuminates the courtyard of Heian-Kyo.\"",
            ],
            "zh": [
                "「岁月流转，唯有你我缔结的契约，始终照亮平安京的庭院。」",
            ],
        },
    ),
    (
        "cg_06", "shikigami", "2026-07-16",
        "https://yys.v.netease.com/r/video/20260716/faa53748-538a-4bd7-b0ad-58f0990cdecd.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/020-2.jpg",
        ["不相狐禅"],
        {"vi": "Hồng Hồ Thiên Vận — CG Bất Tương Hồ Thiền", "en": "Zen of Fortune Fox — Inari Fox Zen CG", "zh": "洪狐天运"},
        {
            "vi": "Giữa chốn phồn hoa hư thực của nhân gian, Bất Tương Hồ Thiền mỉm cười thấu thị nhân duyên, dùng trí huệ thiền định hóa giải tham sân và xoay chuyển vận may cho kẻ hữu duyên.",
            "en": "Amid the illusions of mortal prosperity, Inari Fox Zen sees through karmic ties with a serene smile, guiding the fortunate away from greed toward true serenity.",
            "zh": "红尘虚实之间，不相狐禅笑看世间因果气运，以禅心点化迷途之人。",
        },
        {
            "vi": ["「Phúc hay họa trên đời, suy cho cùng đều khởi từ một niệm trong tâm ngươi.」"],
            "en": ["\"Good fortune or calamity in this world ultimately arises from a single thought in your heart.\""],
            "zh": ["「世间气运祸福，归根结底不过起于你心中一念。」"],
        },
    ),
    (
        "cg_07", "shikigami", "2026-05-25",
        "https://yys.v.netease.com/r/video/20260525/28c44c4e-fc9b-4eee-bef3-299cd1bcdbbf.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/019-2.jpg",
        ["思金神"],
        {"vi": "Kim Sa Phúc Uy — CG Tư Kim Thần", "en": "Golden Sands of Wisdom — Omoikane CG", "zh": "金砂福威"},
        {
            "vi": "Vị thần trí tuệ Tư Kim Thần cân đong từng hạt cát vàng của tri thức và mưu lược, tính toán vạn kế sách nhằm giữ vững trật tự giữa thần giới và nhân gian.",
            "en": "Omoikane, deity of wisdom and counsel, weighs every grain of golden sand to devise strategies preserving balance between the divine and mortal realms.",
            "zh": "智慧之神思金神执掌金砂与谋略，于万千变数中推演守护世间秩序的最优解。",
        },
        {
            "vi": ["「Mọi biến số dưới gầm trời đều đã nằm trong bàn tính kim sa của ta.」"],
            "en": ["\"Every variable beneath the heavens has already been weighed within my golden sands.\""],
            "zh": ["「天下万般变数，皆已落入这金砂推演之中。」"],
        },
    ),
    (
        "cg_08", "shikigami", "2026-06-22",
        "https://yys.v.netease.com/r/video/20260622/540d5790-8e87-47bb-8dff-05ad1c50246f.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/018-2.jpg",
        ["天火命铃彦姬", "铃彦姬"],
        {"vi": "Chấp Hỏa Liêu Nguyên — CG Thiên Hỏa Mệnh Linh Ngạn Cơ", "en": "Torch That Ignites the Tundra — Ignis Suzuhikohime CG", "zh": "执火燎原"},
        {
            "vi": "Ngọn thánh hỏa bất diệt trong tim Linh Ngạn Cơ bùng lên giữa tuyết trắng giá băng, thiêu rụi màn đêm lạnh lẽo để mở đường sống cho bộ tộc nơi phương Bắc.",
            "en": "Suzuhikohime's undying sacred flame erupts across the frozen tundra, burning through the endless winter night to light a path of survival for her people.",
            "zh": "天火命铃彦姬高举不灭神火，于冰原长夜中燃起燎原烈焰，照亮族人前路。",
        },
        {
            "vi": ["「Chỉ cần trái tim này còn đập, ngọn lửa thần trên tay ta sẽ không bao giờ tắt!」"],
            "en": ["\"So long as this heart still beats, the sacred flame in my hands shall never die!\""],
            "zh": ["「只要这颗心仍在跳动，我手中的神火便永不熄灭！」"],
        },
    ),
    (
        "cg_09", "shikigami", "2026-04-27",
        "https://yys.v.netease.com/r/video/20260427/68be4698-2533-4ab9-ad2d-ec468fdbb49a.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/017-2.png",
        ["毗沙门天", "百羽凤凰火"],
        {"vi": "Tỉnh Thế Đạt Quan — CG Tỳ Sa Môn Thiên & Bách Vũ Phượng Hoàng Hỏa", "en": "Awakening Beyond Illusion — Bishamonten & Plumed Hououka CG", "zh": "醒世达观"},
        {
            "vi": "Trước cảnh trần thế chìm trong mê chấp, Tỳ Sa Môn Thiên cùng ngọn lửa niết bàn của Bách Vũ Phượng Hoàng Hỏa thức tỉnh nhân tâm khỏi ảo ảnh danh lợi.",
            "en": "Confronting a world lost in delusion, Bishamonten and Plumed Hououka's nirvana flames awaken mortal hearts from fleeting illusions.",
            "zh": "面对沉沦执念的世人，毗沙门天与百羽凤凰火以破妄之焰唤醒尘世迷梦。",
        },
        {
            "vi": ["「Khi rũ bỏ chấp niệm hư vinh, ngươi mới nhìn thấy chân tướng thật sự của thế gian.」"],
            "en": ["\"Only by shedding vain obsessions will you behold the true face of this world.\""],
            "zh": ["「唯有放下虚妄执念，方能得见世间真容。」"],
        },
    ),
    (
        "cg_10", "shikigami", "2026-03-31",
        "https://yys.v.netease.com/r/video/20260331/83545b6f-592f-49de-b731-67e96a7abe6b.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/016-2.png",
        ["蚀月吸血姬", "吸血姬"],
        {"vi": "Dạ Kiến Tiền Sự — CG Thực Nguyệt Hấp Huyết Cơ", "en": "Memories Under the Blood Moon — Eclipse Vampira CG", "zh": "夜见前事"},
        {
            "vi": "Dưới vầng trăng máu bị che khuất, Thực Nguyệt Hấp Huyết Cơ đối diện với ký ức dịu dàng đã mất của quá khứ và chấp nhận đôi cánh bóng đêm để tự định đoạt số phận.",
            "en": "Beneath an eclipsed blood moon, Eclipse Vampira confronts tender memories of her lost past and embraces her wings of night to master her own fate.",
            "zh": "血月蚀夜之下，蚀月吸血姬直面往昔温柔残影，展露夜翼掌控自身宿命。",
        },
        {
            "vi": ["「Đêm trăng khuyết năm ấy đã khép lại quá khứ, từ nay bóng đêm là bầu trời của riêng ta.」"],
            "en": ["\"That eclipsed moon closed the door on my past; from tonight, the darkness is my sky.\""],
            "zh": ["「那轮蚀月已将往事封存，今后这片夜空由我主宰。」"],
        },
    ),
    (
        "cg_11", "shikigami", "2026-03-06",
        "https://yys.v.netease.com/r/video/20260306/ba177c2f-ea80-4fff-9904-c2b3256a7637.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/015-2.png",
        ["市加美"],
        {"vi": "Quỷ Dạ Bách Hí — CG Thị Gia Mỹ", "en": "Night Parade of a Hundred Plays — Ichikami CG", "zh": "诡夜百戏"},
        {
            "vi": "Đèn lồng chợ đêm bật sáng, Thị Gia Mỹ mở màn vở kịch kỳ ảo giữa ranh giới người và yêu, nơi mọi lời ước nguyện đều phải trả bằng cái giá xứng đáng.",
            "en": "As night-market lanterns flare to life, Ichikami raises the curtain on an eerie theatrical masquerade where every mortal wish demands an equal price.",
            "zh": "夜市灯火骤亮，市加美拉开人与妖交织的百戏帷幕，见证每一桩愿望背后的代价。",
        },
        {
            "vi": ["「Sân khấu đêm nay đã sáng đèn, vị khách tiếp theo muốn đổi thứ gì lấy ước nguyện của mình?」"],
            "en": ["\"Tonight's stage is lit—what will our next guest trade for their heart's desire?\""],
            "zh": ["「诡夜戏台已启，下一位客人，想用什么交换你的心愿？」"],
        },
    ),
    (
        "cg_12", "shikigami", "2026-02-09",
        "https://yys.v.netease.com/r/video/20260209/2636f382-caa9-44c7-a7b0-1c99346290d7.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/014-2.png",
        ["灼华桃花妖", "桃花妖"],
        {"vi": "Hoa Khai Như Ngộ — CG Chước Hoa Đào Hoa Yêu", "en": "When Peach Blossoms Meet Again — Blossoming Momo CG", "zh": "花开如晤"},
        {
            "vi": "Mùa xuân trở lại trên cành đào rực rỡ, Chước Hoa Đào Hoa Yêu giữ trọn lời hẹn ước năm xưa, dùng sức sống của muôn hoa sưởi ấm những cuộc trùng phùng.",
            "en": "Spring returns in radiant peach blossoms as Blossoming Momo fulfills her cherished promise, breathing life and warmth into long-awaited reunions.",
            "zh": "春风拂过灼灼桃枝，灼华桃花妖信守昔日约定，以满树芳华迎接久别重逢。",
        },
        {
            "vi": ["「Mỗi mùa hoa đào nở rộ, chính là lời nhắn rằng ta vẫn luôn chờ ngày gặp lại cố nhân.」"],
            "en": ["\"Every season the peach blossoms bloom is my promise that I still await our reunion.\""],
            "zh": ["「年年桃花盛放之时，便是我与故人重逢如晤之约。」"],
        },
    ),
    (
        "cg_13", "shikigami", "2026-02-09",
        "https://yys.v.netease.com/r/video/20260209/799d096c-27e7-45f5-bb73-8d0960ffffa6.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/013-2.png",
        ["葛叶"],
        {"vi": "Quy Hồ Dao — CG Cát Diệp (Mẫu Thân Của Tình Minh)", "en": "Ballad of the Returning Fox — Kuzunoha CG", "zh": "归狐谣"},
        {
            "vi": "Khúc đồng dao rừng Tín Thái vang vọng trong tuyết trắng: Bạch Hồ Cát Diệp nén nỗi đau chia ly đứa con thơ An Bội Tình Minh để quay về rừng sâu, để lại tình mẫu tử bất diệt bảo hộ con suốt đời.",
            "en": "A lullaby echoes through Shinoda Forest as the white fox Kuzunoha parts tearfully from her young son Abe no Seimei, leaving behind a mother's eternal protective blessing.",
            "zh": "信太森的童谣在风雪中回响，白狐葛叶忍痛辞别幼子晴明重归山林，留下守护一生的母爱祝祷。",
        },
        {
            "vi": [
                "「Nếu nhớ thương ta, hãy đến tìm nơi rừng Tín Thái... lá sắn dây xanh biếc vẫn mãi ngóng về con.」",
                "「Dù mẹ phải quay về cõi yêu hồ, hộ ấn này sẽ thay mẹ che chở Tình Minh bình an khôn lớn.」",
            ],
            "en": [
                "\"Should you ever miss me, come seek the depths of Shinoda Forest... where kudzu leaves forever watch over you.\"",
                "\"Though I must return to the fox realm, this ward shall guard you in my stead as you grow, Seimei.\"",
            ],
            "zh": [
                "「恋しくば寻ね来てみよ，信太之森的葛叶永远守望着你。」",
                "「纵使母亲重归妖狐之境，这道护印亦会替我护佑晴明一生平安。」",
            ],
        },
    ),
    (
        "cg_14", "shikigami", "2026-01-12",
        "https://yys.v.netease.com/r/video/20260112/8a5dfdff-b534-4530-9022-43448f3fbef7.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/012-2.png",
        ["神无月"],
        {"vi": "Nguyệt Tự Trường Mộng Thăng — CG Thần Vô Nguyệt", "en": "Moon Rising From an Endless Dream — Kannazuki CG", "zh": "月自长梦升"},
        {
            "vi": "Trong tháng mười vắng bóng chư thần, Thần Vô Nguyệt nâng vầng trăng trong trẻo từ giấc mộng dài để dẫn lối cho những linh hồn lạc bước giữa đêm sương.",
            "en": "During the tenth month when the gods depart, Kannazuki raises a tranquil moon from an endless dream to guide lost souls through the mist.",
            "zh": "众神离席的神无之月，她自漫长梦境中托起清辉明月，为迷途旅人照亮归路。",
        },
        {
            "vi": ["「Tháng không có thần linh che chở, hãy để ánh trăng trong giấc mộng của ta soi đường cho ngươi.」"],
            "en": ["\"In the month devoid of gods, let the moonlight born of my dream illuminate your path.\""],
            "zh": ["「神明不在的月份里，便由我梦中升起的明月为你引路。」"],
        },
    ),
    (
        "cg_15", "shikigami", "2025-12-15",
        "https://yys.v.netease.com/r/video/20251215/8ded9188-df8a-42eb-af2c-97ce9a24702a.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/011-2.png",
        ["梦山白藏主", "白藏主"],
        {"vi": "Hồ Mộng Chi Thủ — CG Mộng Sơn Bạch Tạng Chủ", "en": "Guardian of Mount Yumeyama — Hakuzosu Unbound CG", "zh": "狐梦之守"},
        {
            "vi": "Trở về Mộng Sơn nơi khởi nguồn ký ức tự do, Bạch Tạng Chủ thức tỉnh bản năng Bạch Hồ kiêu hãnh nhưng vẫn khắc cốt ghi tâm lời thề bảo vệ người chủ nhân quan trọng nhất.",
            "en": "Returning to Mount Yumeyama where his memories began, Hakuzosu awakens his untamed white-fox spirit while holding fast to his oath to shield his cherished master.",
            "zh": "重返梦山寻回最初的自由之风，梦山白藏主觉醒白狐真姿，以性命践行守护重要之人的誓言。",
        },
        {
            "vi": ["「Dù ở Mộng Sơn hay Bình An Kinh, lời thề dùng sinh mạng bảo vệ người của ta chưa từng thay đổi!」"],
            "en": ["\"Whether on Mount Yumeyama or in Heian-Kyo, my vow to guard you with my life never wavers!\""],
            "zh": ["「无论身处梦山还是平安京，我以生命守护那位大人的誓言，从未改变！」"],
        },
    ),
    (
        "cg_16", "shikigami", "2025-11-14",
        "https://yys.v.netease.com/r/video/20251114/febddbd7-aa3f-46c5-b1c5-f744f62d5660.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/010-2.png",
        ["梦引蝴蝶精", "蝴蝶精"],
        {"vi": "Nhập Mộng Giai Hành — CG Mộng Dẫn Hồ Điệp Tinh", "en": "Journeying Together Through Dreams — Dreamguide Butterfly CG", "zh": "入梦偕行"},
        {
            "vi": "Tiếng trống tay khẽ ngân cùng đôi cánh bướm phát sáng, Mộng Dẫn Hồ Điệp Tinh bước vào những cơn ác mộng sâu thẳm nhất để xoa dịu nỗi sợ và đưa người lạc lối về bờ bình yên.",
            "en": "With gentle hand-drum chimes and luminous wings, Dreamguide Butterfly enters troubled nightmares to soothe sorrow and lead lost dreamers home.",
            "zh": "铃鼓轻响、蝶翼生辉，梦引蝴蝶精步入幽深梦境，抚平梦魇，引领迷失者安然归来。",
        },
        {
            "vi": ["「Đừng khóc nữa nhé, hãy theo ánh sáng trên đôi cánh bướm của ta rời khỏi cơn ác mộng này.」"],
            "en": ["\"Weep no more—follow the glow upon my butterfly wings out of this nightmare.\""],
            "zh": ["「别害怕，跟随我蝶翼上的微光，一起走出这场噩梦吧。」"],
        },
    ),
    (
        "cg_17", "shikigami", "2025-10-21",
        "https://yys.v.netease.com/r/video/20251021/935d6eb5-4fc1-41d3-8228-e1946b5ff6bf.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/09-2.png",
        ["妖刀姬·绯夜猎刃", "妖刀姬"],
        {"vi": "Dạ Liệp Tương Khởi — CG UR Yêu Đao Cơ Phi Dạ Liệp Nhận", "en": "The Scarlet Night Hunt Begins — UR Scarlet Nocturne Yoto Hime CG", "zh": "夜猎将启"},
        {
            "vi": "Không còn bị sát khí của yêu đao chi phối, Yêu Đao Cơ trong sắc đỏ màn đêm hoàn toàn làm chủ lưỡi kiếm của mình, biến sức mạnh đáng sợ thành lưỡi đao săn lùng tà ác để bảo vệ kẻ yếu.",
            "en": "No longer enslaved by her cursed blade's bloodlust, Yoto Hime masters her crimson sword in the dead of night, turning feared power into a hunt against evil.",
            "zh": "不再受妖刀杀意支配，绯夜之下的妖刀姬彻底掌控锋芒，化畏惧之力为猎杀邪祟的利刃。",
        },
        {
            "vi": ["「Lưỡi đao này từng khiến ta khiếp sợ... nhưng đêm nay, ta mới là chủ nhân của cuộc đi săn!」"],
            "en": ["\"This blade once terrified me... yet tonight, I alone command the hunt!\""],
            "zh": ["「这柄刀曾令我畏惧……但今夜，我才是这场狩猎的主人！」"],
        },
    ),
    (
        "cg_18", "shikigami", "2025-10-09",
        "https://yys.v.netease.com/r/video/20251009/11d7a395-749b-49f0-b673-6647b174655d.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/08-2.png",
        ["平将门"],
        {"vi": "Thú Nhật Chi Quyết — CG Bình Tướng Môn", "en": "Duel to Hunt the Blazing Sun — Taira no Masakado CG", "zh": "狩日之决"},
        {
            "vi": "Vị tướng quân bất khuất Bình Tướng Môn giương kiếm hướng thẳng về phía thái dương thiêu đốt trên bầu trời, thề dùng ý chí phàm nhân chém tan ách áp bức của thần quyền.",
            "en": "Unyielding general Taira no Masakado raises his blade straight toward the scorching sun, swearing to shatter oppressive fate through indomitable mortal resolve.",
            "zh": "不屈名将平将门横刀直指苍穹烈日，以凡人之躯挥出逆抗宿命与暴政的决绝一击。",
        },
        {
            "vi": [
                "「Nếu mặt trời trên cao chỉ biết thiêu đốt bách tính, ta nguyện vung đao săn lấy vầng thái dương ấy!」",
            ],
            "en": [
                "\"If the sun above only scorches the common people, I shall raise my sword and hunt down the sun itself!\"",
            ],
            "zh": [
                "「若高天烈日只知灼烧苍生，吾便横刀猎日，斩破这苍穹！」",
            ],
        },
    ),
    (
        "cg_19", "shikigami", "2025-09-08",
        "https://yys.v.netease.com/r/video/20250908/12343963-7738-4125-a257-d1181b7b18be.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/07-2.png",
        ["雪御前"],
        {"vi": "Băng Hỏa Vĩnh Tẫn — CG Tuyết Ngự Tiền", "en": "Frost and Flame to Eternal Ash — Yuki Gozen CG", "zh": "冰火永烬"},
        {
            "vi": "Giữa chiến trường rực lửa và băng giá vĩnh cửu phương Bắc, Tuyết Ngự Tiền rút thanh kiếm băng Long Đảm chém tắt biển lửa xâm lăng, một mình gánh vác vận mệnh cố hương.",
            "en": "Amid clashing fire and eternal northern frost, Yuki Gozen draws her frost blade Gentian to extinguish invading flames and shoulder her homeland's fate.",
            "zh": "冰原与烈火交锋之地，雪御前拔出龙胆冰刃斩灭漫天劫火，独身守护北境故土。",
        },
        {
            "vi": [
                "「Khi lưỡi đao này rời vỏ, bão tuyết sẽ lặng ngừng và mọi ngọn lửa tà ác đều hóa tro tàn!」",
            ],
            "en": [
                "\"When this blade leaves its scabbard, blizzards stand still and every wicked flame turns to ash!\"",
            ],
            "zh": [
                "「此刃既出，风雪立止，万般劫火皆归永烬！」",
            ],
        },
    ),
    (
        "cg_20", "collab", "2025-08-04",
        "https://yys.v.netease.com/r/video/20250804/7855b772-242b-4a07-816c-35e85d60937d.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/06-2.png",
        ["木之本樱", "李小狼", "知世&小可", "雪兔&月"],
        {"vi": "Khởi Chương Kỳ Lữ — CG Liên Động Thủ Lĩnh Thẻ Bài Sakura", "en": "Wondrous Journey Prologue — Cardcaptor Sakura Crossover CG", "zh": "《阴阳师》×魔卡少女樱联动PV-绮旅序章"},
        {
            "vi": "Phép thuật từ những Thẻ Bài Sakura mở ra cánh cổng dẫn Sakura, Syaoran, Tomoyo & Kero cùng Yukito & Yue đặt chân đến Bình An Kinh trong chuyến phiêu lưu kỳ diệu.",
            "en": "Magic from the Sakura Cards opens a dimensional gate bringing Sakura, Syaoran, Tomoyo & Kero, and Yukito & Yue into Heian-Kyo for an enchanting adventure.",
            "zh": "小樱牌的魔力开启时空之门，木之本樱、李小狼、知世与小可、雪兔与月降临平安京展开奇幻旅程。",
        },
        {
            "vi": ["「Hỡi chiếc chìa khóa ẩn chứa sức mạnh của những vì sao, hãy hiện nguyên hình trước mặt ta — Giải phong ấn!」"],
            "en": ["\"O key that hides the power of the stars, reveal your true form before me—Release!\""],
            "zh": ["「隐藏着星星力量的钥匙啊，在我面前显示你真正的力量——封印解除！」"],
        },
    ),
    (
        "cg_21", "shikigami", "2025-07-15",
        "https://yys.v.netease.com/r/video/20250715/07fc9bcc-7eb0-4463-bfea-49f1cf309aae.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/01-2.png",
        ["云间不见岳", "不见岳"],
        {"vi": "Vân Thâm Bất Kiến — CG Vân Gian Bất Kiến Nhạc", "en": "Beyond the Deepest Clouds — Cloudpeak Fukengaku CG", "zh": "云深不见"},
        {
            "vi": "Ẩn mình nơi biển mây vạn trượng, thần sơn Vân Gian Bất Kiến Nhạc lặng lẽ nâng đỡ non sông và lắng nghe ước nguyện bình dị của con người suốt ngàn năm.",
            "en": "Veiled high within boundless seas of cloud, mountain deity Cloudpeak Fukengaku quietly shelters the land and listens to mortal prayers across millennia.",
            "zh": "云海深处山岳无言，云间不见岳伫立苍穹之巅，千年如一日守护脚下万家生灵。",
        },
        {
            "vi": ["「Mây mù che khuất đỉnh núi, nhưng lòng từ bi của non cao vẫn luôn ở ngay bên cạnh thế nhân.」"],
            "en": ["\"Clouds may veil the mountain peak, yet its gentle protection remains ever beside humanity.\""],
            "zh": ["「云深虽不见山岳，山灵的庇佑却从未离开世人身边。」"],
        },
    ),
    (
        "cg_22", "shikigami", "2025-06-10",
        "https://yys.v.netease.com/r/video/20250610/4590d868-5568-4427-a799-071c8ba684dd.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/04-2.png",
        ["时曜泷夜叉姬", "泷夜叉姬"],
        {"vi": "Hỏa Chiếu Quy Đồ — CG Thời Diệu Lung Dạ Xoa Cơ", "en": "Flames Lighting the Way Home — Chronos Takiyashahime CG", "zh": "火照归途"},
        {
            "vi": "Vượt qua vòng lặp vô tận của Nhật Luân Thành, Thời Diệu Lung Dạ Xoa Cơ nắm giữ ánh sáng thời gian thực sự để dẫn dắt thần dân thoát khỏi quá khứ giam cầm.",
            "en": "Breaking free from Castle of the Sun's endless time loop, Chronos Takiyashahime commands the light of time to lead her people home toward tomorrow.",
            "zh": "跨越日轮之城的无尽轮回，时曜泷夜叉姬执掌真正的时间耀光，照亮故人归途。",
        },
        {
            "vi": ["「Thời gian không còn giam cầm chúng ta nữa — bình minh thực sự cuối cùng đã tới rồi.」"],
            "en": ["\"Time shall imprison us no longer—the true dawn has finally arrived.\""],
            "zh": ["「时间再也无法囚禁我们——真正的黎明，终于到来了。」"],
        },
    ),
    (
        "cg_23", "story", "2025-05-13",
        "https://yys.v.netease.com/r/video/20250513/7bd5f61f-595b-46fb-b9d2-5619b0049026.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/05-2.png",
        ["卑弥呼", "泷夜叉姬"],
        {"vi": "Nhật Luân Chi Thành • Tà Ma Đài (Hạ Thiên) — CG Ti Di Hô", "en": "Castle of the Sun: Yamatai Finale — Himiko CG", "zh": "日轮之城·邪马台篇·下篇"},
        {
            "vi": "Hồi kết bi tráng tại vương quốc cổ Tà Ma Đài: Nữ vương Ti Di Hô đối diện sự thật về khát vọng ngưng đọng thời gian và sự giải thoát khỏi ảo mộng vĩnh hằng.",
            "en": "The dramatic climax in ancient Yamatai as Queen Himiko confronts the truth behind her wish to freeze time and finally releases the realm from eternal illusion.",
            "zh": "邪马台终章决战，女王卑弥呼直面凝固时光背后的执念真相，解开永恒幻梦的枷锁。",
        },
        {
            "vi": ["「Ta từng ngỡ giữ thời gian đứng yên là hạnh phúc, nào ngờ tương lai mới là món quà quý giá nhất.」"],
            "en": ["\"I once believed freezing time meant happiness, never realizing tomorrow is the most precious gift.\""],
            "zh": ["「我曾以为留住时间便是幸福，却忘了迈向明天才是最珍贵的馈赠。」"],
        },
    ),
    (
        "cg_24", "story", "2025-04-21",
        "https://yys.v.netease.com/r/video/20250421/b1c1f369-8092-4dcc-adac-e97526718762.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/03-2.png",
        ["卑弥呼", "泷夜叉姬"],
        {"vi": "Nhật Luân Chi Thành • Tà Ma Đài (Thượng Thiên)", "en": "Castle of the Sun: Yamatai Part I — Himiko CG", "zh": "日轮之城·邪马台篇·上篇"},
        {
            "vi": "Bí ẩn khởi nguồn của Nhật Luân Chi Thành dần hé lộ khi cánh cổng dẫn về vương đô cổ Tà Ma Đài mở ra cùng bóng dáng uy nghiêm của Nữ vương mặt trời Ti Di Hô.",
            "en": "The origin mystery of the Castle of the Sun unfolds as the gate to ancient Yamatai opens, revealing Sun Queen Himiko's majestic reign.",
            "zh": "日轮之城本源揭晓，通往古国邪马台的大门开启，太阳女王卑弥呼威严降临。",
        },
        {
            "vi": ["「Dưới ánh thái dương của Tà Ma Đài, không một ai phải nếm trải nỗi đau chia ly nữa.」"],
            "en": ["\"Beneath Yamatai's eternal sun, none shall ever suffer the sorrow of parting again.\""],
            "zh": ["「在邪马台的太阳之下，不会再有任何人承受离别之苦。」"],
        },
    ),
    (
        "cg_25", "collab", "2025-03-19",
        "https://yys.v.netease.com/r/video/20250319/7edaa049-3fa2-447f-be37-54fc9c52aa67.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/49.png",
        ["初音未来", "镜音铃·连", "巡音流歌"],
        {"vi": "Tuần Mộng Chi Âm — CG Liên Động Hatsune Miku Đợt 2", "en": "Melody Across Dreams — Hatsune Miku Crossover CG", "zh": "阴阳师×初音未来联动第二弹：巡梦之音"},
        {
            "vi": "Sân khấu ánh sáng huyền ảo bừng nở giữa đêm hội Bình An Kinh khi Hatsune Miku, Kagamine Rin & Len và Megurine Luka hòa giọng kết nối hai thế giới bằng âm nhạc.",
            "en": "A dazzling stage of light blooms across Heian-Kyo as Hatsune Miku, Kagamine Rin & Len, and Megurine Luka unite two worlds through song.",
            "zh": "璀璨音律点亮平安京夜空，初音未来、镜音铃·连与巡音流歌同台献唱，以歌声连接异界羁绊。",
        },
        {
            "vi": ["「Khi giai điệu vang lên từ trái tim, mọi khoảng cách không gian và thời gian đều tan biến!」"],
            "en": ["\"When melodies echo from the heart, every boundary of time and space melts away!\""],
            "zh": ["「当心底的旋律响起，跨越时空的羁绊便在此刻相连！」"],
        },
    ),
    (
        "cg_26", "shikigami", "2025-01-13",
        "https://yys.v.netease.com/r/video/20250113/e166fad7-34bd-423d-a3f9-29fc1a16162d.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/46.png",
        ["瑶音紧那罗", "紧那罗"],
        {"vi": "Tấu Thế Chi Yến — CG Dao Âm Khẩn Na La", "en": "Symphony of the New Dawn — Melodic Kinnara CG", "zh": "奏世之宴"},
        {
            "vi": "Tiếng đàn Tỳ Bà Huyền Tượng ngân vang khúc nhạc thái bình, Dao Âm Khẩn Na La gảy nên ngũ âm rực rỡ xua tan tàn dư bóng tối và chúc phúc cho vạn vật hồi sinh.",
            "en": "Strumming her sacred biwa Genjo, Melodic Kinnara performs a radiant five-note symphony that banishes lingering shadows and blesses a reborn world.",
            "zh": "玄象琵琶奏响盛世华章，瑶音紧那罗指尖五音流转，驱散余暗，为万物新生献上祝歌。",
        },
        {
            "vi": ["「Đêm dài ở Nghiêm Đảo đã qua, khúc nhạc hôm nay xin tấu lên vì bình yên của muôn người.」"],
            "en": ["\"The long night of Itsukushima has passed; today's melody plays for the peace of all.\""],
            "zh": ["「严岛长夜已尽，今日此曲，只为世间安宁而奏。」"],
        },
    ),
    (
        "cg_27", "collab", "2024-12-23",
        "https://yys.v.netease.com/r/video/20241223/2a21e6b3-51f8-46d1-8577-017cf1331dd0.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/45.png",
        ["夏目&猫老师"],
        {"vi": "Hữu Nhân Trướng Kỳ Ngộ — CG Liên Động Natsume & Madara", "en": "Book of Friends Encounter — Natsume & Nyanko-sensei Crossover CG", "zh": "《阴阳师》x《夏目友人帐》联动PV1"},
        {
            "vi": "Chàng thiếu niên dịu dàng Natsume Takashi cùng thầy Mèo Ú Madara ghé thăm Bình An Kinh trong cơn gió ấm áp, viết tiếp những câu chuyện chữa lành giữa người và yêu quái.",
            "en": "Gentle youth Takashi Natsume and Nyanko-sensei visit Heian-Kyo on a warm breeze, sharing heartwarming encounters between humans and yokai.",
            "zh": "温柔少年夏目贵志与猫咪老师造访平安京，在微风暖阳间续写人与妖怪的治愈物语。",
        },
        {
            "vi": ["「Dù là con người hay yêu quái, chỉ cần chân thành thấu hiểu đều có thể trở thành bạn bè trân quý.」"],
            "en": ["\"Whether human or yokai, sincere understanding can turn fleeting meetings into cherished friendships.\""],
            "zh": ["「无论是人类还是妖怪，只要怀着温柔之心相遇，都能结下珍贵的羁绊。」"],
        },
    ),
    (
        "cg_28", "shikigami", "2024-09-30",
        "https://yys.v.netease.com/r/video/20240930/9a1f5030-8487-4558-adf1-d758c1e06ab9.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/124.jpg",
        ["封阳君"],
        {"vi": "Đạp Tuyết Tầm Tung — CG Phong Dương Quân", "en": "Tracking Footprints Across the Snow — Fengyang CG", "zh": "踏雪寻踪"},
        {
            "vi": "Giữa trời tuyết phủ trắng xóa, Phong Dương Quân ung dung dạo bước truy tìm manh mối kỳ án, ẩn sau vẻ tiêu sái là kiếm pháp hàn băng sắc bén tuyệt luân.",
            "en": "Striding calmly across snow-blanketed peaks, Fengyang unravels hidden mysteries while wielding peerless frost-forged swordsmanship beneath an easygoing smile.",
            "zh": "漫天飞雪之中，封阳君踏雪追寻奇案踪迹，潇洒谈笑间尽显凌厉霜寒剑意。",
        },
        {
            "vi": ["「Dấu chân trên tuyết có thể bị gió xóa nhòa, nhưng chân tướng tội ác thì không thể che giấu.」"],
            "en": ["\"Wind may erase footprints in the snow, yet the truth behind a crime can never hide.\""],
            "zh": ["「风雪能掩去足迹，却永远掩不住真相。」"],
        },
    ),
    (
        "cg_29", "collab", "2024-09-09",
        "https://yys.v.netease.com/2024/0909/0d3773d0fea55dcba37035c6b17ab238qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/123.png",
        ["龙珏", "心友犬神"],
        {"vi": "Lãng Du Lữ Thế, Anh Đình Quy Tâm — CG Kỷ Niệm 8 Năm", "en": "Wandering the World, Returning to the Sakura Courtyard — 8th Anniversary CG", "zh": "阴阳师八周年庆CG：浪游旅世，樱庭归心"},
        {
            "vi": "Đi qua vạn dặm giang sơn, gốc anh đào nơi sân viện Bình An Kinh vẫn luôn là chốn quay về ấm áp nhất đón chờ người lữ khách và đàn thức thần thân thương.",
            "en": "No matter how far one journeys across the world, the cherry-blossom courtyard of Heian-Kyo remains the warmest home awaiting every traveler and Shikigami.",
            "zh": "行遍万里山河，落樱缤纷的平安京庭院始终是旅人与众式神最温暖的归处。",
        },
        {
            "vi": ["「Đi khắp chân trời góc bể, nơi có mọi người chờ đợi dưới tán anh đào vẫn là nhà.」"],
            "en": ["\"Across the ends of the earth, wherever companions wait beneath the sakura tree is home.\""],
            "zh": ["「浪游天地万里，有大家守候的樱花庭院，便是归心之处。」"],
        },
    ),
    (
        "cg_30", "shikigami", "2024-09-04",
        "https://yys.v.netease.com/2024/0904/6e9f6bfec5ac2c571885a669610853c4qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/122.png",
        ["龙珏"],
        {"vi": "Vân Hoa Chi Quyển — CG Long Giác", "en": "Scroll of Cloudborne Splendor — Loongjue CG", "zh": "云华之卷"},
        {
            "vi": "Thần long Vân Hoa Thành thức giấc giữa biển mây cuộn trào, Long Giác dùng quyền cước như ngọc thạch phá vỡ tai ương để che chở mảnh đất Vân Hoa trù phú.",
            "en": "Awakening amidst surging clouds over Yunhua City, dragon guardian Loongjue shatters calamity with jade-forged martial might to protect her people.",
            "zh": "云华城神龙自云海苏醒，龙珏以苍劲拳锋击碎灾厄，护佑一方盛景安宁。",
        },
        {
            "vi": ["「Non sông Vân Hoa này do ta trấn giữ, tà ma ngoại đạo chớ hòng xâm phạm nửa bước!」"],
            "en": ["\"I stand guard over Yunhua's mountains and rivers—no evil shall trespass a single step!\""],
            "zh": ["「云华山河由吾镇守，邪魔歪道休想踏入半步！」"],
        },
    ),
    (
        "cg_31", "shikigami", "2024-07-09",
        "https://yys.v.netease.com/2024/0709/caa33a563b84f7802c327036854f9d47qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/120.jpg",
        ["祸津神"],
        {"vi": "Họa Thần Thịnh Yến — CG Họa Tân Thần", "en": "Banquet of the Calamity Goddess — Magatsuhi CG", "zh": "祸神盛宴"},
        {
            "vi": "Bị người đời gán cho tội danh gieo rắc tai ương, Họa Tân Thần gánh chịu mọi lời nguyền rủa để lặng lẽ nuốt chửng uế khí thế gian trong bữa tiệc cô độc.",
            "en": "Branded by mortals as the harbinger of misfortune, Magatsuhi bears their curses in solitude while quietly absorbing the world's corruption.",
            "zh": "背负世人强加的灾厄罪名，祸津神在孤独盛宴中默默吞咽世间污秽与诅咒。",
        },
        {
            "vi": ["「Người đời gọi ta là thần tai họa, nhưng chính lòng tham của họ mới là cội nguồn ác nghiệp.」"],
            "en": ["\"Mortals call me the goddess of calamity, yet their own greed breeds every disaster.\""],
            "zh": ["「世人皆称我为祸神，殊不知人心贪欲方为万祸之源。」"],
        },
    ),
    (
        "cg_32", "shikigami", "2024-06-11",
        "https://yys.v.netease.com/2024/0611/361c8cb171bd09fb32f069890ab61851qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/119.png",
        ["猫川"],
        {"vi": "Tuyền Dũng Tài Doanh — CG Miêu Xuyên", "en": "Hot Springs & Overflowing Fortune — Nekogawa CG", "zh": "泉涌财盈"},
        {
            "vi": "Ông chủ lữ quán suối nước nóng Miêu Xuyên cùng đội mèo phục vụ tất bật đón khách bốn phương, mang tới tiếng cười sảng khoái và tài lộc dồi dào.",
            "en": "Charismatic hot-spring innkeeper Nekogawa and his bustling cat attendants welcome travelers from afar with steaming waters and overflowing fortune.",
            "zh": "温泉旅馆老板猫川率领猫侍应热情迎客，热泉涌动间财源广进、笑语盈门。",
        },
        {
            "vi": ["「Ngâm mình trong suối nóng Biệt Quán Miêu Xuyên, mọi phiền muộn đều tan theo làn khói ấm!」"],
            "en": ["\"Soak in Nekogawa Inn's steaming springs, and every worry melts into the mist!\""],
            "zh": ["「来猫川别馆泡一壶热汤，世间烦恼皆随水雾消散！」"],
        },
    ),
    (
        "cg_33", "shikigami", "2024-05-14",
        "https://yys.v.netease.com/2024/0514/833093d42b419f5a6e414aefebccc130qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/118.png",
        ["龙吟铃鹿御前", "铃鹿御前"],
        {"vi": "Thận Lâu Chi Biến — CG Long Ngâm Linh Lộc Ngự Tiền", "en": "Mirage of the Rising Dragon — Dragonchant Suzuka Gozen CG", "zh": "蜃楼之变"},
        {
            "vi": "Trước ảo cảnh Thận Khí Lâu uy hiếp đại dương, Linh Lộc Ngự Tiền thức tỉnh huyết mạch Long Ngâm, giương cung chém sóng bảo vệ gia đình Núi Linh Lộc.",
            "en": "Confronting Shinkirou's treacherous sea mirage, Suzuka Gozen awakens her Dragonchant bloodline, drawing her bow to cleave the waves for Mount Suzuka's family.",
            "zh": "面对海上蜃气楼异变，龙吟铃鹿御前觉醒真龙血脉，挽弓劈浪守护铃鹿山家人。",
        },
        {
            "vi": ["「Núi Linh Lộc là nhà của ta — dù biển cả dậy sóng đến đâu, ta quyết không lùi một bước!」"],
            "en": ["\"Mount Suzuka is my home—no matter how violently the seas rage, I will never yield a step!\""],
            "zh": ["「铃鹿山是我的家，纵使沧海翻覆，我也绝不退后半步！」"],
        },
    ),
    (
        "cg_34", "collab", "2023-08-22",
        "https://yys.v.netease.com/2023/0822/7990a8785df768c9ed602f767b3cf4faqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/117.jpg",
        ["闻人翊悬", "申屠子夜"],
        {"vi": "Hỏa Thủy Giao Tranh — CG Liên Động Vụ Sơn Ngũ Hành", "en": "Clash of Fire and Ice — Fog Hill of Five Elements Crossover CG", "zh": "雾山五行"},
        {
            "vi": "Hỏa hành Văn Nhân Dực Huyền và Thủy hành Thân Đồ Tử Dạ mang tuyệt kỹ thủy mặc cuồng nhiệt của Vụ Sơn Ngũ Hành xuyên không đến chiến trường Bình An Kinh.",
            "en": "Fire envoy Wenren Yixuan and Water envoy Shentu Ziye bring Fog Hill's breathtaking ink-wash martial combat into the battles of Heian-Kyo.",
            "zh": "火行闻人翊悬与水行申屠子夜携水墨激斗之势穿越平安京，展开冰火交锋。",
        },
        {
            "vi": ["「Ngũ hành tương sinh tương khắc, ngọn lửa này sẽ thiêu rụi mọi yêu tà chắn lối!」"],
            "en": ["\"Five elements clash and harmonize—this blazing flame shall purge every demon in our path!\""],
            "zh": ["「五行流转，此身烈焰必焚尽挡路妖邪！」"],
        },
    ),
    (
        "cg_35", "shikigami", "2023-07-27",
        "https://yys.v.netease.com/2023/0727/7698d6c71ed67957ee8131180c59c86eqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/116.jpg",
        ["纺愿缘结神", "缘结神"],
        {"vi": "Tái Kết Tiền Duyên — CG Phường Nguyện Duyên Kết Thần", "en": "Reweaving Destined Bonds — Bondweaver Enmusubi CG", "zh": "再结前缘"},
        {
            "vi": "Dù tơ hồng đứt đoạn trong kiếp nạn thần giới, Phường Nguyện Duyên Kết Thần vẫn kiên cường nối lại hàng vạn sợi tơ nhân duyên bằng niềm tin thuần khiết vào tình yêu và sự gắn kết của con người.",
            "en": "Even when red threads snap amid divine trials, Bondweaver Enmusubi tirelessly reweaves countless mortal bonds through unwavering faith in love and connection.",
            "zh": "纵使红线在浩劫中断裂，纺愿缘结神仍以赤诚初心重新纺起万千世人的羁绊良缘。",
        },
        {
            "vi": ["「Chỉ cần hai trái tim còn hướng về nhau, dù tơ hồng đứt trăm lần ta cũng sẽ nối lại cho các ngươi!」"],
            "en": ["\"So long as two hearts still reach for one another, even if the red thread breaks a hundred times, I shall reweave it!\""],
            "zh": ["「只要两颗心仍彼此牵挂，就算红线断了一百次，本神明也会为你们重新系上！」"],
        },
    ),
    (
        "cg_36", "shikigami", "2023-07-07",
        "https://yys.v.netease.com/2023/0707/81ccd06b5d95104a0860b01bca0fe73eqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/115.jpg",
        ["寻森小鹿男", "小鹿男"],
        {"vi": "Quy Lộc Chi Đồ — CG Tầm Sâm Tiểu Lộc Nam", "en": "Path of the Forest Warden — Greenwarden Shishio CG", "zh": "归鹿之途"},
        {
            "vi": "Băng qua cánh rừng khô cằn đổ nát, Tầm Sâm Tiểu Lộc Nam đánh thức mầm xanh sinh mệnh của đại ngàn và trưởng thành thành vị thần hộ lâm vững chãi.",
            "en": "Journeying across withered woodlands, Greenwarden Shishio awakens the forest's dormant vitality and matures into a steadfast guardian of nature.",
            "zh": "踏过枯萎荒芜的林海，寻森小鹿男唤醒森林深处的生命绿意，成长为独当一面的护林之主。",
        },
        {
            "vi": ["「Khu rừng không chỉ là nơi ta sinh ra, mà là gia đình ta nguyện suốt đời che chở.」"],
            "en": ["\"The forest is more than my birthplace—it is the family I vow to shelter forever.\""],
            "zh": ["「森林不仅孕育了我，更是我愿用一生去守护的家人。」"],
        },
    ),
    (
        "cg_37", "shikigami", "2023-05-17",
        "https://yys.v.netease.com/2023/0517/3820c5b3804d1f51decb578383212015qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/114.png",
        ["孔雀明王"],
        {"vi": "Kỳ Vũ Hoán Thần — CG Khổng Tước Minh Vương", "en": "Dance of Liberation — Kujaku-Myoo CG", "zh": "祈舞唤神"},
        {
            "vi": "Giữa lồng son yến tiệc hoa lệ của vương quốc Khổng Tước, Khổng Tước Minh Vương tung xòe vũ điệu lông vũ rực rỡ đập tan xiềng xích định kiến để giành lấy tự do kiêu hãnh.",
            "en": "Within a gilded cage of royal banquets, Kujaku-Myoo unfurls a dazzling plume dance that shatters chains of prejudice to claim proud freedom.",
            "zh": "华丽宴席的金笼之中，孔雀明王绽放璀璨羽屏，以破笼祈舞挣脱世俗枷锁。",
        },
        {
            "vi": ["「Đôi cánh khổng tước sinh ra là để kiêu hãnh rợp trời, chứ không phải để giam cầm trong chiếc lồng vàng!」"],
            "en": ["\"Peacock plumes were born to blaze across open skies, never to be locked inside a gilded cage!\""],
            "zh": ["「孔雀之羽生来便该绚烂于苍穹，绝非困于金笼的玩物！」"],
        },
    ),
    (
        "cg_38", "collab", "2023-04-23",
        "https://yys.v.netease.com/2023/0423/e8064c0af3b13d48b0a4b9f261dbb435qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/113.jpg",
        ["坂田银时", "神乐&定春"],
        {"vi": "Vạn Sự Ốc Khai Trương — CG Liên Động Gintama", "en": "Yorozuya Opens in Heian-Kyo — Gintama Crossover CG", "zh": "万事屋"},
        {
            "vi": "Sakata Gintoki cùng Kagura và chú chó khổng lồ Sadaharu mở chi nhánh Vạn Sự Ốc ngay giữa Bình An Kinh, khuấy đảo phố phường bằng những pha hành động dở khóc dở cười.",
            "en": "Gintoki Sakata, Kagura, and giant dog Sadaharu open a Yorozuya branch in Heian-Kyo, stirring up hilarious chaos and sword-swinging heroics.",
            "zh": "坂田银时携神乐与定春在平安京开起万事屋分店，上演笑中带燃的异界委托日常。",
        },
        {
            "vi": ["「Dù ở Edo hay Bình An Kinh, thanh kiếm gỗ trên tay Vạn Sự Ốc vẫn luôn bảo vệ những điều quan trọng!」"],
            "en": ["\"Whether in Edo or Heian-Kyo, Yorozuya's wooden sword always protects what truly matters!\""],
            "zh": ["「不管在江户还是平安京，万事屋手中的木刀都会守护到底！」"],
        },
    ),
    (
        "cg_39", "shikigami", "2023-03-28",
        "https://yys.v.netease.com/2023/0328/d2c2fb32dbad6dd219d83db6a0144756qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/112.jpg",
        ["言灵"],
        {"vi": "Vạn Ngôn Quy Linh — CG Ngôn Linh", "en": "Where Myriad Words Become Spirit — Kotodama CG", "zh": "万言归灵"},
        {
            "vi": "Sinh ra từ vạn lời nói thật giả và đức tin ngôn từ của nhân loại, Ngôn Linh chứng kiến cả sức mạnh cứu rỗi lẫn sự tàn nhẫn của lời đồn đại trước khi tìm lại chân ngôn.",
            "en": "Born from humanity's countless truths, lies, and prayers, Kotodama witnesses both the healing grace and destructive cruelty of words before reclaiming true speech.",
            "zh": "自世间万千言语与信仰中诞生的言灵，在谎言与真言的交锋中寻回文字最初的力量。",
        },
        {
            "vi": ["「Một lời nói có thể cứu sống một linh hồn, nhưng cũng có thể hủy diệt cả một thành trì.」"],
            "en": ["\"A single spoken word can save a soul, yet it can just as easily ruin an entire city.\""],
            "zh": ["「一言可救赎生灵，一言亦可倾覆城池。」"],
        },
    ),
    (
        "cg_40", "shikigami", "2023-02-22",
        "https://yys.v.netease.com/2023/0222/ed4e31095d39516f23a295c556cfb5f0qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/111.jpg",
        ["修罗鬼童丸", "鬼童丸"],
        {"vi": "Tu La Liệp Hí — CG Tu La Quỷ Đồng Hoàn", "en": "Carnival of the Asura Hunt — Asura Kidomaru CG", "zh": "修罗猎戏"},
        {
            "vi": "Giữa Tu La Quỷ Đạo ngập tràn xiềng xích máu, Tu La Quỷ Đồng Hoàn cất tiếng cười ngạo nghễ săn lùng lũ ác quỷ hùng mạnh nhất, biến địa ngục thành sân chơi của riêng mình.",
            "en": "In the blood-soaked Asura Realm of rattling chains, Asura Kidomaru laughs defiantly as he hunts apex demons, turning hell itself into his playground.",
            "zh": "锁链铮鸣的修罗鬼道之中，修罗鬼童丸狂傲猎杀恶鬼，将炼狱化作独属于他的游猎场。",
        },
        {
            "vi": ["「Trong cõi Tu La này, kẻ đi săn hay con mồi... chỉ cách nhau một nhát xích sắt mà thôi!」"],
            "en": ["\"In this Asura realm, hunter and prey are separated only by the snap of an iron chain!\""],
            "zh": ["「在这修罗道里，猎人与猎物，不过只差一道锁链的距离！」"],
        },
    ),
    (
        "cg_41", "shikigami", "2023-01-16",
        "https://yys.v.netease.com/2023/0116/8e92753a582c9f6459dd9b17347a9131qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/110.png",
        ["月读"],
        {"vi": "Nguyệt Tẫn Tiêu Yến — CG Nguyệt Độc", "en": "Banquet of Lunar Lies — Tsukuyomi CG", "zh": "月烬宵宴"},
        {
            "vi": "Dưới bầu trời đêm tinh tú giả dối của Cao Thiên Nguyên, Nguyệt Độc khoác lên chiếc mặt nạ thần mặt trăng, dùng lời nói dối hoàn mỹ để phản kháng vận mệnh đã định.",
            "en": "Beneath Takamagahara's false starry sky, Tsukuyomi dons the mantle of the Moon God, weaving a flawless lie to rebel against preordained destiny.",
            "zh": "虚假星空之下，月读戴上夜之神明的假面，以完美谎言向既定宿命发起反叛。",
        },
        {
            "vi": ["「Nếu chân tướng của thế giới này chỉ toàn tàn nhẫn, vậy hãy để lời nói dối dưới ánh trăng của ta che chở ngươi.」"],
            "en": ["\"If the truth of this world offers only cruelty, let my moonlit lie shelter you instead.\""],
            "zh": ["「若世间真相尽是残酷，那便由我编织的月下谎言来庇护你。」"],
        },
    ),
    (
        "cg_42", "shikigami", "2023-01-16",
        "https://yys.v.netease.com/2023/0116/ffda7865634e40c0cea2fd2cf5c37fe8qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/109.png",
        ["流光追月神", "追月神"],
        {"vi": "Thả Thập Nguyệt Hoa Tố Lưu Quang — CG Lưu Quang Truy Nguyệt Thần", "en": "Gathering Moonbeams Against the Current — Luminary Oitsuki CG", "zh": "且拾月华溯流光"},
        {
            "vi": "Không cần mượn danh thần linh giả tạo, Truy Nguyệt Thần tự mình tỏa sáng bằng vũ điệu lưu quang chân thành, trở thành ánh trăng thật sự trong lòng bách tính.",
            "en": "Casting aside borrowed divine pretense, Oitsuki shines through her own heartfelt dance of flowing light, becoming a true moon in the people's hearts.",
            "zh": "无需借用神明虚名，流光追月神以赤诚祈舞绽放自身光芒，化作照亮人心的真正明月。",
        },
        {
            "vi": ["「Ánh sáng không chỉ đến từ thần linh trên cao, mà tỏa ra từ chính ước nguyện kiên cường của mỗi người!」"],
            "en": ["\"Light comes not merely from distant gods above, but shines from every steadfast wish within! \""],
            "zh": ["「光芒并非只源于高天神明，更诞生于每个人不曾放弃的心愿之中！」"],
        },
    ),
    (
        "cg_43", "shikigami", "2022-12-21",
        "https://yys.v.netease.com/2022/1221/9b60f8ed1c06847f5acea14f7a76f44cqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/108.png",
        ["禅心云外镜", "云外镜"],
        {"vi": "Kính Thủ Vân Quy — CG Thiền Tâm Vân Ngoại Kính", "en": "Mirror Guarding the Returning Clouds — Zen Ungaikyo CG", "zh": "镜守云归"},
        {
            "vi": "Hai nửa âm dương của thần kính Bạch Phong Sơn hợp nhất trong tâm thiền tĩnh lặng, hóa giải chấp niệm chia lìa để phản chiếu vạn tượng thanh tịnh.",
            "en": "Yin and yang halves of Mount Hakuhou's sacred mirror reunite in tranquil Zen meditation, transcending separation to reflect pure harmony.",
            "zh": "白峰山神镜阴阳合一，禅心云外镜于澄明禅定中勘破离合执念，映照世间清净万象。",
        },
        {
            "vi": ["「Mặt gương vốn không vương bụi trần; âm dương hòa hợp, mây trắng ắt tìm được đường về.」"],
            "en": ["\"A clear mirror gathers no dust; when yin and yang harmonize, wandering clouds find their way home.\""],
            "zh": ["「明镜本无尘，阴阳既合，流云自归其处。」"],
        },
    ),
    (
        "cg_44", "shikigami", "2022-11-23",
        "https://yys.v.netease.com/2022/1123/eb493ed6b3fce2e12e9e8262b93c44d8qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/107.png",
        ["季"],
        {"vi": "Hóa Tứ Quý — CG Quý (Nữ Thần Bốn Mùa)", "en": "Becoming the Four Seasons — Shiki CG", "zh": "化四季"},
        {
            "vi": "Để cứu mảnh đất bị mùa đông vĩnh cửu nuốt chửng, thiếu nữ Quý hiến dâng sinh mệnh hóa thân thành bốn mùa Xuân – Hạ – Thu – Đông luân chuyển bất tận khắp nhân gian.",
            "en": "To save a land devoured by endless winter, Shiki sacrifices her own form to dissolve into the eternal cycle of Spring, Summer, Autumn, and Winter.",
            "zh": "为拯救被永冬吞噬的大地，少女季献出自身化作春夏秋冬四季流转，令万物重获生机。",
        },
        {
            "vi": ["「Ta nguyện hóa thành gió xuân, mưa hạ, lá thu và tuyết đông... để bốn mùa mãi mãi ôm lấy thế gian này.」"],
            "en": ["\"I gladly dissolve into spring breeze, summer rain, autumn leaves, and winter snow... embracing this world forever.\""],
            "zh": ["「我愿化作春风、夏雨、秋叶与冬雪，让四季永远拥抱这片人间。」"],
        },
    ),
    (
        "cg_45", "shikigami", "2022-10-18",
        "https://yys.v.netease.com/2022/1018/e783c48f8ce40852d10c62470ca37482qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/106.png",
        ["寻香行"],
        {"vi": "Bồ Đề Hương Cảnh — CG Tầm Hương Hành", "en": "Incense Path of Awakening — Jinkougyou CG", "zh": "寻香行"},
        {
            "vi": "Mang theo tội nghiệt của cố tộc Hương Hành Vực trên đôi mắt mù lòa, Tầm Hương Hành đốt nén trầm hương thanh tẩy linh hồn oán hận của cả vương quốc.",
            "en": "Bearing his clan's tragedy behind sightless eyes, Jinkougyou burns sacred incense to cleanse the tormented souls of his fallen homeland.",
            "zh": "双目失明的寻香行背负故族罪孽，燃起净魂心香，超度香行域万千怨魂。",
        },
        {
            "vi": ["「Làn hương này là lời chuộc tội cuối cùng, cầu mong linh hồn cố hương được an nghỉ.」"],
            "en": ["\"This rising incense is my final atonement—may the souls of my homeland rest in peace.\""],
            "zh": ["「此缕心香为最后赎罪，愿故土亡魂终得安息。」"],
        },
    ),
    (
        "cg_46", "shikigami", "2022-09-19",
        "https://yys.v.netease.com/2022/0919/1ddd5dadaee5ac800f423b5231e51335qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/105.png",
        ["须佐之男", "神启荒"],
        {"vi": "Thiên Niên Chi Thủ — CG Tu Tá Chi Nam (Võ Thần Cao Thiên Nguyên)", "en": "A Thousand Years of Guardianship — Susanoo CG", "zh": "须佐之男"},
        {
            "vi": "Siêu phẩm kỷ niệm 6 năm: Võ thần Tu Tá Chi Nam triệu hồi Thiên Vũ Vũ Trảm và vạn đạo thiên lôi vàng rực xé toạc bầu trời, vượt ngàn năm thời gian đến Bình An Kinh bảo vệ nhân loại khỏi sự phán xét của Lục Ác Thần.",
            "en": "6th Anniversary Epic: War God Susanoo summons Ame-no-Habakiri and golden divine lightning across a thousand years to defend humanity in Heian-Kyo.",
            "zh": "六周年史诗CG：高天原武神须佐之男执天羽羽斩引万道金雷跨越千年降临平安京，誓死守护世人。",
        },
        {
            "vi": [
                "「Dù trải qua ngàn năm cô độc nơi hành hình trường, lưỡi kiếm lôi đình của ta vẫn chỉ hướng về phía kẻ uy hiếp con người!」",
                "「Ta là Tu Tá Chi Nam — chừng nào ta còn đứng đây, Bình An Kinh sẽ không bao giờ sụp đổ!」",
            ],
            "en": [
                "\"Even after a thousand years upon the execution grounds, my lightning blade points solely at those who threaten humanity!\"",
                "\"I am Susanoo—so long as I stand here, Heian-Kyo shall never fall!\"",
            ],
            "zh": [
                "「纵历千年孤寂刑场，吾手中天雷之刃，仍只为守护世人而挥！」",
                "「吾乃须佐之男——只要吾立于此地，平安京便绝不倾覆！」",
            ],
        },
    ),
    (
        "cg_47", "shikigami", "2022-05-17",
        "https://yys.v.netease.com/2022/0517/a6898d8dd1d688302bf8eb607e4b280cqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/102.png",
        ["神堕八岐大蛇", "八岐大蛇"],
        {"vi": "Chung Yên Thẩm Phán — CG Thần Đọa Bát Kỳ Đại Xà", "en": "Final Judgment of the Fallen God — Fallen God Orochi CG", "zh": "神堕八岐大蛇"},
        {
            "vi": "Phá vỡ phong ấn tại Phán Quyết Trường Cao Thiên Nguyên, Thần Đọa Bát Kỳ Đại Xà khôi phục thần cách tà thần tối thượng và mở màn ván cờ phán xét chư thần.",
            "en": "Shattering his seal in Takamagahara's Court of Judgment, Fallen God Orochi reclaims his supreme dark divinity to pass judgment upon the gods themselves.",
            "zh": "冲破高天原审判场封印，神堕八岐大蛇重拾邪神真姿，向众神降下终焉审判。",
        },
        {
            "vi": ["「Tội ác giả tạo của chư thần Cao Thiên Nguyên... hãy để vị ác thần như ta đích thân phán xét!」"],
            "en": ["\"The hypocritical sins of Takamagahara's gods... allow an evil god like me to judge them personally!\""],
            "zh": ["「高天原众神虚伪的罪业……便由我这位恶神来亲自审判吧！」"],
        },
    ),
    (
        "cg_48", "collab", "2021-12-24",
        "https://yys.v.netease.com/2021/1224/aab651b0bd6f59cfc28dfbd480b92dc9qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/98.png",
        ["夜刀神"],
        {"vi": "Xích Dạ Quỷ Yến — CG Dạ Đao Thần", "en": "Crimson Night Banquet — Yato no Kami CG", "zh": "夜刀神"},
        {
            "vi": "Trong màn sương đỏ thẫm của đêm tuyết, ác thần Dạ Đao Thần bày ra trò chơi sinh tử thử thách lòng tin và bản chất tối tăm ẩn sâu trong con người.",
            "en": "Cloaked in crimson winter mist, dark deity Yato no Kami stages a deadly game testing fragile trust and hidden human desires.",
            "zh": "绯红雪夜迷雾之中，夜刀神设下生死博弈，窥探人心深处的猜忌与欲望。",
        },
        {
            "vi": ["「Đêm hội của loài dơi đã bắt đầu — để xem lòng tin của con người chịu đựng được đến bao giờ?」"],
            "en": ["\"The nocturnal feast of bats has begun—let us see how long mortal trust can endure.\""],
            "zh": ["「夜蝠的盛宴已经开场，且看人类的信任能支撑到几时？」"],
        },
    ),
    (
        "cg_49", "shikigami", "2021-11-25",
        "https://yys.v.netease.com/2021/1125/0a43c1e5dc36cff5ca92575f174e271bqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/97.png",
        ["因幡辉夜姬", "辉夜姬"],
        {"vi": "Nguyện Vọng Cung Trăng — CG Nhân Phiên Huy Dạ Cơ", "en": "Wishes of the Moon Palace — Inaba Kaguya CG", "zh": "因幡辉夜姬"},
        {
            "vi": "Từ bỏ sự bất tử lạnh lẽo trên Cung Trăng, Nhân Phiên Huy Dạ Cơ ôm chú thỏ ngọc hướng về những kỷ niệm ấm áp nơi rừng trúc nhân gian.",
            "en": "Turning away from cold immortality in the Moon Palace, Inaba Kaguya cradles her jade rabbit and cherishes the warmth of mortal bamboo-grove memories.",
            "zh": "舍弃月宫冰冷孤寂的永恒，因幡辉夜姬怀抱因幡兔，追寻人间竹林的温暖羁绊。",
        },
        {
            "vi": ["「Trường sinh nơi Cung Trăng lạnh lẽo chẳng thể sánh bằng một đêm ngắm pháo hoa cùng người thương quý nơi trần thế.」"],
            "en": ["\"Cold eternity in the Moon Palace pales beside a single night watching fireworks with dear friends on earth.\""],
            "zh": ["「月宫冰冷的永生，远不及人间与挚友共赏的一场烟火。」"],
        },
    ),
    (
        "cg_50", "shikigami", "2020-10-26",
        "https://yys.v.netease.com/2020/1026/0bc216c931042c2a57f530d250c1e7b4qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/88.png",
        ["千姬", "鲸汐千姬"],
        {"vi": "Triều Tịch Vĩnh Sinh Chi Hải — CG Thiên Cơ", "en": "Tideborn Song of the Eternal Sea — Senhime CG", "zh": "千姬"},
        {
            "vi": "Công chúa giao nhân Thiên Cơ cất cao khúc hát triều tịch phá vỡ lời nguyền băng giá của Vĩnh Sinh Chi Hải, cắm Hải Nguyên Bối Kích lên ngôi Nữ vương đại dương.",
            "en": "Mermaid princess Senhime sings the tideborn anthem to shatter the Sea of Eternity's frozen curse, planting her sea halberd as rightful Queen.",
            "zh": "人鱼公主千姬唱响潮汐之歌击碎永生之海冰封诅咒，执海原贝戟加冕海之女王。",
        },
        {
            "vi": ["「Khúc hát của tộc Giao Nhân không phải lời nguyền rủa, mà là triều cường đánh thức Vĩnh Sinh Chi Hải!」"],
            "en": ["\"The mermaid clan's song is never a curse—it is the surging tide awakening the Sea of Eternity!\""],
            "zh": ["「鲛人一族的歌声绝非诅咒，而是唤醒永生之海的潮汐！」"],
        },
    ),
    (
        "cg_51", "shikigami", "2020-09-22",
        "https://yys.v.netease.com/2020/0922/30c462cae5324970c6cbea8d11729a58qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/87.png",
        ["麓铭大岳丸", "大岳丸"],
        {"vi": "Lộc Hồn Quy Sơn — CG Lộc Minh Đại Nhạc Hoàn", "en": "Soul Returning to Mount Suzuka — Warden Otakemaru CG", "zh": "麓铭大岳丸"},
        {
            "vi": "Sau trận đại chiến Kinh Đô, linh hồn thiếu chủ Đại Nhạc Hoàn quay về thanh tẩy chướng khí trên Núi Linh Lộc, hóa thành anh linh vĩnh viễn che chở quê nhà.",
            "en": "Following the Battle of Kyoto, young lord Otakemaru's spirit returns to purify miasma from Mount Suzuka, becoming its eternal guardian soul.",
            "zh": "京都决战落幕之后，少主大岳丸英魂重归故土涤荡恶瘴，化作永远守护铃鹿山的麓铭之灵。",
        },
        {
            "vi": ["「Chừng nào linh hồn ta còn gắn với ngọn núi này, Núi Linh Lộc sẽ mãi bình yên đón mọi người trở về.」"],
            "en": ["\"So long as my soul remains bound to these peaks, Mount Suzuka shall forever welcome everyone home in peace.\""],
            "zh": ["「只要我的灵魂仍铭刻于此山，铃鹿山便会永远安宁地等待大家归来。」"],
        },
    ),
    (
        "cg_52", "shikigami", "2020-07-24",
        "https://yys.v.netease.com/2020/0724/c296ee4af4dd674ee7723b6d7f696474qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/86.jpg",
        ["紧那罗"],
        {"vi": "Khúc Nhạc Phá Đêm Nghiêm Đảo — CG Khẩn Na La", "en": "Melody Piercing Itsukushima's Endless Night — Kinnara CG", "zh": "紧那罗"},
        {
            "vi": "Trên hòn đảo Nghiêm Đảo bị bóng đêm vĩnh viễn bủa vây, thiếu nữ nhạc sư Khẩn Na La gảy tỳ bà đến rớm máu đầu ngón tay để gọi ánh mặt trời trở lại.",
            "en": "On Itsukushima Island trapped in endless night, musician Kinnara strums her biwa until her fingertips bleed to summon back the dawn.",
            "zh": "被永夜笼罩的严岛之上，乐师紧那罗拨弦不止直至指尖染血，终以律吕唤回破晓阳光。",
        },
        {
            "vi": ["「Dù màn đêm có dài đến vạn năm, tiếng đàn của ta nhất định sẽ gọi ánh bình minh trở về Nghiêm Đảo!」"],
            "en": ["\"Even should the night stretch ten thousand years, my music shall summon dawn back to Itsukushima!\""],
            "zh": ["「纵使黑夜绵延万年，我的琴音也定会将黎明唤回严岛！」"],
        },
    ),
    (
        "cg_53", "shikigami", "2020-05-13",
        "https://yys.v.netease.com/2020/0513/e31c3d605cefa476a8ceba09946f65e0qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/76.png",
        ["铃鹿御前", "大岳丸"],
        {"vi": "Bá Chủ Đại Dương — CG Linh Lộc Ngự Tiền", "en": "Sovereign of the Seas — Suzuka Gozen CG", "zh": "铃鹿御前"},
        {
            "vi": "Người sáng lập chân chính của Núi Linh Lộc rẽ sóng đại dương trở về, Linh Lộc Ngự Tiền đi tìm người đệ đệ nghĩa kết Đại Nhạc Hoàn và định nghĩa lại ý nghĩa của gia đình.",
            "en": "True founder of Mount Suzuka parts the ocean waves on her return, seeking her sworn brother Otakemaru and standing tall for family.",
            "zh": "铃鹿山初代主人破浪归来，铃鹿御前跨越沧海追寻义弟大岳丸的踪迹，诠释家人的真谛。",
        },
        {
            "vi": ["「Bá nghiệp bốn bể chẳng đáng nhắc tới — thứ duy nhất ta trân quý chính là gia đình trên Núi Linh Lộc.」"],
            "en": ["\"Dominion over the four seas means nothing—the only treasure I hold dear is my family on Mount Suzuka.\""],
            "zh": ["「四海霸业不值一提，我真正珍视的，唯有铃鹿山上的家人。」"],
        },
    ),
    (
        "cg_54", "shikigami", "2020-03-11",
        "https://yys.v.netease.com/2020/0311/10b8d6f4969ddb4f15398251852a3367qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/78.png",
        ["缘结神"],
        {"vi": "Tơ Hồng Se Duyên — CG Duyên Kết Thần", "en": "Threads of Destined Love — Enmusubi CG", "zh": "缘结神"},
        {
            "vi": "Vị tiểu thần minh lém lỉnh ôm túi tơ hồng rong ruổi khắp nhân gian, âm thầm se duyên cho những đôi lứa nhút nhát và gom góp hương hỏa dựng lại ngôi đền nhỏ.",
            "en": "A cheerful young goddess wanders the mortal realm with bundles of red thread, secretly uniting shy lovers while rebuilding her humble shrine.",
            "zh": "元气满满的小神明背着红线袋游历人间，为有情人牵线搭桥，努力攒钱重修神社。",
        },
        {
            "vi": ["「Nhân duyên kỳ diệu lắm đó — chỉ một sợi tơ hồng nhỏ bé cũng đủ gắn kết hai cuộc đời mãi mãi!」"],
            "en": ["\"Fate is truly wondrous—a single slender red thread can bind two lives together forever!\""],
            "zh": ["「缘分可是很奇妙的哦，小小一根红线，就能把两段人生紧紧系在一起！」"],
        },
    ),
    (
        "cg_55", "shikigami", "2020-06-08",
        "https://yys.v.netease.com/2020/0608/5a03db5c07d3d46c22f175412125c2d3qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/79.png",
        ["鬼童丸"],
        {"vi": "Bách Quỷ Chi Chủ Tu La Đạo — CG Quỷ Đồng Hoàn", "en": "Demon Hunter of the Asura Path — Kidomaru CG", "zh": "鬼童丸"},
        {
            "vi": "Đứa trẻ mang dòng máu nửa người nửa quỷ lớn lên nơi vực thẳm Tu La Quỷ Đạo, dùng xiềng xích sắt chế ngự bầy ác quỷ và bước trở lại nhân gian.",
            "en": "A half-demon youth forged in the abyss of the Asura Realm tames ferocious fiends with iron chains before stepping back into the mortal world.",
            "zh": "半人半鬼的少年在修罗鬼道深渊中以锁链驯服群鬼，踏血重返人间。",
        },
        {
            "vi": ["「Ác quỷ sợ hãi nhất không phải cái chết, mà là tiếng xích sắt của ta vang lên trong bóng tối.」"],
            "en": ["\"What demons dread most is not death, but the clatter of my iron chains in the dark.\""],
            "zh": ["「恶鬼最恐惧的并非死亡，而是黑暗中响起的我的锁链声。」"],
        },
    ),
    (
        "cg_56", "shikigami", "2020-06-08",
        "https://yys.v.netease.com/2020/0608/81292d964d19ef3c680245adef4693f4qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/82.png",
        ["云外镜"],
        {"vi": "Âm Dương Vạn Tượng — CG Vân Ngoại Kính", "en": "Reflections of Yin and Yang — Ungaikyo CG", "zh": "云外镜"},
        {
            "vi": "Một thế giới trong gương đen trắng đảo chiều với thực tại: hai vị tiểu tăng giữ hai nửa âm – dương không thể chạm vào nhau nhưng vĩnh viễn nương tựa tâm hồn.",
            "en": "Within a mirrored realm of black lotus and white snow, twin monks embody yin and yang—forever unable to touch, yet eternally bound in spirit.",
            "zh": "黑莲与白雪交映的镜中世界，阴阳双生小僧隔镜相望，永世无法触碰却心意相依。",
        },
        {
            "vi": ["「Chúng ta là hai mặt của một tấm gương, tuy chẳng thể chạm tay nhưng chưa từng rời xa một khắc.」"],
            "en": ["\"We are two faces of one mirror—though our hands never touch, we have never been apart for a moment.\""],
            "zh": ["「我与你同为一镜两面，虽终生不可相触，却从未分离一刻。」"],
        },
    ),
    (
        "cg_57", "shikigami", "2019-09-20",
        "https://yys.v.netease.com/qita/spyuzaoqian.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/67.jpg",
        ["烬天玉藻前", "玉藻前"],
        {"vi": "Phần Thiên Nghịch Mệnh — CG Tẫn Thiên Ngọc Tảo Tiền", "en": "Burning Heaven to Defy Fate — Blazing Tamamonomae CG", "zh": "烬天玉藻前"},
        {
            "vi": "Vì không cam chịu bi kịch số phận đã cướp đi hai đứa con yêu dấu Vũ Y và Ái Hoa, đại yêu Cửu Vĩ Hồ Tẫn Thiên Ngọc Tảo Tiền tiến thẳng tới Phùng Ma Chi Nguyên thách thức thiên mệnh.",
            "en": "Refusing to bow to the cruel fate that stole his beloved children, nine-tailed arch-yokai Blazing Tamamonomae marches into the Plains of Encounter to defy heaven itself.",
            "zh": "不甘爱子惨遭天命夺走，大妖九尾狐烬天玉藻前驾临逢魔之原，以焚天狐火逆天改命。",
        },
        {
            "vi": ["「Dù phải thiêu rụi cả bầu trời này, ta cũng quyết nghịch chuyển thiên mệnh tàn nhẫn ấy!」"],
            "en": ["\"Even if I must burn the heavens themselves to ash, I shall overturn this merciless fate!\""],
            "zh": ["「纵使焚尽这片苍天，我亦要逆转那残酷的天命！」"],
        },
    ),
    (
        "cg_58", "shikigami", "2019-09-20",
        "https://yys.v.netease.com/qita/chaji.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/71.jpg",
        ["泷夜叉姬"],
        {"vi": "Luân Hồi Nhật Luân Chi Thành — CG Lung Dạ Xoa Cơ", "en": "Eternal Dusk of the Sun Castle — Takiyashahime CG", "zh": "泷夜叉姬"},
        {
            "vi": "Nữ tướng quân Diệu Vũ khoác lên danh hiệu Lung Dạ Xoa Cơ, đơn độc chiến đấu qua hàng vạn ngày lặp lại trong Nhật Luân Chi Thành để bảo vệ thần dân khỏi bóng tối sự thật.",
            "en": "General Yaoji takes the name Takiyashahime, fighting alone across countless repeating days in the Castle of the Sun to shield her people.",
            "zh": "女将曜姬背负泷夜叉姬之名，在日轮之城无尽重复的轮回中孤身奋战，守护城中子民。",
        },
        {
            "vi": ["「Dù bình minh này đã lặp lại ngàn vạn lần, thanh trường kích trên tay ta vẫn chưa từng buông xuống.」"],
            "en": ["\"Even after this dawn has repeated ten thousand times, the halberd in my hands has never been lowered.\""],
            "zh": ["「纵使这黎明已重复千万次，我手中的长戟也从未放下。」"],
        },
    ),
    (
        "cg_59", "shikigami", "2019-04-29",
        "https://yys.v.netease.com/Shiranui_final.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/66.jpg",
        ["不知火"],
        {"vi": "Ly Đảo Chi Ca — CG Kinh Điển Bất Tri Hỏa", "en": "Song of Shiranui — Shiranui Iconic CG", "zh": "不知火CG.离岛之歌"},
        {
            "vi": "Tuyệt phẩm CG huyền thoại của Onmyoji: Trên con thuyền lầu Ly Nhân Các bốc cháy giữa biển đêm Ly Đảo, ca kỹ A Ly hóa thành đại yêu Bất Tri Hỏa nhảy điệu múa bướm lửa tự do đầu tiên và cũng là cuối cùng của đời người.",
            "en": "Onmyoji's legendary masterpiece CG: Aboard a burning pleasure boat off Shiranui Island, songstress Ari transforms into the fire-butterfly yokai Shiranui, dancing her first truly free dance.",
            "zh": "阴阳师殿堂级经典CG：离岛夜海燃烧的离人阁上，歌伎阿离化作大妖不知火，跳出平生最自由绚烂的火蝶之舞。",
        },
        {
            "vi": [
                "「Ta từng hát vì thiên hạ vạn người, nhưng đêm nay... điệu múa giữa biển lửa này chỉ dành cho riêng trái tim tự do của ta!」",
                "「Ta không còn là ca kỹ trong chiếc lồng Ly Nhân Các nữa — ta chính là đại yêu Bất Tri Hỏa!」",
            ],
            "en": [
                "\"I once sang for ten thousand spectators, yet tonight... this dance amidst the flames belongs solely to my own free heart!\"",
                "\"I am no longer a caged songstress—I am the great yokai Shiranui!\"",
            ],
            "zh": [
                "「我曾为天下万人起舞歌唱，唯独今夜这场火海之舞，只属于自由的我！」",
                "「我不再是笼中歌伎阿离——我，即是大妖不知火！」",
            ],
        },
    ),
    (
        "cg_60", "story", "2018-07-25",
        "https://yys.v.netease.com/2018/0725/ebefc466c32aa2c40aede8207956aae8qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/4/29.jpg",
        ["鬼切", "酒吞童子", "茨木童子"],
        {"vi": "Đao Minh Tán Hoa — CG Quỷ Thiết, Tửu Thôn & Tỳ Mộc", "en": "Crying Blade, Scattering Petals — Onikiri, Shuten & Ibaraki CG", "zh": "鬼切CG · 刀鸣散华"},
        {
            "vi": "Bi kịch đẫm máu tại Cổng La Sinh Môn và Đại Giang Sơn: Quỷ Thiết phát hiện ký ức bị phong ấn bởi ấn chú nhà họ Nguyên sau khi đã chém đứt cánh tay của người tri kỷ Tỳ Mộc Đồng Tử.",
            "en": "Tragedy at Rashomon and Mt. Oe: Onikiri uncovers the sealed memories manipulated by the Minamoto clan after severing his comrade Ibaraki Doji's arm.",
            "zh": "罗生门与大江山血色悲歌：鬼切斩断挚友茨木童子鬼手后冲破源氏契约封印，觉醒尘封记忆挥刀反叛。",
        },
        {
            "vi": ["「Ký ức bị phong ấn đã vỡ vụn... người chủ nhân lừa dối ta, hãy nhận lấy cơn thịnh nộ của thanh đao này!」"],
            "en": ["\"Sealed memories shatter at last... deceitful master, face the wrath of the blade you forged!\""],
            "zh": ["「被篡改的记忆已经破碎……欺骗我的主人啊，接下这柄鬼切之刃的怒火吧！」"],
        },
    ),
    (
        "cg_61", "story", "2021-04-12",
        "https://yys.v.netease.com/2021/0412/a30fd1a6a25ad9affa3d2d54cbb1210eqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/2/94.png",
        ["帝释天", "阿修罗"],
        {"vi": "Thiên Vực Thiên • Thượng Thiên — Hồng Liên Hoa Miện (Đế Thích Thiên & A Tu La)", "en": "Celestial Realm Arc Part I: Red Lotus Crown — Taishakuten & Asura CG", "zh": "天域篇·上篇"},
        {
            "vi": "Huyền thoại bi thương nhất Thiên Nhân Tộc: Đôi tri kỷ Đế Thích Thiên và chiến thần A Tu La từng cùng ước hẹn xây dựng thế giới không còn chiến tranh, trước khi âm mưu soán ngôi đẩy A Tu La xuống vực thẳm.",
            "en": "The Celestial clan's greatest tragedy: sworn companions Taishakuten and war god Asura vow to build a world free of war before betrayal plunges Asura into the abyss.",
            "zh": "天人族史诗上篇：挚友帝释天与战神阿修罗共许无战之世的理想，却在王座背叛中走向决裂深渊。",
        },
        {
            "vi": [
                "「A Tu La, ngươi chính là vị anh hùng rực rỡ nhất trong trái tim ta.」",
                "「Vì lý tưởng thanh tẩy Thiên Vực, ta nguyện một mình gánh lấy tội danh phản bội ngươi!」",
            ],
            "en": [
                "\"Asura, you have always been the brightest hero within my heart.\"",
                "\"To cleanse the Celestial Realm, I alone will bear the sin of betraying you!\"",
            ],
            "zh": [
                "「阿修罗，你永远是我心中最耀眼的英雄。」",
                "「为了净化天域的理想，背叛你的罪名，便由我一人承担！」",
            ],
        },
    ),
    (
        "cg_62", "story", "2021-06-07",
        "https://yys.v.netease.com/2021/0607/39b2575198f78f5b5a874e59c3893b96qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/3/152.jpg",
        ["阿修罗", "帝释天"],
        {"vi": "Thiên Vực Thiên • Hạ Thiên — Đại Chiến Thiện Kiến Thành", "en": "Celestial Realm Arc Finale: Fall of Sudarsana — Asura & Taishakuten CG", "zh": "动画剧场「天域篇·下篇」"},
        {
            "vi": "Từ đáy vực tối tăm bò ngược lên đỉnh Thiện Kiến Thành, Ma Thần A Tu La đối mặt Tân Vương Đế Thích Thiên trong trận tử chiến đẫm cánh sen đỏ, hé lộ chân tướng đau xót đằng sau sự phản bội.",
            "en": "Clawing his way up from the abyss to Sudarsana's throne, Demon God Asura confronts King Taishakuten in a crimson-lotus duel revealing the agonizing truth behind their rift.",
            "zh": "天域篇大结局：阿修罗自深渊杀回善见城王座，红莲漫天中揭开帝释天以身殉道的残酷真相。",
        },
        {
            "vi": ["「Đế Thích Thiên! Dù phải phá nát cả Thiện Kiến Thành này, ta cũng phải bắt ngươi trả lời trước mặt ta!」"],
            "en": ["\"Taishakuten! Even if I tear down all of Sudarsana, you will answer me face to face!\""],
            "zh": ["「帝释天！就算踏碎整座善见城，我也要你亲口给我一个答案！」"],
        },
    ),
    (
        "cg_63", "story", "2020-06-08",
        "https://yys.v.netease.com/2020/0608/bd45937edc3db523000fed45e23642fcqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/3/146.png",
        ["大岳丸", "荒川之主", "鬼王酒吞童子"],
        {"vi": "Quyết Chiến Kinh Đô — Hải Quốc Chung Chương", "en": "Final Battle of Kyoto — Sealand Finale CG", "zh": "京都决战 海国终章"},
        {
            "vi": "Toàn bộ thế lực Âm Dương Sư, Đại Giang Sơn và Bách Quỷ Bình An Kinh hợp sức nghênh chiến đại quân Hải Quốc của Đại Nhạc Hoàn trong trận chiến bảo vệ Kinh Đô lịch sử.",
            "en": "Onmyoji Masters, Mt. Oe's Oni King, and all yokai of Heian-Kyo unite against Otakemaru's Sealand armada in the historic defense of Kyoto.",
            "zh": "平安京众阴阳师与大江山百鬼同心协力，迎战海国少主大岳丸大军，谱写京都保卫战终章。",
        },
        {
            "vi": ["「Bình An Kinh là mái nhà chung của cả con người lẫn yêu quái — hôm nay chúng ta cùng kề vai tử chiến!」"],
            "en": ["\"Heian-Kyo is home to humans and yokai alike—today we stand shoulder to shoulder! \""],
            "zh": ["「平安京是人与妖共同的家园，今日吾等并肩死战到底！」"],
        },
    ),
    (
        "cg_64", "collab", "2019-08-21",
        "https://yys.v.netease.com/qita/sishen.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/4/36.jpg",
        ["黑崎一护", "朽木露琪亚"],
        {"vi": "Trảm Phách Đao Thức Tỉnh — CG Liên Động BLEACH", "en": "Zanpakuto Awakened — BLEACH Crossover CG", "zh": "《阴阳师》× TV动画《BLEACH境·界》限定联动"},
        {
            "vi": "Tử thần thay thế Ichigo Kurosaki cùng Rukia Kuchiki đáp xuống đêm tối Bình An Kinh, giải phóng Vạn Giải (Bankai) Nguyệt Nha Thiên Xung chém tan đám Hollow xâm nhập.",
            "en": "Substitute Soul Reaper Ichigo Kurosaki and Rukia Kuchiki descend into Heian-Kyo's night, unleashing Bankai Getsuga Tensho against invading Hollows.",
            "zh": "代理死神黑崎一护与朽木露琪亚降临平安京夜空，卍解月牙天冲斩灭虚群。",
        },
        {
            "vi": ["「Vạn Giải — Thiên Tỏa Trảm Nguyệt! Ta sẽ bảo vệ tất cả những người đứng phía sau lưng mình!」"],
            "en": ["\"Bankai—Tensa Zangetsu! I will protect everyone standing behind me!\""],
            "zh": ["「卍解——天锁斩月！身后的同伴，全部由我来守护！」"],
        },
    ),
    (
        "cg_65", "collab", "2018-07-27",
        "https://yys.v.netease.com/2018/0727/da205735e3e1a3f1719645736265fc4fqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/4/30.jpg",
        ["鬼灯", "阿香", "蜜桃&芥子"],
        {"vi": "Đệ Nhất Phụ Tá Địa Ngục — CG Liên Động Quỷ Đăng Lãnh Triệt", "en": "Chief Aide of Hell — Hozuki's Coolheadedness Crossover CG", "zh": "《阴阳师》鬼灯联动"},
        {
            "vi": "Phụ tá đắc lực của Diêm Ma Đại Vương là Quỷ Đăng cầm chùy sắt Lang Nha đi công tác sang Âm Giới Bình An Kinh cùng A Hương và cặp thần tượng Mật Đào & Giới Tử.",
            "en": "King Enma's stoic chief aide Hozuki arrives on business in Heian-Kyo's underworld alongside Oko and idol duo Maki & Karashi.",
            "zh": "阎魔大王第一辅佐官鬼灯手持狼牙棒出差平安京冥府，与阿香、蜜桃&芥子展开地狱日常。",
        },
        {
            "vi": ["「Kẻ nào dám lười biếng gây rối nơi địa ngục, cây chùy sắt của Quỷ Đăng này sẽ chỉnh đốn ngay lập tức.」"],
            "en": ["\"Anyone slacking off or causing trouble in Hell will answer directly to my iron club.\""],
            "zh": ["「敢在地狱偷懒闹事的家伙，这根狼牙棒会立刻让他明白规矩。」"],
        },
    ),
    (
        "cg_66", "onmyoji", "2017-08-28",
        "https://nie.v.netease.com/nie/2017/0828/7f0aa9cbf5f1c35a69036ae692c16fd0qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/1/1.png",
        ["葛叶", "梦山白藏主"],
        {"vi": "Đại Âm Dương Sư An Bội Tình Minh — CG Nhân Vật Chính", "en": "Master Onmyoji Abe no Seimei — Character CG", "zh": "《阴阳师》主角晴明介绍视频"},
        {
            "vi": "Thiên tài Âm Dương Sư đứng đầu Bình An Kinh tự phong ấn nửa ký ức để hóa giải tà niệm, dùng quạt xếp và bùa chú Ngũ Mang Tinh duy trì sự cân bằng giữa hai cõi âm dương.",
            "en": "Heian-Kyo's foremost genius Onmyoji seals away his own memories to quell dark corruption, wielding his folding fan and pentagram talismans to balance two worlds.",
            "zh": "平安京第一天才阴阳师安倍晴明自封记忆平息暗面，执扇画符维系人鬼两界平衡。",
        },
        {
            "vi": ["「Dù đánh mất ký ức quá khứ, khế ước bảo vệ Bình An Kinh trên đầu ngón tay ta chưa từng phai nhạt.」"],
            "en": ["\"Even without my past memories, the pact to protect Heian-Kyo at my fingertips never fades.\""],
            "zh": ["「纵使遗忘过往记忆，指尖守护平安京的契约亦从未褪色。」"],
        },
    ),
    (
        "cg_67", "onmyoji", "2017-08-28",
        "https://nie.v.netease.com/nie/2017/0828/026ad7bb2c42f78cb6fa08478fd7895cqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/1/2.png",
        [],
        {"vi": "Thiếu Nữ Tâm Linh Thần Nhạc — CG Nhân Vật Chính", "en": "Mystic Maiden Kagura — Character CG", "zh": "《阴阳师》主角神乐介绍视频"},
        {
            "vi": "Cô bé trầm lặng cầm chiếc ô giấy đỏ sở hữu linh lực thông linh thuần khiết, luôn sát cánh bên Tình Minh và dùng Thông Linh • Tật Phong hỗ trợ đồng đội vượt mọi hiểm nguy.",
            "en": "A quiet young girl carrying a crimson parasol and pure spiritual sensitivity, standing beside Seimei to channel Storm wind spirits for her allies.",
            "zh": "撑着红纸伞的沉默少女神乐拥有纯净通灵之力，常伴晴明左右以疾风之力援助同伴。",
        },
        {
            "vi": ["「Chiếc ô đỏ này sẽ che mưa chắn gió cho Tình Minh và tất cả mọi người trong sân viện.」"],
            "en": ["\"This red parasol will shelter Seimei and everyone in our courtyard from wind and rain.\""],
            "zh": ["「这把红伞，会替晴明和庭院里的大家遮挡风雨。」"],
        },
    ),
    (
        "cg_68", "onmyoji", "2017-08-28",
        "https://nie.v.netease.com/nie/2017/0828/d29a151ed84a91a3a9646ff0e46b0b6eqt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/1/3.png",
        [],
        {"vi": "Hoàng Tộc Cung Tiễn Nguyên Bác Nhã — CG Nhân Vật Chính", "en": "Noble Archer Minamoto no Hiromasa — Character CG", "zh": "《阴阳师》主角源博雅介绍视频"},
        {
            "vi": "Quý công tử hoàng tộc giỏi cả sáo trúc lẫn thần cung tru tà, không màng lễ giáo cung đình mà rong ruổi khắp Bình An Kinh để tìm lại người em gái thất lạc Thần Nhạc.",
            "en": "A royal nobleman master of both flute and demon-slaying bow, forsaking court pomp to search Heian-Kyo for his long-lost sister Kagura.",
            "zh": "精通笛音与诛邪箭术的皇室贵公子源博雅，不拘礼法游历平安京只为寻回失散妹妹。",
        },
        {
            "vi": ["「Mũi tên của Nguyên Bác Nhã này chỉ bắn gục yêu tà, tuyệt đối không làm tổn thương kẻ có nghĩa khí!」"],
            "en": ["\"My arrows strike down evil alone—they never harm a soul of honor!\""],
            "zh": ["「我源博雅的箭只诛妖邪，绝不伤重情重义之辈！」"],
        },
    ),
    (
        "cg_69", "onmyoji", "2017-08-28",
        "https://nie.v.netease.com/nie/2017/0828/583c6668e5ef4c4047b363d10d3fbad7qt.mp4",
        "https://yys.res.netease.com/pc/zt/20230421141009/data/video/1/4.png",
        [],
        {"vi": "Chiêm Tinh Bất Lão Bát Bách Tỳ Khâu Ni — CG Nhân Vật Chính", "en": "Immortal Diviner Yao Bikuni — Character CG", "zh": "《阴阳师》主角八百比丘尼介绍视频"},
        {
            "vi": "Vì ăn nhầm thịt Nhân Ngư mà mang lời nguyền trường sinh bất tử suốt hàng trăm năm, nữ pháp sư chiêm tinh Bát Bách Tỳ Khâu Ni tìm đến Tình Minh để giải khai định mệnh.",
            "en": "Cursed with centuries of ageless immortality after tasting mermaid flesh, star-diviner Yao Bikuni seeks out Seimei to unravel her intertwined fate.",
            "zh": "因误食人鱼肉而背负百年不老诅咒的占卜巫女八百比丘尼，循星象指引与晴明相遇以解开宿命。",
        },
        {
            "vi": ["「Ngôi sao định mệnh đã dẫn lối ta chờ đợi suốt mấy trăm năm để gặp được ngài, Tình Minh đại nhân.」"],
            "en": ["\"The stars of destiny guided my centuries-long vigil until the day we finally met, Master Seimei.\""],
            "zh": ["「星象指引我守候数百年光阴，只为等到与您相遇的今日，晴明大人。」"],
        },
    ),
]


def build_cg_archive_i18n(all_heroes_list: list[dict]) -> list[dict]:
    hero_by_cn = {h["name"]["zh"]: h for h in all_heroes_list}
    cg_list_out = []
    hero_cg_map: dict[int, list[dict]] = {}

    web_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sub_path = os.path.join(web_root, "data", "cg_subtitles_i18n.json")
    subs_map = json.load(open(sub_path, encoding="utf-8")) if os.path.isfile(sub_path) else {}
    yt_links_path = os.path.join(web_root, "data", "cg_youtube_links.json")
    yt_links_map = json.load(open(yt_links_path, encoding="utf-8")) if os.path.isfile(yt_links_path) else {}

    for cg_id, cat, dt, mp4, r_cov, h_cns, title_i18n, syn_i18n, dlg_i18n in OFFICIAL_CG_ARCHIVE_RAW:
        ext = ".png" if r_cov.lower().endswith(".png") else ".jpg"
        local_cover = f"/cdn-img/cg_covers/{cg_id}{ext}"
        yt_info = yt_links_map.get(cg_id) or {}

        feat_heroes = []
        for cn in h_cns:
            h_obj = hero_by_cn.get(cn)
            if not h_obj:
                continue
            feat_heroes.append(
                {
                    "heroid": h_obj["heroid"],
                    "rarity": h_obj["rarity"],
                    "is_collab": bool(h_obj.get("is_collab")),
                    "name": h_obj["name"],
                    "avatar_url": h_obj["avatar_url"],
                }
            )
            hero_cg_map.setdefault(int(h_obj["heroid"]), []).append(
                {
                    "id": cg_id,
                    "title": title_i18n,
                    "date": dt,
                    "cover_url": local_cover,
                }
            )

        cg_list_out.append(
            {
                "id": cg_id,
                "category": cat,
                "category_label": CG_CAT_LABELS_I18N[cat],
                "date": dt,
                "mp4_url": mp4,
                "youtube_id": yt_info.get("youtube_id", ""),
                "youtube_url": yt_info.get("youtube_url", ""),
                "cover_url": local_cover,
                "remote_cover": r_cov,
                "title": title_i18n,
                "synopsis": syn_i18n,
                "dialogue": dlg_i18n,
                "subtitles": subs_map.get(cg_id, []),
                "featured_heroes": feat_heroes,
            }
        )

    # Gắn ngược danh sách CG vào từng Thức Thần tương ứng để có thể bấm xem CG ngay từ Hồ Sơ Thức Thần
    for h in all_heroes_list:
        h["cg_videos"] = hero_cg_map.get(int(h["heroid"]), [])

    return cg_list_out
