import concurrent.futures
import json
import os
import re
import sys
import urllib.request
from dataclasses import asdict

TOOL_DIR = r"C:\Users\Admin\Desktop\Onmyoji-MuMu-Tool"
SCRATCH_BRAIN = r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch"
WEB_ROOT = r"C:\Users\Admin\.gemini\antigravity\scratch\onmyoji-meta-hub"
DATA_DIR = os.path.join(WEB_ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)

sys.path.insert(0, TOOL_DIR)

from core.encounter_catalog import (
    SEVEN_DAY_ENCOUNTER_BOSSES,
    estimate_active_weekly_buff_key,
    get_scheduled_ultra_buff_step,
    get_today_encounter_boss,
)
from core.draft_duel_catalog import DRAFT_DUEL_SHIKIGAMI_DB, ROLE_LABELS_VN
from core.demon_duel_catalog import DEMON_DUEL_STRATEGIES, SHIKIGAMI_CATALOG

RARITY_MAP = {6: "UR", 5: "SP", 4: "SSR", 3: "SR", 2: "R", 1: "N"}

# Từ điển chuẩn hóa tên Global EN & Tiếng Việt cho các Thức Thần nổi bật / Meta 2026
HERO_CN_TO_EN_VN = {
    "大天狗·高天铁羽": ("Takamagahara Ootengu (UR)", "UR Đại Thiên Cẩu • Cao Thiên Thiết Vũ"),
    "妖刀姬·绯夜猎刃": ("Yoto Hime: Scarlet Nocturne (UR)", "UR Yêu Đao Cơ • Phi Dạ Liệp Nhận"),
    "雪御前": ("Yuki Gozen (UR)", "UR Tuyết Ngự Tiền"),
    "笼梦祸津神": ("Dreamweaver Magatsuhi", "SP Lung Mộng Họa Tân Thần"),
    "刻世命": ("Keshiming", "SSR Khắc Thế Mệnh"),
    "咲耶": ("Sakuya", "SSR Tiếu Gia (Sakuya)"),
    "石长姬": ("Iwanaga-hime", "SSR Thạch Trường Cơ"),
    "百羽凤凰火": ("Plumed Hououka", "SP Bách Vũ Phượng Hoàng Hỏa"),
    "不相狐禅": ("Inari Fox Zen", "SSR Bất Tương Hồ Thiền"),
    "毗沙门天": ("Bishamonten", "SSR Tỳ Sa Môn Thiên"),
    "天火命铃彦姬": ("Ignis Suzuhikohime", "SP Thiên Hỏa Mệnh Linh Ngạn Cơ"),
    "思金神": ("Omoikane", "SSR Tư Kim Thần"),
    "市加美": ("Ichikami", "SSR Thị Gia Mỹ"),
    "蚀月吸血姬": ("Eclipse Vampira", "SP Thực Nguyệt Hấp Huyết Cơ"),
    "灼华桃花妖": ("Blossoming Momo", "SP Chước Hoa Đào Hoa Yêu"),
    "梦山白藏主": ("Hakuzosu Unbound", "SP Mộng Sơn Bạch Tạng Chủ"),
    "梦引蝴蝶精": ("Dreamguide Butterfly", "SP Mộng Dẫn Hồ Điệp Tinh"),
    "妙主九命猫": ("Mystic Kyuumei Neko", "SP Diệu Chủ Cửu Mệnh Miêu"),
    "云间不见岳": ("Cloudpeak Fukengaku", "SP Vân Gian Bất Kiến Nhạc"),
    "荒骷髅": ("Odokuro (SSR)", "SSR Hoang Khô Lâu"),
    "时曜泷夜叉姬": ("Chronos Takiyashahime", "SP Thời Diệu Lung Dạ Xoa Cơ"),
    "神酿星熊童子": ("Brewmaster Hoshiguma", "SP Thần Nhưỡng Tinh Hùng Đồng Tử"),
    "鬼金羊": ("Kijinyang", "SSR Quỷ Kim Dương"),
    "猫川": ("Nekogawa", "SSR Miêu Xuyên"),
    "龙吟铃鹿御前": ("Dragonchant Suzuka Gozen", "SP Long Ngâm Linh Lộc Ngự Tiền"),
    "晨晖惠比寿": ("Dawnlight Ebisu", "SP Thần Huy Huệ Bỉ Thọ"),
    "泷": ("Taki", "SSR Lung (Taki)"),
    "修罗鬼童丸": ("Asura Kidomaru", "SP Tu La Quỷ Đồng Hoàn"),
    "饭笥": ("Mishige", "SSR Phạn Tư"),
    "初翎山风": ("Fledgling Yamakaze", "SP Sơ Linh Sơn Phong"),
    "御怨般若": ("Vengeful Hannya", "SP Ngự Oán Bát Nhã"),
    "山风": ("Yamakaze", "SSR Sơn Phong"),
    "小鹿男": ("Shishio", "SSR Tiểu Lộc Nam"),
    "两面佛": ("Ryomen", "SSR Lưỡng Diện Phật"),
    "葛叶": ("Kuzunoha", "SSR Cát Diệp"),
    "卑弥呼": ("Himiko", "SSR Ti Di Hô (Himiko)"),
    "神无月": ("Kannazuki", "SSR Thần Vô Nguyệt"),
    "平将门": ("Taira no Masakado", "SSR Bình Tướng Môn"),
    "瑶音紧那罗": (" Melodic Kinnara (SP)", "SP Dao Âm Khẩn Na La"),
    "伊邪那美": ("Izanami", "SSR Y Tà Na Mỹ"),
    "天照": ("Amaterasu", "SSR Thiên Chiếu"),
    "月读": ("Tsukuyomi", "SSR Nguyệt Độc"),
    "须佐之男": ("Susanoo", "SSR Tu Tá Chi Nam"),
    "神启荒": ("Divine Prophet Susabi", "SP Thần Khải Hoang"),
    "鲸汐千姬": ("Senhime Resurgent", "SP Kình Tịch Thiên Cơ"),
    "千姬": ("Senhime", "SSR Thiên Cơ"),
    "食灵": ("Shokurei", "SSR Thực Linh"),
    "纺愿缘结神": ("Bondweaver Enmusubi", "SP Phường Nguyện Duyên Kết Thần"),
    "缘结神": ("Enmusubi", "SSR Duyên Kết Thần"),
    "因幡辉夜姬": ("Inaba Kaguya", "SP Nhân Phiên Huy Dạ Cơ"),
    "辉夜姬": ("Kaguya", "SSR Huy Dạ Cơ"),
    "流光追月神": ("Luminary Oitsuki", "SP Lưu Quang Truy Nguyệt Thần"),
    "追月神": ("Oitsuki", "SR Truy Nguyệt Thần"),
    "不见岳": ("Fukengaku", "SSR Bất Kiến Nhạc"),
    "熔火不见岳": ("Lavaforged Fukengaku", "SP Dung Hỏa Bất Kiến Nhạc"),
    "祸津神": ("Magatsuhi", "SSR Họa Tân Thần"),
    "封阳君": ("Fengyang", "SSR Phong Dương Quân"),
    "龙珏": ("Loongjue", "SSR Long Giác"),
    "言灵": ("Kotodama", "SSR Ngôn Linh"),
    "季": ("Shiki", "SSR Quý (Shiki)"),
    "孔雀明王": ("Kujaku-Myoo", "SSR Khổng Tước Minh Vương"),
    "阿修罗": ("Asura", "SSR A Tu La"),
    "帝释天": ("Taishakuten", "SSR Đế Thích Thiên"),
    "缚骨清姬": ("Bonebound Kiyohime", "SP Phược Cốt Thanh Cơ"),
    "麓铭大岳丸": ("warden Otakemaru (SP)", "SP Lộc Minh Đại Nhạc Hoàn"),
    "大岳丸": ("Otakemaru", "SSR Đại Nhạc Hoàn"),
    "铃鹿御前": ("Suzuka Gozen", "SSR Linh Lộc Ngự Tiền"),
    "紧那罗": ("Kinnara", "SSR Khẩn Na La"),
    "不知火": ("Shiranui", "SSR Bất Tri Hỏa"),
    "鬼王酒吞童子": ("Demoniac Shuten Doji", "SP Quỷ Vương Tửu Thôn Đồng Tử"),
    "酒吞童子": ("Shuten Doji", "SSR Tửu Thôn Đồng Tử"),
    "八岐大蛇": ("Orochi", "SSR Bát Kỳ Đại Xà"),
    "神堕八岐大蛇": ("Fallen God Orochi", "SP Thần Đọa Bát Kỳ Đại Xà"),
    "空相面灵气": ("Void Menreiki", "SP Không Tướng Diện Linh Khí"),
    "面灵气": ("Menreiki", "SSR Diện Linh Khí"),
    "禅心云外镜": ("Zen Ungaikyo", "SP Thiền Tâm Vân Ngoại Kính"),
    "云外镜": ("Ungaikyo", "SSR Vân Ngoại Kính"),
    "寻香行": ("Jinkougyou", "SSR Tầm Hương Hành"),
    "雪童子": ("Yuki Doji", "SSR Tuyết Đồng Tử"),
    "聆海金鱼姬": ("Seawatch Kingyo", "SP Linh Hải Kim Ngư Cơ"),
    "缚姬": ("Hone Onna / SP Kiyohime", "SP Thanh Cơ"),
    "蝎女": ("Sasori", "SR Yết Nữ (Bọ Cạp)"),
    "丑时之女": ("Ushi no Toki", "R Sửu Thời Chi Nữ"),
    "书翁": ("Bukkuman", "SR Thư Ông"),
    "清姬": ("Kiyohime", "SR Thanh Cơ"),
    "妖琴师": ("Maestro", "SR Yêu Cầm Sư"),
    "山兔": ("Yamausagi", "R Sơn Thố"),
    "镰鼬": ("Kamaitachi", "SR Liêm Dứu"),
    "座敷童子": ("Zashiki", "R Tọa Phu Đồng Tử"),
    "孟婆": ("Meng Po", "SR Mạnh Bà"),
    "星熊童子": ("Hoshiguma Doji", "SR Tinh Hùng Đồng Tử"),
    "日和坊": ("Hiyoribo", "SR Nhật Hòa Phường"),
    "匣中少女": ("Hako Shoujo", "SR Hạp Trung Thiếu Nữ"),
    "一目连": ("Ichimokuren", "SSR Nhất Mục Liên"),
    "白藏主": ("Hakuzosu", "SSR Bạch Tạng Chủ"),
    "梦寻山兔": ("Dreaming Yamausagi", "SP Mộng Tầm Sơn Thố"),
    "本真三尾狐": ("Trueself Mio", "SP Bản Chân Tam Vĩ Hồ"),
    "渺念萤草": ("Wistful Kusa", "SP Miểu Niệm Huỳnh Thảo"),
    "苍风一目连": ("Azurestorm Ichimokuren", "SP Thương Phong Nhất Mục Liên"),
    "炼狱茨木童子": ("Inferno Ibaraki Doji", "SP Luyện Ngục Tỳ Mộc Đồng Tử"),
    "茨木童子": ("Ibaraki Doji", "SSR Tỳ Mộc Đồng Tử"),
    "烬天玉藻前": ("Blazing Tamamonomae", "SP Tẫn Thiên Ngọc Tảo Tiền"),
    "玉藻前": ("Tamamonomae", "SSR Ngọc Tảo Tiền"),
    "蝉冰雪女": ("Frosty Yuki Onna", "SP Thiền Băng Tuyết Nữ"),
    "夜溟彼岸花": ("Nightveil Higanbana", "SP Dạ Minh Bỉ Ngạn Hoa"),
    "彼岸花": ("Higanbana", "SSR Bỉ Ngạn Hoa"),
    "浮世青行灯": ("Worldly Aoandon", "SP Phù Thế Thanh Hành Đăng"),
    "青行灯": ("Aoandon", "SSR Thanh Hành Đăng"),
    "骁浪荒川之主": ("Valiant Lord Arakawa", "SP Kiêu Lãng Hoang Xuyên"),
    "御馔津": ("Miketsu", "SSR Ngự Soạn Tân"),
    "稻荷神御馔津": ("Divine Miketsu", "SP Đạo Hà Thần Ngự Soạn Tân"),
    "阎魔": ("Enma", "SSR Diêm Ma"),
    "大天狗": ("Ootengu", "SSR Đại Thiên Cẩu"),
    "妖刀姬": ("Yoto Hime", "SSR Yêu Đao Cơ"),
    "赤影妖刀姬": ("Crimson Yoto Hime", "SP Xích Ảnh Yêu Đao Cơ"),
    "鬼切": ("Onikiri", "SSR Quỷ Thiết"),
    "天剑韧心鬼切": ("Reforged Onikiri", "SP Thiên Kiếm Quỷ Thiết"),
    "花鸟卷": ("Hana", "SSR Hoa Điểu Quyển"),
    "绘世花鸟卷": ("Virtuoso Hana", "SP Hội Thế Hoa Điểu Quyển"),
    "荒": ("Susabi", "SSR Hoang"),
    "辉夜": ("Kaguya", "SSR Huy Dạ Cơ"),
    "蟹姬": ("Kanihime", "SR Giải Cơ"),
    "黑童子": ("Kuro", "SR Hắc Đồng Tử"),
    "鬼使黑": ("Kuro Mujou", "SR Quỷ Sử Hắc"),
    "姑获鸟": ("Ubume", "SR Cô Hoạch Điểu"),
    "待宵姑获鸟": ("Nightwing Ubume", "SP Đãi Tiêu Cô Hoạch Điểu"),
    "久次良": ("Kujira", "SR Cửu Thứ Lương"),
    "化鲸": ("Bake-kujira", "SR Hóa Kình"),
    "椒图": ("Shouzu", "R Tiêu Đồ"),
    "铁鼠": ("Tesso", "R Thiết Thử"),
}

# Từ điển 78 Ngự Hồn chuẩn Global EN + Tiếng Việt
SOUL_CN_MAP = {
    "狂骨": ("Kyokotsu", "Cuồng Cốt", "kyokotsu"),
    "隐念": ("Possessor", "Ẩn Niệm", "possessor"),
    "海月火玉": ("Sea Moon Fire Jade", "Hải Nguyệt Hỏa Ngọc", "sea_moon"),
    "破势": ("Shadow", "Phá Thế", "shadow"),
    "针女": ("Seductress", "Châm Nữ", "seductress"),
    "心眼": ("Watcher", "Tâm Nhãn", "watcher"),
    "镇墓兽": ("Tomb Guard", "Trấn Mộ Thú", "tomb_guard"),
    "网切": ("Claws", "Võng Thiết", "claws"),
    "伤魂鸟": (" Fenikkusu", "Thương Hồn Điểu", "fenikkusu"),
    "恶楼": ("Akuro", "Ác Lâu", "akuro"),
    "遗念火": ("Wispzoa", "Di Niệm Hỏa", "wispzoa"),
    "油赤子": ("Abura-akago", "Du Xích Tử", "abura_akago"),
    "火之车": ("Hi-no-Kuruma", "Hỏa Chi Xa", "hino_kuruma"),
    "火灵": ("Azure Basan", "Hỏa Linh", "azure_basan"),
    "招财猫": ("Fortune Cat", "Chiêu Tài Miêu", "fortune_cat"),
    "涂佛": ("Nuribotoke", "Đồ Phật", "nuribotoke"),
    "轮入道": ("Soultaker", "Luân Nhập Đạo", "soultaker"),
    "共潜": ("Merrow", "Cộng Tiềm", "merrow"),
    "钓瓶火": ("Dangler", "Điếu Bình Hỏa", "dangler"),
    "奉海图": ("Houkaizu", "Phụng Hải Đồ", "houkaizu"),
    "贝吹坊": ("Hokaibo", "Bối Xuy Phường", "hokaibo"),
    "元兴寺": ("Bell-Haunt", "Nguyên Hưng Tự", "bell_haunt"),
    "蚌精": ("Sea Sprite", "Bạng Tinh", "sea_sprite"),
    "地藏像": ("Jizo Statue", "Địa Tạng Tượng", "jizo_statue"),
    "薙魂": ("Soul Edge", "Thế Hồn", "soul_edge"),
    "木魅": ("Tree Nymph", "Mộc Mị", "tree_nymph"),
    "返魂香": ("Soulfire / Return", "Phản Hồn Hương", "return_soul"),
    "珍珠": ("Pearl", "Trân Châu", "pearl"),
    "树妖": ("Tree Spirit", "Thụ Yêu", "tree_spirit"),
    "雪幽魂": ("Snow Spirit", "Tuyết U Hồn", "snow_spirit"),
    "魅妖": ("Temptress", "Mị Yêu", "temptress"),
    "魍魉之匣": ("Mimic", "Võng Lượng Chi Hạp", "mimic"),
    "钟灵": ("Clock", "Chung Linh", "clock"),
    "反枕": ("Shy Soul", "Phản Chẩm", "shy_soul"),
    "日女巳时": ("Dawn Fairy", "Nhật Nữ Tỵ Thời", "dawn_fairy"),
    "狰": ("Scarlet", "Tranh", "scarlet"),
    "镜姬": ("Mirror Lady", "Kính Cơ", "mirror_lady"),
    "被服": ("Boroboroton", "Bị Phục", "boroboroton"),
    "涅槃之火": ("Holy Flame", "Niết Bàn Chi Hỏa", "holy_flame"),
    "三味": ("Samisen", "Tam Vị", "samisen"),
    "蝠翼": ("Nightwing", "Bức Dực", "nightwing"),
    "阴摩罗": ("Harpy", "Âm Ma La", "harpy"),
    "鸣屋": ("House Imp", "Minh Ốc", "house_imp"),
    "骰子鬼": ("Dice Sprite", "Xúc Xắc Quỷ", "dice_sprite"),
    "幽谷响": ("Echoer", "U Cốc Hưởng", "echoer"),
    "兵主部": ("Hyosube", "Binh Chủ Bộ", "hyosube"),
    "青女房": ("Aonyobo", "Thanh Nữ Phòng", "aonyobo"),
    "飞缘魔": ("Hienma", "Phi Duyên Ma", "hienma"),
    "出世螺": ("Conch Blower", "Xuất Thế Loa", "conch"),
    "应声虫": ("Yes-Bug", "Ứng Thanh Trùng", "yes_bug"),
    "叠叩": ("Kasane", "Điệp Khấu", "kasane"),
    "八咫镜": ("Mirror of Yata", "Bát Xích Kính", "mirror_of_yata"),
    "稻荷穗箭": ("Prosperity Arrow", "Đạo Hà Tuệ Tiễn", "prosperity_arrow"),
    "土蜘蛛": ("Tsuchigumo", "Thổ Tri Thù (Boss 2 Món)", "tsuchigumo"),
    "胧车": ("Oboroguruma", "Lung Xa (Boss 2 Món)", "oboroguruma"),
    "荒骷髅": ("Odokuro", "Hoang Khô Lâu (Boss 2 Món)", "odokuro"),
    "地震鲶": ("Namazu", "Địa Chấn Niệm (Boss 2 Món)", "namazu"),
    "蜃气楼": ("Shinkirou", "Thận Khí Lâu (Boss 2 Món)", "shinkirou"),
    "鬼灵歌伎": ("Ghostly Songstress", "Quỷ Linh Ca Kỹ (Boss 2 Món)", "songstress"),
    "夜荒魂": ("Nightly Aramitama", "Dạ Hoang Hồn (Boss 2 Món)", "aramitama"),
}

CN_TO_VN_TERMS = [
    ("唯一效果。", "【Hiệu ứng duy nhất】 "),
    ("唯一被动，", "【Bị động duy nhất】 "),
    ("先机：", "【Tiên Cơ】 "),
    ("【施放】", "【Kích hoạt】 "),
    ("非召唤物友方", "đồng đội (không phải vật triệu hồi)"),
    ("友方全体", "toàn bộ đồng đội"),
    ("全体友方", "toàn bộ đồng đội"),
    ("指定友方目标", "1 đồng đội chỉ định"),
    ("友方目标", "mục tiêu đồng đội"),
    ("敌方全体", "toàn bộ kẻ địch"),
    ("全体敌方", "toàn bộ kẻ địch"),
    ("指定敌方目标", "1 kẻ địch chỉ định"),
    ("敌方目标", "mục tiêu kẻ địch"),
    ("对怪物", "lên Quái vật (PvE)"),
    ("怪物", "Quái vật"),
    ("造成伤害时", "Khi gây sát thương"),
    ("受到伤害时", "Khi chịu sát thương"),
    ("受到暴击时", "Khi bị bạo kích"),
    ("战斗开始时", "Khi bắt đầu trận đấu"),
    ("回合开始时", "Khi bắt đầu lượt"),
    ("回合结束时", "Khi kết thúc lượt"),
    ("行动结束时", "Khi kết thúc hành động"),
    ("暴击伤害", "ST Chí Mạng"),
    ("效果命中", "Chính Xác"),
    ("效果抵抗", "Kháng Hiệu Ứng"),
    ("生命上限", "Máu tối đa"),
    ("生命比例", "tỷ lệ Máu"),
    ("基础概率", "tỷ lệ cơ bản"),
    ("无视防御", "bỏ qua Phòng thủ"),
    ("间接伤害", "sát thương gián tiếp"),
    ("真实伤害", "sát thương chuẩn"),
    ("行动条", "thanh hành động"),
    ("新的回合", "lượt mới"),
    ("控制效果", "hiệu ứng khống chế"),
    ("不可驱散", "không thể xóa bỏ"),
    ("无法驱散", "không thể xóa bỏ"),
    ("鬼火", "Quỷ Hỏa"),
    ("暴击", "Chí Mạng"),
    ("攻击加成", "Tấn Công "),
    ("防御加成", "Phòng Thủ "),
    ("生命加成", "Máu "),
    ("攻击", "Tấn Công"),
    ("防御", "Phòng Thủ"),
    ("生命", "Máu"),
    ("速度", "Tốc Độ"),
    ("护盾", "Khiên chắn"),
    ("治疗", "Hồi máu"),
    ("免疫", "Miễn nhiễm"),
    ("眩晕", "Choáng"),
    ("冰冻", "Đóng băng"),
    ("沉睡", "Ngủ"),
    ("混乱", "Hỗn loạn"),
    ("沉默", "Câm lặng"),
    ("挑衅", "Khiêu khích"),
    ("嘲讽", "Khiêu khích"),
    ("易碎", "Dễ Vỡ"),
    ("伤害增加至", " Sát thương tăng lên "),
    ("伤害提升至", " Sát thương tăng lên "),
    ("伤害增加", " Tăng sát thương "),
    ("伤害提升", " Tăng sát thương "),
    ("持续至战斗结束", " duy trì đến hết trận "),
    ("持续回合数增加", " tăng số lượt duy trì "),
    ("施放妖术后", "Sau khi thi triển yêu thuật"),
    ("施放", " thi triển "),
    ("妖术", " yêu thuật "),
    ("解锁", " mở khóa "),
    ("消耗", " tiêu hao "),
    ("额外", " thêm "),
    ("依次", " lần lượt "),
    ("每次", " mỗi lần "),
    ("期间", " trong thời gian này "),
    ("自身外的所有目标", " mọi mục tiêu ngoài bản thân "),
    ("自身", " bản thân "),
    ("其他", " khác "),
    ("指定", " chỉ định "),
    ("并使", ", đồng thời giúp "),
    ("并为", ", đồng thời cho "),
    ("使", " giúp "),
    ("为", " cho "),
    ("对", " lên "),
    ("若", " nếu "),
    ("且", " và "),
    ("并", " đồng thời "),
    ("至", " lên "),
    ("持续", " duy trì "),
    ("回合", " lượt "),
    ("提升", " tăng "),
    ("增加", " cộng thêm "),
    ("降低", " giảm "),
    ("削减", " cắt giảm "),
    ("恢复", " hồi phục "),
    ("附加", " gán thêm "),
    ("召唤", " triệu hồi "),
    ("攻击", " tấn công "),
    ("获得", " nhận "),
    ("造成", " gây "),
    ("承受", " chịu "),
    ("触发", " kích hoạt "),
    ("上限", " tối đa "),
    ("伤害", " sát thương "),
    ("概率", " tỷ lệ "),
    ("层", " tầng "),
    ("次", " lần "),
    ("点", " điểm "),
]


def translate_mechanic_cn_to_vn(text: str) -> str:
    if not text:
        return ""
    out = text
    out = re.sub(r"Lv\.(\d)\s*", r"Lv.\1: ", out)
    for cn, vn in CN_TO_VN_TERMS:
        out = out.replace(cn, f" {vn.strip()} ")
    out = out.replace("，", ", ").replace("。", ". ").replace("；", "; ").replace("：", ": ")
    out = re.sub(r"\s+([,.;:!?])", r"\1", out)
    out = re.sub(r"\s+", " ", out).strip()
    return out


def fetch_hero_skills_netease(heroid: int):
    ua = {"User-Agent": "Mozilla/5.0"}
    skills_out = []
    for awake in (0, 1):
        url = f"https://g37simulator.webapp.163.com/get_hero_skill?heroid={heroid}&awake={awake}&level=40&star=6"
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=7).read().decode("utf-8", "ignore")
            payload = json.loads(raw)
            data = payload.get("data") or {}
            if not isinstance(data, dict):
                continue
            parsed = []
            for sk_id, sk in sorted(data.items()):
                if not str(sk_id).isdigit() or not isinstance(sk, dict):
                    continue
                icon_id = sk.get("icon") or sk_id
                upgrades_cn = sk.get("desc") or sk.get("simplify_desc") or []
                parsed.append(
                    {
                        "skill_id": str(sk_id),
                        "name_cn": sk.get("name", ""),
                        "orb_cost": sk.get("consume_val", 0),
                        "icon_url": f"/cdn-img/skill/{icon_id}.png",
                        "summary_cn": sk.get("normal_simplify_desc") or sk.get("normaldesc") or "",
                        "summary_vn": translate_mechanic_cn_to_vn(sk.get("normal_simplify_desc") or sk.get("normaldesc") or ""),
                        "detail_cn": sk.get("normaldesc") or "",
                        "detail_vn": translate_mechanic_cn_to_vn(sk.get("normaldesc") or ""),
                        "upgrades_cn": upgrades_cn,
                        "upgrades_vn": [translate_mechanic_cn_to_vn(u) for u in upgrades_cn],
                        "extra_skills": [
                            {
                                "name_cn": ex.get("name", ""),
                                "desc_cn": ex.get("normaldesc") or ex.get("normal_simplify_desc") or "",
                                "desc_vn": translate_mechanic_cn_to_vn(ex.get("normaldesc") or ex.get("normal_simplify_desc") or ""),
                            }
                            for ex in (sk.get("extra_skills") or [])
                            if isinstance(ex, dict)
                        ],
                    }
                )
            if len(parsed) >= len(skills_out):
                skills_out = parsed
            if skills_out and awake == 0 and len(skills_out) >= 3:
                break
        except Exception:
            continue
    return skills_out


def main():
    with open(os.path.join(SCRATCH_BRAIN, "g37_heroid_list.json"), encoding="utf-8") as f:
        g37 = json.loads(f.read().strip("() ;")).get("data", {})
    with open(os.path.join(SCRATCH_BRAIN, "cbg_game_auto_config.js"), encoding="utf-8") as f:
        raw_cbg = f.read()
    cbg = json.loads(raw_cbg.split("=", 1)[1].strip().rstrip(";"))

    # Bổ sung ánh xạ tên EN/VN từ Draft Duel Catalog
    draft_by_cn = {}
    for d in DRAFT_DUEL_SHIKIGAMI_DB:
        draft_by_cn[d.name_cn.strip()] = d
        if d.name_cn.strip() not in HERO_CN_TO_EN_VN:
            HERO_CN_TO_EN_VN[d.name_cn.strip()] = (d.name_en, f"{d.rarity} {d.name_vn}")

    # Thống kê đội hình Boss nào dùng Thức Thần nào
    encounter_usage_by_cn = {}
    encounter_bosses_json = []
    today_boss = get_today_encounter_boss()

    for b_idx, boss in enumerate(SEVEN_DAY_ENCOUNTER_BOSSES):
        cur_buff = get_scheduled_ultra_buff_step(boss, week_delta=0) if boss.is_ultra else None
        nxt_buff = get_scheduled_ultra_buff_step(boss, week_delta=1) if boss.is_ultra else None

        def serialize_team(t, buff_obj=None):
            members_json = []
            for m in t.members:
                cn_m = re.search(r"\(([^)]+)\)", m.name_vn_cn)
                cn_name = cn_m.group(1).strip() if cn_m else ""
                if cn_name:
                    encounter_usage_by_cn.setdefault(cn_name, []).append(
                        {
                            "boss_key": boss.boss_key,
                            "boss_name": boss.name_en,
                            "day_short": boss.day_short,
                            "buff_key": buff_obj.buff_key if buff_obj else "normal",
                            "buff_vn": buff_obj.name_vn if buff_obj else "Cố định",
                            "souls": m.souls_en_vn,
                            "stats_246": m.stats_246,
                            "bvid": t.bvid,
                        }
                    )
                members_json.append(
                    {
                        "slot_num": m.slot_num,
                        "name_en": m.name_en,
                        "name_vn_cn": m.name_vn_cn,
                        "cn_name": cn_name,
                        "souls_en_vn": m.souls_en_vn,
                        "stats_246": m.stats_246,
                        "skill_lock": m.skill_lock,
                        "note": m.note,
                        "avatar_url": f"/local-assets/shikigami_avatars/{m.avatar_key}.png",
                        "is_green_mark": m.slot_num == t.green_mark_slot,
                    }
                )
            return {
                "team_id": t.team_id,
                "title": t.title,
                "score_badge": t.score_tag,
                "bvid": t.bvid,
                "video_url": t.source_url,
                "author": t.author,
                "lineup_code": t.lineup_code,
                "green_mark_slot": t.green_mark_slot,
                "speed_axis": t.speed_axis,
                "onmyoji_bondling": t.onmyoji_bondling,
                "buff_note": t.buff_note,
                "battle_steps": list(t.workflow_steps),
                "lineup_card_url": f"/local-assets/{t.effective_image_relpath.replace('assets/', '')}",
                "cover_url": f"/local-assets/encounter_covers/{t.bvid}.jpg",
                "members": members_json,
            }

        buffs_json = []
        if boss.is_ultra:
            for bs in boss.buff_steps:
                buffs_json.append(
                    {
                        "step_num": bs.step_index,
                        "buff_key": bs.buff_key,
                        "medallion_cn": bs.medallion_cn,
                        "name_vn": bs.name_vn,
                        "name_en": bs.name_en,
                        "mechanic_vn": bs.mechanic_summary,
                        "medallion_url": f"/local-assets/medallions/medallion_{bs.buff_key}.png",
                        "is_this_week": bool(cur_buff and cur_buff.buff_key == bs.buff_key),
                        "is_next_week": bool(nxt_buff and nxt_buff.buff_key == bs.buff_key),
                        "teams": [serialize_team(t, bs) for t in bs.teams],
                    }
                )
        encounter_bosses_json.append(
            {
                "day_index": getattr(boss, "weekday_index", b_idx),
                "day_short": boss.day_short,
                "day_full": boss.day_full,
                "boss_key": boss.boss_key,
                "name_en": boss.name_en,
                "name_vn_cn": boss.name_vn_cn,
                "is_ultra": boss.is_ultra,
                "is_today": boss.boss_key == today_boss.boss_key,
                "boss_icon_url": f"/local-assets/soul_icons/{boss.boss_key}.png",
                "this_week_buff_key": cur_buff.buff_key if cur_buff else None,
                "next_week_buff_key": nxt_buff.buff_key if nxt_buff else None,
                "buff_steps": buffs_json,
                "normal_teams": [serialize_team(t, None) for t in boss.normal_teams],
            }
        )

    # Xây dựng danh sách Thức Thần (UR / SP / SSR / SR / R)
    shikigami_list = []
    priority_skill_ids = []
    for hid_str, info in sorted(g37.items(), key=lambda kv: int(kv[0]), reverse=True):
        hid = int(hid_str)
        rarity_num = int(info.get("rarity") or 0)
        if rarity_num < 2 or int(info.get("material_type") or 0) != 0:
            continue
        rarity = RARITY_MAP.get(rarity_num, "SR")
        cn_name = str(info.get("name") or "").strip()
        if not cn_name or "呱" in cn_name:
            continue

        en_name, vn_name = HERO_CN_TO_EN_VN.get(cn_name, (cn_name, f"{rarity} {cn_name}"))
        en_name = en_name.strip()
        d_entry = draft_by_cn.get(cn_name)
        enc_uses = encounter_usage_by_cn.get(cn_name, [])

        # Gán Tier & Vai trò tổng hợp
        pve_tier = "T0" if len(enc_uses) >= 4 else ("T0.5" if len(enc_uses) >= 1 else ("T1" if rarity in ("UR", "SP", "SSR") and hid >= 520 else ""))
        pvp_tier = d_entry.tier if d_entry else ("T0" if hid >= 595 and rarity in ("UR", "SP", "SSR") else "")
        role_key = d_entry.role if d_entry else (
            "dps" if any(k in cn_name for k in ("天狗", "雪御前", "紧那罗", "天照", "阿修罗", "雪童子", "季", "平将门", "须佐"))
            else ("orb" if any(k in cn_name for k in ("辉夜", "追月", "千姬", "座敷", "思金"))
            else ("sustain" if any(k in cn_name for k in ("缘结", "食灵", "不见岳", "日和", "樱", "桃花", "匣"))
            else ("cc_speed" if any(k in cn_name for k in ("伊邪那美", "言灵", "孟婆", "阎魔", "面灵气", "神无月", "卑弥呼", "妖琴"))
            else "dps")))
        )

        best_souls = ""
        if enc_uses:
            best_souls = enc_uses[0]["souls"]
        elif d_entry and d_entry.best_souls_en:
            best_souls = d_entry.best_souls_en

        is_priority = bool(rarity in ("UR", "SP", "SSR") or enc_uses or d_entry)
        if is_priority and len(priority_skill_ids) < 96:
            priority_skill_ids.append(hid)

        shikigami_list.append(
            {
                "heroid": hid,
                "name_cn": cn_name,
                "name_en": en_name,
                "name_vn": vn_name,
                "rarity": rarity,
                "rarity_rank": rarity_num,
                "role": role_key,
                "role_vn": ROLE_LABELS_VN.get(role_key, "Đa Dụng / Chiến Thuật"),
                "pve_tier": pve_tier,
                "pvp_tier": pvp_tier,
                "is_meta_2026": bool(pve_tier in ("T0", "T0.5") or pvp_tier in ("T0+", "T0") or hid >= 590),
                "best_souls": best_souls,
                "why_strong_vn": (
                    d_entry.why_strong_vn
                    if (d_entry and d_entry.why_strong_vn)
                    else (
                        f"Trụ cột PvE Phùng Ma cuối 2026 — xuất hiện trong {len(enc_uses)} đội hình Top 1 Bilibili ({enc_uses[0]['boss_name']})."
                        if enc_uses
                        else ""
                    )
                ),
                "stat_note": d_entry.stat_check_note if d_entry else (enc_uses[0]["stats_246"] if enc_uses else ""),
                "avatar_url": f"/cdn-img/shishen/{hid}.png",
                "full_art_url": f"/cdn-img/hero/{hid}.png",
                "encounter_teams": enc_uses[:8],
            }
        )

    # Tải song song Bộ Kỹ Năng chính thức cho 96 Thức Thần Meta & UR/SP/SSR
    cache_path = os.path.join(DATA_DIR, "skills_cache.json")
    skills_cache = {}
    if os.path.isfile(cache_path):
        try:
            with open(cache_path, encoding="utf-8") as f:
                skills_cache = json.load(f)
        except Exception:
            skills_cache = {}

    to_fetch = [hid for hid in priority_skill_ids if str(hid) not in skills_cache]
    print(f"Fetching official NetEase skills for {len(to_fetch)} priority Shikigami...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        fut_map = {pool.submit(fetch_hero_skills_netease, hid): hid for hid in to_fetch}
        for fut in concurrent.futures.as_completed(fut_map):
            hid = fut_map[fut]
            res = fut.result()
            if res:
                skills_cache[str(hid)] = res

    # Re-translate cached skills & update icon_url to same-origin /cdn-img/skill/
    for hid_k, sk_arr in skills_cache.items():
        for sk in sk_arr:
            raw_ic = str(sk.get("icon_url", "")).rsplit("/", 1)[-1].replace(".png", "") or sk.get("skill_id", "")
            sk["icon_url"] = f"/cdn-img/skill/{raw_ic}.png"
            sk["summary_vn"] = translate_mechanic_cn_to_vn(sk.get("summary_cn") or "")
            sk["detail_vn"] = translate_mechanic_cn_to_vn(sk.get("detail_cn") or "")
            sk["upgrades_vn"] = [translate_mechanic_cn_to_vn(u) for u in (sk.get("upgrades_cn") or [])]
            for ex in sk.get("extra_skills") or []:
                ex["desc_vn"] = translate_mechanic_cn_to_vn(ex.get("desc_cn") or "")

    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(skills_cache, f, ensure_ascii=False, indent=2)
    print(f"Cached skills total: {len(skills_cache)} heroes.")

    for sh in shikigami_list:
        sh["skills"] = skills_cache.get(str(sh["heroid"]), [])

    # Xây dựng danh sách 78 Ngự Hồn chính thức
    BOSS_SOUL_IDS = {300050, 300051, 300052, 300053, 300054, 300077, 300091}
    souls_list = []
    for row in cbg.get("yuhun_list", []):
        sid = int(row[0])
        cn_s = str(row[1]).strip()
        pinyin_s = str(row[2]).strip()
        bonus2_cn = str(row[3] or "").strip()
        eff4_cn = str(row[4] or "").strip()
        en_s, vn_s, local_k = SOUL_CN_MAP.get(cn_s, (pinyin_s.title(), cn_s, ""))
        is_boss_soul = sid in BOSS_SOUL_IDS or not eff4_cn

        if is_boss_soul:
            cat = "boss"
            cat_vn = "Ngự Hồn Boss Phùng Ma (2 Món)"
        elif "攻击" in bonus2_cn:
            cat = "atk"
            cat_vn = "Tấn Công +15%"
        elif "暴击" in bonus2_cn:
            cat = "crit"
            cat_vn = "Chí Mạng +15%"
        elif "生命" in bonus2_cn:
            cat = "hp"
            cat_vn = "Máu +15%"
        elif "防御" in bonus2_cn:
            cat = "def"
            cat_vn = "Phòng Thủ +30%"
        elif "命中" in bonus2_cn:
            cat = "hit"
            cat_vn = "Chính Xác +15%"
        elif "抵抗" in bonus2_cn:
            cat = "res"
            cat_vn = "Kháng +15%"
        else:
            cat = "special"
            cat_vn = "Đặc Biệt / PVE Mới"

        local_icon_file = os.path.join(TOOL_DIR, "assets", "soul_icons", f"{local_k}.png") if local_k else ""
        icon_url = (
            f"/local-assets/soul_icons/{local_k}.png"
            if (local_k and os.path.isfile(local_icon_file))
            else f"/cdn-img/suit/{sid}.png"
        )
        souls_list.append(
            {
                "soul_id": sid,
                "name_cn": cn_s,
                "name_en": en_s.strip(),
                "name_vn": vn_s.strip(),
                "pinyin": pinyin_s,
                "category": cat,
                "category_vn": cat_vn,
                "is_boss_soul": is_boss_soul,
                "bonus_2pc_cn": bonus2_cn,
                "bonus_2pc_vn": translate_mechanic_cn_to_vn(bonus2_cn),
                "effect_4pc_cn": eff4_cn,
                "effect_4pc_vn": translate_mechanic_cn_to_vn(eff4_cn) if eff4_cn else translate_mechanic_cn_to_vn(bonus2_cn),
                "icon_url": icon_url,
            }
        )

    # Khế Linh (Bondlings) & Anh Kiệt (Champions)
    BONDLING_META = [
        ("100", "Tomb Guard", "Trấn Mộ Thú", "tomb_guard", "Chủ lực mọi Boss Phùng Ma (Shinkirou, Tsuchigumo, Odokuro, Geisha): Khi máu Âm Dương Sư/Anh Kiệt < 70%, tăng vĩnh viễn +30% ST Chí Mạng toàn đội. Ưu tiên Thuật Ấn: 3x Hợp Minh / 3x Sao."),
        ("105", "Soul Edge", "Thế Hồn", "soul_edge", "Trấn phái Ultra Namazu (Đội hình SP Kinnara + Izanami rút máu): Đỡ sát thương chí mạng cho đồng đội tối đa 3 lần và kích nổ +30% sát thương toàn đội trong 2 lượt."),
        ("106", "Lunar Lepus", "Nguyệt Ma Thỏ", "moon_rabbit", "Trấn phái Nightly Aramitama (Dạ Hoang Hồn 110M): Tiên cơ tăng +30 Tốc cho Anh Kiệt và kéo +20% thanh hành động cho đồng đội đầu hàng sau mỗi lượt."),
        ("101", "Azure Basan", "Hỏa Linh", "azure_basan", "Cấp +2 Quỷ Hỏa đầu trận và gây 3 đợt sát thương AOE sau lượt Âm Dương Sư — tối ưu đội hình tốc chiến thiếu lửa khai cuộc."),
        ("104", "Seductress", "Châm Nữ", "seductress", "Mỗi 5 đòn chí mạng của chủ lực công cao nhất sẽ kích hoạt thêm 1 đòn sát thương chuẩn theo Tấn Công Âm Dương Sư."),
        ("102", "Ibaraki Ball", "Tư Cầu", "ibaraki_ball", "Tăng 100% Chí mạng cho kỹ năng Âm Dương Sư/Anh Kiệt và bồi thêm sát thương đơn mục tiêu 150%."),
        ("107", "Foxfire", "Hồ Hỏa", "foxfire", "Tăng +30% Chính Xác; sau 2 lượt hành động triệu hồi Linh Hồ tấn công AOE 2 lần và cộng thêm +30% Chính Xác."),
        ("103", "Little Kuro", "Tiểu Hắc", "kuro", "Tăng +5% Vàng nhận trong Thám Hiểm và tự động hồi 12% Máu + 30% Thủ cho đồng đội thấp máu nhất."),
    ]
    qiling_raw = cbg.get("qiling_list", {})
    bondlings_list = []
    for qid, b_en, b_vn, b_key, b_usage in BONDLING_META:
        qr = qiling_raw.get(qid, {})
        bondlings_list.append(
            {
                "id": qid,
                "name_en": b_en,
                "name_vn": b_vn,
                "name_cn": qr.get("name", ""),
                "icon_url": f"/local-assets/bondling_icons/{b_key}.png",
                "desc_vn": translate_mechanic_cn_to_vn(qr.get("desc", "")),
                "remark_vn": translate_mechanic_cn_to_vn(qr.get("remark", "")),
                "meta_usage": b_usage,
            }
        )

    champions_list = [
        {
            "key": "fujiwara",
            "name_en": "Fujiwara no Michinaga",
            "name_vn": "Anh Kiệt: Fujiwara no Michinaga (Đằng Nguyên Đạo Trường)",
            "name_cn": "藤原道长",
            "spd": 142,
            "active_skills": "Elegant Chant Lv.5 (咏叹巧韵) + Moontune Resonance Lv.5 (琴月齐鸣)",
            "passive_skill": "Rhythm Mastery Lv.5-6 (诸律精通 — Tăng sát thương Âm Luật)",
            "critical_warning": "BẮT BUỘC THÁO BỊ ĐỘNG HỒI MÁU Harmonious Tuning (调率润心) trong các đội hình Izanami + SP Kinnara / Yuki Doji 1 máu để không đẩy HP vượt ngưỡng!",
            "best_bondlings": "Tomb Guard (Trấn Mộ Thú) • Soul Edge (Thế Hồn) • Lunar Lepus (Nguyệt Ma Thỏ)",
        },
        {
            "key": "yorimitsu",
            "name_en": "Minamoto no Yorimitsu",
            "name_vn": "Anh Kiệt: Minamoto no Yorimitsu (Nguyên Lại Quang)",
            "name_cn": "源赖光",
            "spd": 142,
            "active_skills": "heaven's Might (天剑) + Bloodlust / Blade Storm (血之契 / 鬼神之策)",
            "passive_skill": "peerless General (无双 — Cường hóa Bộc Thương chủ lực)",
            "critical_warning": "Tối ưu cho các bài tốc chiến săn Boss ngày / Ngự Hồn / Phá Kết Giới cần kéo lượt & buff sát thương nổ nhanh.",
            "best_bondlings": "Ibaraki Ball (Tư Cầu) • Tomb Guard (Trấn Mộ Thú)",
        },
        {
            "key": "seimei",
            "name_en": "Abe no Seimei",
            "name_vn": "Âm Dương Sư: Abe no Seimei (Tình Minh)",
            "name_cn": "安倍晴明",
            "spd": 128,
            "active_skills": "Spell: Star (言灵·星 +30% DMG) + Spell: Bind (言灵·缚 +40% DMG đơn mục tiêu) / Shield (守)",
            "passive_skill": "Divine Dragon (雷帝召来)",
            "critical_warning": "Trấn phái Ghostly Songstress 200M+ (SPD 128 đi ngay sau Ushi no Toki 131 để dán Trói -> Sao lên Rối Rơm).",
            "best_bondlings": "Tomb Guard (Trấn Mộ Thú — 3x Thuật Ấn Sao)",
        },
    ]

    # Draft Duel Tier List
    draft_list = [
        {
            "key": d.key,
            "name_en": d.name_en,
            "name_vn": d.name_vn,
            "name_cn": d.name_cn,
            "rarity": d.rarity,
            "tier": d.tier,
            "role": d.role,
            "role_vn": ROLE_LABELS_VN.get(d.role, d.role),
            "base_score": d.base_score,
            "ai_iq": d.ai_iq,
            "orb_cost": d.orb_cost,
            "min_crit": d.min_crit,
            "min_spd": d.min_spd,
            "min_eff_hit": d.min_eff_hit,
            "auto_ai_hazard": d.auto_ai_hazard,
            "best_souls_en": d.best_souls_en,
            "stat_check_note": d.stat_check_note,
            "why_strong_vn": d.why_strong_vn,
        }
        for d in DRAFT_DUEL_SHIKIGAMI_DB
    ]

    # Demon Duel 9 Official Six Realms Lineups
    demon_lineups = []
    for skey, st in DEMON_DUEL_STRATEGIES.items():
        if skey == "auto_lineup":
            continue
        roster_cards = []
        for uk in st.roster_units:
            sp = SHIKIGAMI_CATALOG.get(uk)
            if sp:
                roster_cards.append(
                    {
                        "key": sp.key,
                        "name_en": sp.display_en,
                        "cost": sp.cost,
                        "row": sp.row,
                        "row_vn": "Hàng Trước (Tank/Đấu Sĩ)" if sp.row == "front" else "Hàng Sau (Chủ Lực/Hỗ Trợ)",
                        "role": sp.role,
                        "bonds": list(sp.bonds),
                        "best_souls": list(sp.best_souls[:4]),
                        "is_core": uk in st.core_shikigami,
                    }
                )
        demon_lineups.append(
            {
                "key": st.key,
                "preset_title_en": st.preset_title_en,
                "label_vn": st.label_vn,
                "short_vn": st.short_vn,
                "bond_weights": st.bond_weights,
                "amulet_keywords": list(st.amulet_keywords),
                "early_holders": list(st.early_holders),
                "units": roster_cards,
            }
        )

    # PvP Ranked Duel (Rank 3000 -> Celebrity 8★) Meta Comps
    pvp_archetypes = [
        {
            "id": "pvp_auto_surf_2026",
            "title": "Đội Hình Auto Leo Rank 3000 -> Danh Sĩ 8★ (Tốc Chiến Công Thủ Toàn Diện)",
            "tier_badge": "T0 AUTO • WINRATE ~68%",
            "playstyle": "Full Auto (Tự bật Auto + x2 khi vào trận) — Ổn định nhất từ Tier 6 lên Danh Sĩ 8 Sao",
            "video_bvid": "BV1k3S4zWEY5",
            "video_url": "https://www.bilibili.com/video/BV1k3S4zWEY5/",
            "onmyoji": "Seimei (Shield + Star) /的神乐 Kagura (Storm)",
            "units": [
                {"name_en": "Kuzunoha", "name_vn": "SSR Cát Diệp", "souls": "Fortune Cat / Soultaker (Chiêu Tài / Luân Nhập Đạo)", "stats": "SPD / ATK% / CRIT DMG (SPD > 210)"},
                {"name_en": "Senhime Resurgent", "name_vn": "SP Kình Tịch Thiên Cơ", "souls": "Azure Basan / Sea Sprite (Hỏa Linh / Bạng Tinh)", "stats": "SPD / HP% / CRIT (Khiên dày + Cấp lửa)"},
                {"name_en": "Taira no Masakado", "name_vn": "SSR Bình Tướng Môn", "souls": "Shadow / Sea Moon (Phá Thế / Hải Nguyệt)", "stats": "SPD-ATK% / ATK% / CRIT DMG"},
                {"name_en": "Kotodama", "name_vn": "SSR Ngôn Linh", "souls": "魅妖 Temptress / Dawn Fairy (Mị Yêu / Nhật Nữ)", "stats": "SPD / EFF HIT / HP% (Khóa lửa & rối loạn đối phương)"},
                {"name_en": "Zen Ungaikyo", "name_vn": "SP Thiền Tâm Vân Ngoại Kính", "souls": "Fortune Cat / Merrow (Chiêu Tài / Cộng Tiềm)", "stats": "SPD / DEF% / HP% (Tốc 1 giải khống + kéo tốc)"},
            ],
            "notes": "Cát Diệp cấp Hợp Thủ bảo kê toàn đội chống bị sốc sát thương lượt 1, SP Thiên Cơ duy trì Khiên + Quỷ Hỏa, Bình Tướng Môn & Ngôn Linh ép sân hoàn toàn ở chế độ Auto.",
        },
        {
            "id": "pvp_shiranui_normal_2026",
            "title": "Đội Hình Ly-Thôn-Cát Đa Động Phổ Công (Counter Tốc Cao / Diệt Tướng Tốc 1)",
            "tier_badge": "T0 COUNTER • DANH SĨ",
            "playstyle": "Thủ phản công 0 tốn Quỷ Hỏa — Khắc chế cứng đội hình cướp tốc một lượt",
            "video_bvid": "BV1iUhJ6FEP9",
            "video_url": "https://www.bilibili.com/video/BV1iUhJ6FEP9/",
            "onmyoji": "Minamoto no Yorimitsu / Seimei",
            "units": [
                {"name_en": "Shiranui", "name_vn": "SSR Bất Tri Hỏa", "souls": "Jizo Statue / Sea Sprite (Địa Tạng / Bạng Tinh)", "stats": "HP% / HP% / CRIT (2 mạng + Kết giới đánh thường x2)"},
                {"name_en": "Demoniac Shuten Doji", "name_vn": "SP Quỷ Vương Tửu Thôn", "souls": "Fortune Cat / Merrow (Chiêu Tài / Cộng Tiềm)", "stats": "SPD / ATK%-HP% / HP% (Miễn ngủ + Đẩy lùi thanh hành động)"},
                {"name_en": "Kuzunoha", "name_vn": "SSR Cát Diệp", "souls": "Kyokotsu / Scarlet (Cuồng Cốt / Tranh)", "stats": "SPD / ATK% / CRIT DMG"},
                {"name_en": "Dreamweaver Magatsuhi", "name_vn": "SP Lung Mộng Họa Tân Thần", "souls": "Sea Sprite / Soul Edge (Bạng Tinh / Thế Hồn)", "stats": "SPD / HP% / HP% (Khiên hộ mệnh toàn đội)"},
                {"name_en": "Divine Prophet Susabi", "name_vn": "SP Thần Khải Hoang", "souls": "Shanghunniao / Shadow (Thương Hồn Điểu / Phá Thế)", "stats": "ATK% / ATK% / CRIT DMG (Nổ thiên thạch phạt đa động)"},
            ],
            "notes": "Không phụ thuộc Quỷ Hỏa nên miễn nhiễm bài khóa lửa của Kotodama; đối thủ càng chạy nhiều lượt thì SP Hoang nổ tinh tú càng rát.",
        },
        {
            "id": "pvp_amaterasu_cleave_2026",
            "title": "Đội Hình Tốc 1 Song Kéo Thiên Chiếu + Bình Tướng Môn (Sốc Sát Thương 15 Giây)",
            "tier_badge": "T0.5 FARM NHANH",
            "playstyle": "Cướp Tốc 1 -> Kéo đôi -> Thiên Chiếu sao chép sát thương dọn bàn trong 1 lượt",
            "video_bvid": "BV1k3S4zWEY5",
            "video_url": "https://www.bilibili.com/video/BV1k3S4zWEY5/",
            "onmyoji": "Kagura (Chuyển lượt Storm)",
            "units": [
                {"name_en": "Void Menreiki", "name_vn": "SP Không Tướng Diện Linh Khí", "souls": "Broken Max SPD (Tán kiện Tốc tối đa)", "stats": "SPD (+158~161) / X / X (Tốc 1 mở giao tranh)"},
                {"name_en": "Kamaitachi / Kannazuki", "name_vn": "SR Liêm Dứu / SSR Thần Vô Nguyệt", "souls": "Azure Basan (Hỏa Linh Tốc 2)", "stats": "SPD / X / X (Kéo nhịp 2 + cấp 3 lửa)"},
                {"name_en": "Inaba Kaguya", "name_vn": "SP Nhân Phiên Huy Dạ Cơ", "souls": "Sea Sprite Max CDMG (Bạng Tinh full STCM)", "stats": "SPD / HP% / CRIT DMG (Cấp Nguyện Lực +70% STCM)"},
                {"name_en": "Amaterasu", "name_vn": "SSR Thiên Chiếu", "souls": "Sea Moon / Shadow + Songstress (Hải Nguyệt / Phá Thế)", "stats": "ATK% / ATK% / CRIT DMG (ATK cao nhất đội)"},
                {"name_en": "Taira no Masakado", "name_vn": "SSR Bình Tướng Môn", "souls": "Watcher / Kyokotsu (Tâm Nhãn / Cuồng Cốt)", "stats": "ATK% / ATK% / CRIT DMG (Dọn sạch tàn cuộc)"},
            ],
            "notes": "Cực kỳ hiệu quả để cày nhanh 20 trận tuần hoặc leo thần tốc lên 2700-3000 điểm khi có bộ Tán kiện Tốc 1 đủ nhanh.",
        },
    ]

    hub_db = {
        "meta_version": "2026.12.31 — Onmyoji Global & CN Meta Archive",
        "stats_summary": {
            "shikigami_count": len(shikigami_list),
            "cached_skill_heroes": len(skills_cache),
            "souls_count": len(souls_list),
            "encounter_bosses": len(encounter_bosses_json),
            "encounter_distinct_videos": 31,
            "draft_duel_entries": len(draft_list),
            "demon_duel_lineups": len(demon_lineups),
        },
        "schedules": {
            "duel_tier1_celeb_vn": "19:00 tối -> 11:59 trưa hôm sau (07:00 – 23:59 EST • Mở cả 7 ngày)",
            "duel_grand_celeb_vn": "00:00 – 02:00 & 07:00 – 09:00 sáng VN (12:00–14:00 & 19:00–21:00 EST)",
            "draft_duel_weekday_vn": "Thứ 2 – Thứ 6: 06:00 sáng -> 11:59 trưa VN (18:00 – 23:59 EST)",
            "draft_duel_weekend_vn": "Thứ 7 – Chủ Nhật: 21:00 tối -> 11:59 trưa hôm sau VN (09:00 – 23:59 EST)",
            "encounter_vn": "Mỗi ngày mở từ 05:00 sáng VN (17:00 EST) — Xoay vòng 7 Boss từ Thứ 2 đến Chủ Nhật",
            "demon_duel_vn": "Mở xuyên suốt 24/7 (Giới hạn thưởng tuần: 600/600 Xu Chồn • Reset 12:00 trưa Thứ 2 VN)",
        },
        "encounter_bosses": encounter_bosses_json,
        "shikigami": shikigami_list,
        "souls": souls_list,
        "bondlings": bondlings_list,
        "champions": champions_list,
        "draft_duel": draft_list,
        "demon_duel_lineups": demon_lineups,
        "pvp_archetypes": pvp_archetypes,
    }

    out_file = os.path.join(DATA_DIR, "hub_database.json")
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(hub_db, f, ensure_ascii=False, indent=2)
    print(f"BUILT hub_database.json ({os.path.getsize(out_file) // 1024} KB):", hub_db["stats_summary"])


if __name__ == "__main__":
    main()
