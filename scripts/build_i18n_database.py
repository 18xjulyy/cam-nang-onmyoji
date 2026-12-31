# -*- coding: utf-8 -*-
"""
Trình biên dịch Cơ Sở Dữ Liệu Đơn Ngữ Tuyệt Đối (100% Pure VI / Pure EN / Pure ZH)
cho Website Onmyoji Archive 2026:
- Chọn VI: 100% Tiếng Việt tự nhiên (0 ký tự chữ Hán, 0 chú thích Tiếng Anh thừa).
- Chọn EN: 100% Tiếng Anh bản Global (0 ký tự chữ Hán, 0 chữ Tiếng Việt).
- Chọn ZH: 100% Tiếng Trung giản thể (0 chữ Tiếng Việt / Tiếng Anh thừa).
"""

import concurrent.futures
import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request

TOOL_DIR = r"C:\Users\Admin\Desktop\Onmyoji-MuMu-Tool"
SCRATCH_BRAIN = r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch"
WEB_ROOT = r"C:\Users\Admin\.gemini\antigravity\scratch\onmyoji-meta-hub"
DATA_DIR = os.path.join(WEB_ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)

sys.path.insert(0, TOOL_DIR)

from core.encounter_catalog import (
    SEVEN_DAY_ENCOUNTER_BOSSES,
    get_scheduled_ultra_buff_step,
    get_today_encounter_boss,
)
from core.draft_duel_catalog import DRAFT_DUEL_SHIKIGAMI_DB
from core.demon_duel_catalog import DEMON_DUEL_STRATEGIES, SHIKIGAMI_CATALOG
from curated_souls_bondlings import CURATED_BONDLING_EFFECTS, CURATED_SOUL_EFFECTS, SOUL_2PC_EXACT
from awakening_and_bonds import (
    build_awakening_info,
    build_hero_bonds_system,
    build_merged_awake_skills,
    collect_awake_zh_strings,
)
from cg_story_catalog import build_cg_archive_i18n

RARITY_MAP = {6: "UR", 5: "SP", 4: "SSR", 3: "SR", 2: "R", 1: "N"}
CJK_RE = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")
VI_DIACRITIC_RE = re.compile(r"[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴĐ]")

# ==============================================================================
# 1. BẢNG TÊN THUẦN ĐƠN NGỮ (EN, VI) CHO TOÀN BỘ 222 THỨC THẦN (KHÔNG KÈM TIỀN TỐ SSR/SP LẶP)
# ==============================================================================
HERO_NAMES_EN_VI = {
    "大天狗·高天铁羽": ("Takamagahara Ootengu", "Đại Thiên Cẩu Cao Thiên Thiết Vũ"),
    "入内雀": ("Nyunai-suzume", "Nhập Nội Tước"),
    "食梦貘": ("Yumekui", "Thực Mộng Mô"),
    "鬼女红叶": ("Momiji", "Quỷ Nữ Hồng Diệp"),
    "妖刀姬·绯夜猎刃": ("Scarlet Nocturne Yoto Hime", "Yêu Đao Cơ Phi Dạ Liệp Nhận"),
    "雪御前": ("Yuki Gozen", "Tuyết Ngự Tiền"),
    "笼梦祸津神": ("Dreamweaver Magatsuhi", "Lung Mộng Họa Tân Thần"),
    "刻世命": ("Keshiming", "Khắc Thế Mệnh"),
    "咲耶": ("Sakuya", "Tiếu Gia"),
    "石长姬": ("Iwanaga-hime", "Thạch Trường Cơ"),
    "百羽凤凰火": ("Plumed Hououka", "Bách Vũ Phượng Hoàng Hỏa"),
    "不相狐禅": ("Inari Fox Zen", "Bất Tương Hồ Thiền"),
    "毗沙门天": ("Bishamonten", "Tỳ Sa Môn Thiên"),
    "天火命铃彦姬": ("Ignis Suzuhikohime", "Thiên Hỏa Mệnh Linh Ngạn Cơ"),
    "思金神": ("Omoikane", "Tư Kim Thần"),
    "市加美": ("Ichikami", "Thị Gia Mỹ"),
    "蚀月吸血姬": ("Eclipse Vampira", "Thực Nguyệt Hấp Huyết Cơ"),
    "灼华桃花妖": ("Blossoming Momo", "Chước Hoa Đào Hoa Yêu"),
    "葛叶": ("Kuzunoha", "Cát Diệp"),
    "神无月": ("Kannazuki", "Thần Vô Nguyệt"),
    "梦山白藏主": ("Hakuzosu Unbound", "Mộng Sơn Bạch Tạng Chủ"),
    "梦引蝴蝶精": ("Dreamguide Butterfly", "Mộng Dẫn Hồ Điệp Tinh"),
    "平将门": ("Taira no Masakado", "Bình Tướng Môn"),
    "妙主九命猫": ("Mystic Kyuumei Neko", "Diệu Chủ Cửu Mệnh Miêu"),
    "云间不见岳": ("Cloudpeak Fukengaku", "Vân Gian Bất Kiến Nhạc"),
    "荒骷髅": ("Odokuro", "Hoang Khô Lâu"),
    "时曜泷夜叉姬": ("Chronos Takiyashahime", "Thời Diệu Lung Dạ Xoa Cơ"),
    "卑弥呼": ("Himiko", "Ti Di Hô"),
    "歌留多": ("Karuta", "Ca Lưu Đa"),
    "晴思日和坊": ("Sunlit Hiyoribo", "Tình Tư Nhật Hòa Phường"),
    "瑶音紧那罗": ("Melodic Kinnara", "Dao Âm Khẩn Na La"),
    "神酿星熊童子": ("Brewmaster Hoshiguma", "Thần Nhưỡng Tinh Hùng Đồng Tử"),
    "鬼金羊": ("Kijinyang", "Quỷ Kim Dương"),
    "封阳君": ("Fengyang", "Phong Dương Quân"),
    "心友犬神": ("Bosombuddy Inugami", "Tâm Hữu Khuyển Thần"),
    "龙珏": ("Loongjue", "Long Giác"),
    "遥念烟烟罗": ("Nostalgic Enenra", "Dao Niệm Yên Yên La"),
    "湍津姬": ("Tagitsuhime", "Thoản Tân Cơ"),
    "祸津神": ("Magatsuhi", "Họa Tân Thần"),
    "猫川": ("Nekogawa", "Miêu Xuyên"),
    "龙吟铃鹿御前": ("Dragonchant Suzuka Gozen", "Long Ngâm Linh Lộc Ngự Tiền"),
    "晨晖惠比寿": ("Dawnlight Ebisu", "Thần Huy Huệ Bỉ Thọ"),
    "福悦座敷童子": ("Fortunegiver Zashiki", "Phúc Duyệt Tọa Phu Đồng Tử"),
    "鲸汐千姬": ("Senhime Resurgent", "Kình Tịch Thiên Cơ"),
    "泷": ("Taki", "Lung"),
    "本真三尾狐": ("Trueself Mio", "Bản Chân Tam Vĩ Hồ"),
    "盗人神": ("Nusubitogami", "Đạo Nhân Thần"),
    "伊邪那美": ("Izanami", "Y Tà Na Mỹ"),
    "天照": ("Amaterasu", "Thiên Chiếu"),
    "渺念萤草": ("Wistful Kusa", "Miểu Niệm Huỳnh Thảo"),
    "纺愿缘结神": ("Bondweaver Enmusubi", "Phường Nguyện Duyên Kết Thần"),
    "慧明灯": ("Emyoto", "Tuệ Minh Đăng"),
    "寻森小鹿男": ("Greenwarden Shishio", "Tầm Sâm Tiểu Lộc Nam"),
    "孔雀明王": ("Kujaku-Myoo", "Khổng Tước Minh Vương"),
    "言灵": ("Kotodama", "Ngôn Linh"),
    "天逆每": ("Amanozako", "Thiên Nghịch Mỗi"),
    "修罗鬼童丸": ("Asura Kidomaru", "Tu La Quỷ Đồng Hoàn"),
    "流光追月神": ("Luminary Oitsuki", "Lưu Quang Truy Nguyệt Thần"),
    "月读": ("Tsukuyomi", "Nguyệt Độc"),
    "禅心云外镜": ("Zen Ungaikyo", "Thiền Tâm Vân Ngoại Kính"),
    "季": ("Shiki", "Quý"),
    "寻香行": ("Jinkougyou", "Tầm Hương Hành"),
    "神启荒": ("Divine Prophet Susabi", "Thần Khải Hoang"),
    "须佐之男": ("Susanoo", "Tu Tá Chi Nam"),
    "心狩鬼女红叶": ("Heartseeker Momiji", "Tâm Thú Quỷ Nữ Hồng Diệp"),
    "大夜摩天阎魔": ("Yamalord Enma", "Đại Dạ Ma Thiên Diêm Ma"),
    "粉婆婆": ("Konababa", "Phấn Bà Bà"),
    "神堕八岐大蛇": ("Fallen God Orochi", "Thần Đọa Bát Kỳ Đại Xà"),
    "灵海蝶": ("Reikaicho", "Linh Hải Điệp"),
    "不见岳": ("Fukengaku", "Bất Kiến Nhạc"),
    "迦楼罗": ("Garuda", "Ca Lâu La"),
    "梦寻山兔": ("Dreaming Yamausagi", "Mộng Tầm Sơn Thố"),
    "铃彦姬": ("Suzuhikohime", "Linh Ngạn Cơ"),
    "影鳄": ("Kagewani", "Ảnh Ngạc"),
    "因幡辉夜姬": ("Inaba Kaguya", "Nhân Phiên Huy Dạ Cơ"),
    "川猿": ("Kawazaru", "Xuyên Viên"),
    "饭笥": ("Mishige", "Phạn Tư"),
    "食灵": ("Shokurei", "Thực Linh"),
    "饴细工": ("Amezaiku", "Di Tế Công"),
    "绘世花鸟卷": ("Virtuoso Hana", "Hội Thế Hoa Điểu Quyển"),
    "空相面灵气": ("Void Menreiki", "Không Tướng Diện Linh Khí"),
    "阿修罗": ("Asura", "A Tu La"),
    "帝释天": ("Taishakuten", "Đế Thích Thiên"),
    "垢尝": ("Akaname", "Cấu Thường"),
    "蝉冰雪女": ("Frosty Yuki Onna", "Thiền Băng Tuyết Nữ"),
    "夜溟彼岸花": ("Nightveil Higanbana", "Dạ Minh Bỉ Ngạn Hoa"),
    "初翎山风": ("Fledgling Yamakaze", "Sơ Linh Sơn Phong"),
    "千姬": ("Senhime", "Thiên Cơ"),
    "麓铭大岳丸": ("Warden Otakemaru", "Lộc Minh Đại Nhạc Hoàn"),
    "待宵姑获鸟": ("Nightwing Ubume", "Đãi Tiêu Cô Hoạch Điểu"),
    "紧那罗": ("Kinnara", "Khẩn Na La"),
    "缚骨清姬": ("Bonebound Kiyohime", "Phược Cốt Thanh Cơ"),
    "铃鹿御前": ("Suzuka Gozen", "Linh Lộc Ngự Tiền"),
    "风狸": ("Furi", "Phong Li"),
    "浮世青行灯": ("Worldly Aoandon", "Phù Thế Thanh Hành Đăng"),
    "缘结神": ("Enmusubi", "Duyên Kết Thần"),
    "聆海金鱼姬": ("Seawatch Kingyo", "Linh Hải Kim Ngư Cơ"),
    "鬼童丸": ("Kidomaru", "Quỷ Đồng Hoàn"),
    "云外镜": ("Ungaikyo", "Vân Ngoại Kính"),
    "天剑韧心鬼切": ("Reforged Onikiri", "Thiên Kiếm Quỷ Thiết"),
    "星熊童子": ("Hoshiguma Doji", "Tinh Hùng Đồng Tử"),
    "鬼王酒吞童子": ("Demoniac Shuten Doji", "Quỷ Vương Tửu Thôn Đồng Tử"),
    "纸舞": ("Kami Mai", "Chỉ Vũ"),
    "泷夜叉姬": ("Takiyashahime", "Lung Dạ Xoa Cơ"),
    "烬天玉藻前": ("Blazing Tamamonomae", "Tẫn Thiên Ngọc Tảo Tiền"),
    "蟹姬": ("Kanihime", "Giải Cơ"),
    "骁浪荒川之主": ("Valiant Lord Arakawa", "Kiêu Lãng Hoang Xuyên"),
    "大岳丸": ("Otakemaru", "Đại Nhạc Hoàn"),
    "久次良": ("Kujira", "Cửu Thứ Lương"),
    "御怨般若": ("Vengeful Hannya", "Ngự Oán Bát Nhã"),
    "海忍": ("Kainin", "Hải Nhẫn"),
    "不知火": ("Shiranui", "Bất Tri Hỏa"),
    "赤影妖刀姬": ("Crimson Yoto Hime", "Xích Ảnh Yêu Đao Cơ"),
    "苍风一目连": ("Azurestorm Ichimokuren", "Thương Phong Nhất Mục Liên"),
    "稻荷神御馔津": ("Divine Miketsu", "Đạo Hà Thần Ngự Soạn Tân"),
    "化鲸": ("Bake-kujira", "Hóa Kình"),
    "八岐大蛇": ("Orochi", "Bát Kỳ Đại Xà"),
    "天井下": ("Tenjokudari", "Thiên Tỉnh Hạ"),
    "入殓师": ("Okuribito", "Nhập Liễm Sư"),
    "一反木绵": ("Ittan-momen", "Nhất Phản Mộc Miên"),
    "炼狱茨木童子": ("Inferno Ibaraki Doji", "Luyện Ngục Tỳ Mộc Đồng Tử"),
    "於菊虫": ("Okikumushi", "Ư Cúc Trùng"),
    "人面树": ("Jinmenju", "Nhân Diện Thụ"),
    "少羽大天狗": ("Jr. Ootengu", "Thiếu Vũ Đại Thiên Cẩu"),
    "白藏主": ("Hakuzosu", "Bạch Tạng Chủ"),
    "鬼切": ("Onikiri", "Quỷ Thiết"),
    "面灵气": ("Menreiki", "Diện Linh Khí"),
    "猫掌柜": ("Nekomataya", "Miêu Chưởng Quỹ"),
    "虫师": ("Mushishi", "Trùng Sư"),
    "小袖之手": ("Kosode no Te", "Tiểu Tụ Chi Thủ"),
    "山风": ("Yamakaze", "Sơn Phong"),
    "薰": ("Kaoru", "Huân"),
    "弈": ("Yi", "Dịch"),
    "御馔津": ("Miketsu", "Ngự Soạn Tân"),
    "日和坊": ("Hiyoribo", "Nhật Hòa Phường"),
    "追月神": ("Oitsuki", "Truy Nguyệt Thần"),
    "数珠": ("Juzu", "Sổ Châu"),
    "玉藻前": ("Tamamonomae", "Ngọc Tảo Tiền"),
    "百目鬼": ("Dodomeki", "Bách Mục Quỷ"),
    "雪童子": ("Yuki Doji", "Tuyết Đồng Tử"),
    "书翁": ("Bukkuman", "Thư Ông"),
    "兔丸": ("Usagi", "Thố Hoàn"),
    "小松丸": ("Komatsumaru", "Tiểu Tùng Hoàn"),
    "彼岸花": ("Higanbana", "Bỉ Ngạn Hoa"),
    "匣中少女": ("Hako Shoujo", "Hạp Trung Thiếu Nữ"),
    "鸩": ("Chin", "Chậm"),
    "以津真天": ("Itsumade", "Dĩ Tân Chân Thiên"),
    "荒": ("Susabi", "Hoang"),
    "金鱼姬": ("Kingyo", "Kim Ngư Cơ"),
    "万年竹": ("Mannendake", "Vạn Niên Trúc"),
    "辉夜姬": ("Kaguya", "Huy Dạ Cơ"),
    "烟烟罗": ("Enenra", "Yên Yên La"),
    "黑童子": ("Kuro", "Hắc Đồng Tử"),
    "白童子": ("Shiro", "Bạch Đồng Tử"),
    "花鸟卷": ("Hana", "Hoa Điểu Quyển"),
    "夜叉": ("Yasha", "Dạ Xoa"),
    "青坊主": ("Aobozu", "Thanh Phường Chủ"),
    "古笼火": ("Koroka", "Cổ Lung Hỏa"),
    "一目连": ("Ichimokuren", "Nhất Mục Liên"),
    "般若": ("Hannya", "Bát Nhã"),
    "络新妇": ("Jorogumo", "Lạc Tân Phụ"),
    "樱花妖": ("Sakura", "Anh Hoa Yêu"),
    "妖刀姬": ("Yoto Hime", "Yêu Đao Cơ"),
    "青行灯": ("Aoandon", "Thanh Hành Đăng"),
    "茨木童子": ("Ibaraki Doji", "Tỳ Mộc Đồng Tử"),
    "小鹿男": ("Shishio", "Tiểu Lộc Nam"),
    "两面佛": ("Ryomen", "Lưỡng Diện Phật"),
    "阎魔": ("Enma", "Diêm Ma"),
    "荒川之主": ("Lord Arakawa", "Hoang Xuyên Chi Chủ"),
    "白狼": ("Hakuro", "Bạch Lang"),
    "二口女": ("Futakuchi", "Nhị Khẩu Nữ"),
    "姑获鸟": ("Ubume", "Cô Hoạch Điểu"),
    "妖狐": ("Youko", "Yêu Hồ"),
    "妖琴师": ("Maestro", "Yêu Cầm Sư"),
    "青蛙瓷器": ("Jikikaeru", "Thanh Oa Từ Khí"),
    "觉": ("Satori", "Giác"),
    "海坊主": ("Umibozu", "Hải Phường Chủ"),
    "首无": ("Kubinashi", "Thủ Vô"),
    "山童": ("Yamawaro", "Sơn Đồng"),
    "傀儡师": ("Kairaishi", "Khôi Lỗi Sư"),
    "蝴蝶精": ("Butterfly Spirit", "Hồ Điệp Tinh"),
    "萤草": ("Kusa", "Huỳnh Thảo"),
    "椒图": ("Shouzu", "Tiêu Đồ"),
    "铁鼠": ("Tesso", "Thiết Thử"),
    "山兔": ("Yamausagi", "Sơn Thố"),
    "管狐": ("Kanko", "Quản Hồ"),
    "丑时之女": ("Ushi no Toki", "Sửu Thời Chi Nữ"),
    "独眼小僧": ("Hitotsume", "Độc Nhãn Tiểu Tăng"),
    "跳跳哥哥": ("Kyonshi Ani", "Khiêu Khiêu Ca Ca"),
    "判官": ("Hangan", "Phán Quan"),
    "凤凰火": ("Hououka", "Phượng Hoàng Hỏa"),
    "吸血姬": ("Vampira", "Hấp Huyết Cơ"),
    "清姬": ("Kiyohime", "Thanh Cơ"),
    "镰鼬": ("Kamaitachi", "Liêm Dứu"),
    "兵俑": ("Samurai X", "Binh Dũng"),
    "跳跳妹妹": ("Kyonshi Imoto", "Khiêu Khiêu Muội Muội"),
    "跳跳弟弟": ("Kyonshi Ototo", "Khiêu Khiêu Đệ Đệ"),
    "雨女": ("Ame Onna", "Vũ Nữ"),
    "骨女": ("Hone Onna", "Cốt Nữ"),
    "武士之灵": ("Warrior Soul", "Vũ Sĩ Chi Linh"),
    "食发鬼": ("Kamikui", "Thực Phát Quỷ"),
    "犬神": ("Inugami", "Khuyển Thần"),
    "酒吞童子": ("Shuten Doji", "Tửu Thôn Đồng Tử"),
    "鸦天狗": ("Karasu Tengu", "Nha Thiên Cẩu"),
    "大天狗": ("Ootengu", "Đại Thiên Cẩu"),
    "巫蛊师": ("Kodokushi", "Vu Cổ Sư"),
    "孟婆": ("Meng Po", "Mạnh Bà"),
    "饿鬼": ("Gaki", "Ngạ Quỷ"),
    "童女": ("Doujo", "Đồng Nữ"),
    "童男": ("Douna", "Đồng Nam"),
    "鬼使黑": ("Kuro Mujou", "Quỷ Sử Hắc"),
    "鬼使白": ("Shiro Mujou", "Quỷ Sử Bạch"),
    "河童": ("Kappa", "Hà Đồng"),
    "狸猫": ("Tanuki", "Li Miêu"),
    "九命猫": ("Kyuumei Neko", "Cửu Mệnh Miêu"),
    "鲤鱼精": ("Koi", "Lý Ngư Tinh"),
    "座敷童子": ("Zashiki", "Tọa Phu Đồng Tử"),
    "三尾狐": ("Mio", "Tam Vĩ Hồ"),
    "雪女": ("Yuki Onna", "Tuyết Nữ"),
    "桃花妖": ("Momo", "Đào Hoa Yêu"),
    "蝎女": ("Sasori", "Yết Nữ"),
    "惠比寿": ("Ebisu", "Huệ Bỉ Thọ"),
    # 29 Thức Thần Liên Động / Giới Hạn (Collab & Crossover Shikigami)
    "雪兔&月": ("Yukito & Yue", "Yukito & Yue"),
    "知世&小可": ("Tomoyo & Kero", "Tomoyo & Kero"),
    "言和": ("Yanhe", "Ngôn Hòa"),
    "洛天依": ("Luo Tianyi", "Lạc Thiên Y"),
    "李小狼": ("Syaoran Li", "Syaoran Li"),
    "木之本樱": ("Sakura Kinomoto", "Sakura Kinomoto"),
    "巡音流歌": ("Megurine Luka", "Megurine Luka"),
    "夏目&猫老师": ("Natsume & Nyanko-sensei", "Natsume & Madara"),
    "申屠子夜": ("Shentu Ziye", "Thân Đồ Tử Dạ"),
    "镜音铃·连": ("Kagamine Rin & Len", "Kagamine Rin & Len"),
    "初音未来": ("Hatsune Miku", "Hatsune Miku"),
    "闻人翊悬": ("Wenren Yixuan", "Văn Nhân Dực Huyền"),
    "神乐&定春": ("Kagura & Sadaharu", "Kagura & Sadaharu"),
    "坂田银时": ("Gintoki Sakata", "Gintoki Sakata"),
    "嘴平伊之助": ("Inosuke Hashibira", "Inosuke Hashibira"),
    "我妻善逸": ("Zenitsu Agatsuma", "Zenitsu Agatsuma"),
    "夜刀神": ("Yato no Kami", "Dạ Đao Thần"),
    "灶门祢豆子": ("Nezuko Kamado", "Nezuko Kamado"),
    "灶门炭治郎": ("Tanjiro Kamado", "Tanjiro Kamado"),
    "黑崎一护": ("Ichigo Kurosaki", "Ichigo Kurosaki"),
    "朽木露琪亚": ("Rukia Kuchiki", "Rukia Kuchiki"),
    "桔梗": ("Kikyo", "Kikyo"),
    "杀生丸": ("Sesshomaru", "Sát Sinh Hoàn"),
    "犬夜叉": ("Inuyasha", "Inuyasha"),
    "蜜桃&芥子": ("Maki & Karashi", "Mật Đào & Giới Tử"),
    "阿香": ("Oko", "A Hương"),
    "鬼灯": ("Hozuki", "Quỷ Đăng"),
    "卖药郎": ("Medicine Seller", "Mại Dược Lang"),
    "奴良陆生": ("Nura Rikuo", "Nura Rikuo"),
}

# ==============================================================================
# 2. BẢNG TÊN THUẦN ĐƠN NGỮ (EN, VI, local_icon) CHO TOÀN BỘ 78 NGỰ HỒN
# ==============================================================================
SOUL_NAMES_EN_VI = {
    "狂骨": ("Kyokotsu", "Cuồng Cốt", "kyokotsu"),
    "隐念": ("Possessor", "Ẩn Niệm", "possessor"),
    "海月火玉": ("Sea Moon Fire Jade", "Hải Nguyệt Hỏa Ngọc", "sea_moon"),
    "破势": ("Shadow", "Phá Thế", "shadow"),
    "针女": ("Seductress", "Châm Nữ", "seductress"),
    "心眼": ("Watcher", "Tâm Nhãn", "watcher"),
    "镇墓兽": ("Tomb Guard", "Trấn Mộ Thú", "tomb_guard"),
    "网切": ("Claws", "Võng Thiết", ""),
    "伤魂鸟": ("Fenikkusu", "Thương Hồn Điểu", ""),
    "恶楼": ("Akuro", "Ác Lâu", "akuro"),
    "遗念火": ("Wispzoa", "Di Niệm Hỏa", "wispzoa"),
    "油赤子": ("Abura-akago", "Du Xích Tử", "abura_akago"),
    "火之车": ("Hi-no-Kuruma", "Hỏa Chi Xa", ""),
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
    "地藏像": ("Jizo Statue", "Địa Tạng Tượng", ""),
    "薙魂": ("Soul Edge", "Thế Hồn", "soul_edge"),
    "木魅": ("Tree Nymph", "Mộc Mị", ""),
    "返魂香": ("Soulfire", "Phản Hồn Hương", ""),
    "珍珠": ("Pearl", "Trân Châu", "pearl"),
    "树妖": ("Tree Spirit", "Thụ Yêu", ""),
    "雪幽魂": ("Snow Spirit", "Tuyết U Hồn", ""),
    "魅妖": ("Temptress", "Mị Yêu", ""),
    "魍魉之匣": ("Mimic", "Võng Lượng Chi Hạp", ""),
    "钟灵": ("Clock", "Chung Linh", ""),
    "反枕": ("Shy Soul", "Phản Chẩm", ""),
    "日女巳时": ("Dawn Fairy", "Nhật Nữ Tỵ Thời", ""),
    "狰": ("Scarlet", "Tranh", ""),
    "镜姬": ("Mirror Lady", "Kính Cơ", ""),
    "被服": ("Boroboroton", "Bị Phục", ""),
    "涅槃之火": ("Holy Flame", "Niết Bàn Chi Hỏa", ""),
    "三味": ("Samisen", "Tam Vị", ""),
    "蝠翼": ("Nightwing", "Bức Dực", ""),
    "阴摩罗": ("Harpy", "Âm Ma La", ""),
    "鸣屋": ("House Imp", "Minh Ốc", ""),
    "骰子鬼": ("Dice Sprite", "Xúc Xắc Quỷ", ""),
    "幽谷响": ("Echoer", "U Cốc Hưởng", ""),
    "兵主部": ("Hyosube", "Binh Chủ Bộ", ""),
    "青女房": ("Aonyobo", "Thanh Nữ Phòng", ""),
    "飞缘魔": ("Hienma", "Phi Duyên Ma", ""),
    "出世螺": ("Conch Blower", "Xuất Thế Loa", ""),
    "应声虫": ("Echo Bug", "Ứng Thanh Trùng", ""),
    "叠叩": ("Kasane", "Điệp Khấu", ""),
    "八咫镜": ("Mirror of Yata", "Bát Xích Kính", "mirror_of_yata"),
    "稻荷穗箭": ("Prosperity Arrow", "Đạo Hà Tuệ Tiễn", "prosperity_arrow"),
    "土蜘蛛": ("Tsuchigumo", "Thổ Tri Thù", "tsuchigumo"),
    "胧车": ("Oboroguruma", "Lung Xa", "oboroguruma"),
    "荒骷髅": ("Odokuro", "Hoang Khô Lâu", "odokuro"),
    "地震鲶": ("Namazu", "Địa Chấn Niệm", "namazu"),
    "蜃气楼": ("Shinkirou", "Thận Khí Lâu", "shinkirou"),
    "鬼灵歌伎": ("Ghostly Songstress", "Quỷ Linh Ca Kỹ", "songstress"),
    "夜荒魂": ("Nightly Aramitama", "Dạ Hoang Hồn", "aramitama"),
    "片叶之苇": ("One-Leaf Reed", "Phiến Diệp Chi Vi", ""),
    "尘冢": ("Dust Mound", "Trần Trủng", ""),
    "夜啼石": ("Night-Cry Stone", "Dạ Đề Thạch", ""),
    "夜送犬": ("Night Hound", "Dạ Tống Khuyển", ""),
    "雨降": ("Rainfall", "Vũ Giáng", ""),
    "无刀取": ("Mutodori", "Vô Đao Thủ", ""),
    "天羽羽斩": ("Ame-no-Habakiri", "Thiên Vũ Vũ Trảm", ""),
    "预言星盘": ("Prophecy Astrolabe", "Dự Ngôn Tinh Bàn", ""),
    "月之石": ("Moonstone", "Nguyệt Chi Thạch", ""),
    "纺缘锤": ("Fate Spindle", "Phường Duyên Chùy", ""),
    "村正": ("Muramasa", "Thôn Chính", ""),
    "要石": ("Keystone", "Yếu Thạch", ""),
    "御神木": ("Sacred Tree", "Ngự Thần Mộc", ""),
    "见切斩": ("Foresight Slash", "Kiến Thiết Trảm", ""),
    "罗刹": ("Rakshasa", "La Sát", ""),
    "神足": ("Divine Stride", "Thần Túc", ""),
    "见谛道": ("Path of Truth", "Kiến Đế Đạo", ""),
    "空蝉": ("Cicada Shell", "Không Thiền", ""),
}

SOUL_TOKEN_TO_ICON = [
    ("nightly aramitama", "aramitama"),
    ("aramitama", "aramitama"),
    ("ghostly songstress", "songstress"),
    ("songstress", "songstress"),
    ("prosperity arrow", "prosperity_arrow"),
    ("mirror of yata", "mirror_of_yata"),
    ("azure basan", "azure_basan"),
    ("fortune cat", "fortune_cat"),
    ("tomb guard", "tomb_guard"),
    ("abura-akago", "abura_akago"),
    ("bell-haunt", "bell_haunt"),
    ("kyokotsu", "kyokotsu"),
    ("possessor", "possessor"),
    ("wispzoa", "wispzoa"),
    ("akuro", "akuro"),
    ("nuribotoke", "nuribotoke"),
    ("soultaker", "soultaker"),
    ("merrow", "merrow"),
    ("dangler", "dangler"),
    ("houkaizu", "houkaizu"),
    ("hokaibo", "hokaibo"),
    ("shell", "hokaibo"),
    ("pearl", "pearl"),
    ("tsuchigumo", "tsuchigumo"),
    ("odokuro", "odokuro"),
    ("shinkirou", "shinkirou"),
    ("namazu", "namazu"),
    ("oboroguruma", "oboroguruma"),
    ("broken", "broken"),
    ("2pc", "broken"),
]

EN_SOUL_TO_ZH = {v[0].lower(): k for k, v in SOUL_NAMES_EN_VI.items()}
EN_SOUL_TO_VI = {v[0].lower(): v[1] for k, v in SOUL_NAMES_EN_VI.items()}
EN_SOUL_TO_ZH.update({"shell": "贝吹坊", "broken set": "散件", "broken": "散件", "2pc broken": "散件", "2pc crit dmg": "散件暴伤"})
EN_SOUL_TO_VI.update({"shell": "Bối Xuy Phường", "broken set": "Tán kiện", "broken": "Tán kiện", "2pc broken": "Tán kiện", "2pc crit dmg": "Tán kiện STCM"})

BOSS_NAMES_I18N = {
    "songstress": {"vi": "Quỷ Linh Ca Kỹ", "en": "Ghostly Songstress", "zh": "鬼灵歌伎"},
    "shinkirou": {"vi": "Cực Thận Khí Lâu", "en": "Ultra Shinkirou", "zh": "极·蜃气楼"},
    "oboroguruma": {"vi": "Lung Xa", "en": "Oboroguruma", "zh": "胧车"},
    "odokuro": {"vi": "Cực Hoang Khô Lâu", "en": "Ultra Odokuro", "zh": "极·荒骷髅"},
    "namazu": {"vi": "Cực Địa Chấn Niệm", "en": "Ultra Namazu", "zh": "极·地震鲶"},
    "tsuchigumo": {"vi": "Cực Thổ Tri Thù", "en": "Ultra Tsuchigumo", "zh": "极·土蜘蛛"},
    "aramitama": {"vi": "Dạ Hoang Hồn", "en": "Nightly Aramitama", "zh": "夜荒魂"},
}

DAYS_I18N = [
    {"short": {"vi": "T2", "en": "MON", "zh": "周一"}, "full": {"vi": "Thứ Hai", "en": "Monday", "zh": "星期一"}},
    {"short": {"vi": "T3", "en": "TUE", "zh": "周二"}, "full": {"vi": "Thứ Ba", "en": "Tuesday", "zh": "星期二"}},
    {"short": {"vi": "T4", "en": "WED", "zh": "周三"}, "full": {"vi": "Thứ Tư", "en": "Wednesday", "zh": "星期三"}},
    {"short": {"vi": "T5", "en": "THU", "zh": "周四"}, "full": {"vi": "Thứ Năm", "en": "Thursday", "zh": "星期四"}},
    {"short": {"vi": "T6", "en": "FRI", "zh": "周五"}, "full": {"vi": "Thứ Sáu", "en": "Friday", "zh": "星期五"}},
    {"short": {"vi": "T7", "en": "SAT", "zh": "周六"}, "full": {"vi": "Thứ Bảy", "en": "Saturday", "zh": "星期六"}},
    {"short": {"vi": "CN", "en": "SUN", "zh": "周日"}, "full": {"vi": "Chủ Nhật", "en": "Sunday", "zh": "星期日"}},
]

BUFF_NAMES_I18N = {
    "douhun": {"vi": "Đấu Hồn", "en": "Fighting Soul", "zh": "异变·斗魂"},
    "kuangfeng": {"vi": "Cuồng Phong", "en": "Gale", "zh": "异变·狂风"},
    "zhoushu": {"vi": "Chú Thuật", "en": "Curse Spell", "zh": "异变·咒术"},
    "menghuo": {"vi": "Mạnh Hỏa", "en": "Strong Fire", "zh": "异变·猛火"},
    "jixing": {"vi": "Tật Hành", "en": "Swift", "zh": "异变·疾行"},
    "qiaojin": {"vi": "Xảo Kình", "en": "Skillful", "zh": "异变·巧劲"},
    "yisui": {"vi": "Dễ Vỡ", "en": "Fragile", "zh": "异变·易碎"},
}

ROLE_I18N = {
    "finisher": {"vi": "Chủ Lực Gánh Đội", "en": "Hypercarry / Finisher", "zh": "核心收割"},
    "orb": {"vi": "Cấp Quỷ Hỏa", "en": "Orb Generator", "zh": "供火辅助"},
    "cc_speed": {"vi": "Khống Chế & Tốc Độ", "en": "Control & Speed", "zh": "控制拉条"},
    "dps": {"vi": "Sát Thương Chủ Lực", "en": "Main DPS", "zh": "主力输出"},
    "sustain": {"vi": "Bảo Kê & Hồi Phục", "en": "Shield & Sustain", "zh": "护盾治疗"},
}

SOUL_CAT_I18N = {
    "boss": {"vi": "Ngự Hồn Boss (2 Món)", "en": "Encounter Boss (2-Piece)", "zh": "首领御魂"},
    "atk": {"vi": "Tấn Công +15%", "en": "ATK Bonus +15%", "zh": "攻击加成"},
    "crit": {"vi": "Chí Mạng +15%", "en": "CRIT +15%", "zh": "暴击加成"},
    "hp": {"vi": "Máu +15%", "en": "HP Bonus +15%", "zh": "生命加成"},
    "def": {"vi": "Phòng Thủ +30%", "en": "DEF Bonus +30%", "zh": "防御加成"},
    "hit": {"vi": "Chính Xác +15%", "en": "Effect HIT +15%", "zh": "效果命中"},
    "res": {"vi": "Kháng +15%", "en": "Effect RES +15%", "zh": "效果抵抗"},
    "special": {"vi": "Đặc Biệt", "en": "Special PvE", "zh": "特殊秘境"},
}

# ==============================================================================
# 3. BỘ DỊCH THUẬT NEURAL ĐA LUỒNG CÓ BỘ ĐỆM ĐĨA (ĐẢM BẢO 0% TRỘN NGÔN NGỮ)
# ==============================================================================
TR_CACHE_PATH = os.path.join(DATA_DIR, "i18n_translations_cache.json")
_TR_CACHE = {}
if os.path.isfile(TR_CACHE_PATH):
    try:
        with open(TR_CACHE_PATH, encoding="utf-8") as f:
            _TR_CACHE = json.load(f)
    except Exception:
        _TR_CACHE = {}


def _save_tr_cache():
    with open(TR_CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(_TR_CACHE, f, ensure_ascii=False, indent=2)


def _google_translate_single(text: str, sl: str, tl: str) -> str:
    q = urllib.parse.quote(text)
    url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl={sl}&tl={tl}&dt=t&q={q}"
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=10).read().decode("utf-8")
    arr = json.loads(raw)
    return "".join(seg[0] for seg in arr[0] if seg and seg[0])


def batch_translate(texts, sl: str, tl: str):
    """Dịch hàng loạt theo lô ~28 câu/request để hoàn tất 1000+ câu trong vài giây."""
    unique_missing = []
    seen = set()
    for t in texts:
        t_clean = (t or "").strip()
        if not t_clean:
            continue
        if sl == "zh-CN" and not CJK_RE.search(t_clean):
            continue
        ck = f"{sl}->{tl}:{t_clean}"
        if ck not in _TR_CACHE and ck not in seen:
            seen.add(ck)
            unique_missing.append(t_clean)

    if not unique_missing:
        return

    SEP = "\n[[[SEP]]]\n"
    batches = []
    cur = []
    cur_len = 0
    for s in unique_missing:
        if cur and (len(cur) >= 24 or cur_len + len(s) > 2600):
            batches.append(cur)
            cur = []
            cur_len = 0
        cur.append(s)
        cur_len += len(s) + 12
    if cur:
        batches.append(cur)

    print(f"Translating {len(unique_missing)} strings ({sl} -> {tl}) in {len(batches)} batches...")

    def run_batch(batch_items):
        joined = "\n ◇◇ \n".join(batch_items)
        try:
            out = _google_translate_single(joined, sl, tl)
            parts = [p.strip() for p in re.split(r"\s*◇◇\s*", out)]
            if len(parts) == len(batch_items):
                return list(zip(batch_items, parts))
        except Exception:
            pass
        # Fallback item by item if separator shifted
        res = []
        for item in batch_items:
            try:
                res.append((item, _google_translate_single(item, sl, tl).strip()))
            except Exception:
                res.append((item, item))
        return res

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        for pairs in pool.map(run_batch, batches):
            for src, dst in pairs:
                _TR_CACHE[f"{sl}->{tl}:{src}"] = dst

    _save_tr_cache()


def polish_vi_terms(s: str) -> str:
    if not s:
        return ""
    # Loại bỏ mọi cụm chữ Hán trong ngoặc nếu có
    s = re.sub(r"\s*\([^)]*[\u3400-\u9fff]+[^)]*\)", "", s)
    s = re.sub(r"\s*\[[^\]]*[\u3400-\u9fff]+[^\]]*\]", "", s)
    s = CJK_RE.sub("", s)
    s = re.sub(r"will-o'-the-wisps?|will-o-wisps?", "Quỷ Hỏa", s, flags=re.IGNORECASE)
    reps = [
        ("Kuzuye", "Cát Diệp"),
        ("lửa ma", "Quỷ Hỏa"),
        ("Lửa ma", "Quỷ Hỏa"),
        ("lửa quỷ", "Quỷ Hỏa"),
        ("lửa liễu", "Quỷ Hỏa"),
        ("lửa chính đáng", "Nghĩa Hỏa"),
        ("lửa chính nghĩa", "Nghĩa Hỏa"),
        ("sử dụng phép thuật", "thi triển kỹ năng"),
        ("kỹ năng phép thuật", "kỹ năng"),
        ("phép thuật", "kỹ năng"),
        ("Tiền thưởng cuộc sống", "Máu +"),
        ("Tiền thưởng phòng thủ", "Phòng Thủ +"),
        ("Phần thưởng tấn công", "Tấn Công +"),
        ("Hiệu ứng đạt", "Chính Xác +"),
        ("Chỉ có tác dụng.", "Hiệu ứng duy nhất."),
        ("Cơ hội đầu tiên:", "Tiên cơ:"),
        ("mục tiêu thân thiện", "đồng đội"),
        ("bên thân thiện", "đồng đội"),
        ("đồng minh", "đồng đội"),
        ("không được triệu tập", "không phải vật triệu hồi"),
        ("không được triệu hồi", "không phải vật triệu hồi"),
        ("sát thương chí mạng", "ST Chí Mạng"),
        ("Fox Words", "Hồ Ngữ"),
        ("Fox Clan", "Hồ Tộc"),
        ("Duling", "Độc Linh"),
        ("Yuhun", "Ngự Hồn"),
        ("Yuling", "Ngự Linh"),
        ("CDMG", "ST Chí Mạng"),
        ("Blade of Mercy", "Thùy Mẫn Chi Nhận"),
        ("Mercy Blade", "Thùy Mẫn Chi Nhận"),
        ("Blade of Sin", "Phá Tội Chi Nhận"),
        ("Blade of Condemnation", "Phá Tội Chi Nhận"),
        ("Blade of Judgement", "Phán Quyết Chi Nhận"),
        ("[Cast]", "[Thi triển]"),
        ("[Passive]", "[Bị động]"),
        ("Heart Feather", "Tâm Vũ"),
        ("Flowing Fire", "Lưu Hỏa"),
        ("God of Fire Realm", "Ngự Thần Hỏa Giới"),
        ("Meow Guard", "Miêu Hộ Vệ"),
        ("Tide of Time", "Thủy Triều Thời Gian"),
        ("Five Lights Slash", "Ngũ Quang Trảm"),
        ("Hanami Blade", "Hoa Kiến Nhận"),
        ("Clear Sky Doll", "Búp Bê Cầu Vồng"),
        ("Clear Sky Flow", "Tễ Tuyết Lưu"),
        ("Ghost of Smoke", "Khói Hồn"),
        ("Victory Fate", "Thắng Thiên Chi Duyên"),
        ("Dust Edge", "Trần Duyên"),
        ("Chen Yuan", "Trần Duyên"),
        ("Flowing Feather Slash", "Lưu Vũ Trảm"),
        ("Flowing Feather Wind", "Lưu Vũ Phong"),
        ("Yao Shi", "Diệu Thời"),
        ("Long Chi", "Long Sất"),
        ("Yuhe Longteng Tiandi", "Ngọc Hợp Long Đằng"),
        ("Feicai Ninh Huy", "Phi Thải Ngưng Huy"),
        ("Mi Thiên Ye Chi", "Di Thiên Diệp Lệ"),
        ("Mitian Ye Xi", "Di Thiên Diệp Lệ"),
        ("Huazha", "Hoa Trát"),
        ("Mảng bóng Fox", "Hồ Ảnh Trận"),
        ("Fox", "Hồ"),
    ]
    for a, b in reps:
        s = s.replace(a, b)
    s = re.sub(r"\bCast\b", "Thi triển", s)
    s = re.sub(r"Lv\.(\d)\s*:?\s*", r"Cấp \1: ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if s and s[0].islower():
        s = s[0].upper() + s[1:]
    return s


def polish_en_terms(s: str) -> str:
    if not s:
        return ""
    s = re.sub(r"\s*\([^)]*[\u3400-\u9fff]+[^)]*\)", "", s)
    s = re.sub(r"\s*\[[^\]]*[\u3400-\u9fff]+[^\]]*\]", "", s)
    s = CJK_RE.sub("", s)
    s = re.sub(r"will-o'-the-wisps?|will-o-wisps?", "Orbs", s, flags=re.IGNORECASE)
    reps = [
        ("Kuzuye", "Kuzunoha"),
        ("ghost fire", "Orbs"),
        ("Ghost Fire", "Orbs"),
        ("Only effect.", "Unique Effect."),
        ("First chance:", "Upper Hand:"),
        ("action bar", "Move Bar"),
        ("friendly target", "ally"),
        ("Yuhun", "Souls"),
        ("Yuling", "Spirit"),
    ]
    for a, b in reps:
        s = s.replace(a, b)
    s = re.sub(r"Lv\.(\d)\s*:?\s*", r"Lv.\1: ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def polish_zh_terms(s: str) -> str:
    if not s:
        return ""
    for cn, (_, vi_nm) in sorted(HERO_NAMES_EN_VI.items(), key=lambda kv: len(kv[1][1]), reverse=True):
        if vi_nm in s:
            s = s.replace(vi_nm, cn)
    reps = [
        ("Đằng Nguyên Đạo Trường", "藤原道长"),
        ("Đằng Nguyên", "藤原道长"),
        ("Nguyên Lại Quang", "源赖光"),
        ("Tình Minh", "晴明"),
        ("Thần Nhạc", "神乐"),
        ("Trấn Mộ Thú", "镇墓兽"),
        ("Thế Hồn", "薙魂"),
        ("Nguyệt Ma Thỏ", "月魔兔"),
        ("Hỏa Linh", "火灵"),
        ("Vịnh Thán Xảo Vận", "咏叹巧韵"),
        ("Cầm Nguyệt Tề Minh", "琴月齐鸣"),
        ("Chư Luật Tinh Thông", "诸律精通"),
        ("Điều Luật Nhuận Tâm", "调率润心"),
        ("Ngôn Linh Tinh", "言灵·星"),
        ("Ngôn Linh Phược", "言灵·缚"),
    ]
    for a, b in reps:
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s).strip()
    return s


PROPER_GLOSSARY_EXTRA = [
    ("藤原道长", "Fujiwara no Michinaga", "Đằng Nguyên Đạo Trường"),
    ("藤原道长", "Fujiwara", "Đằng Nguyên"),
    ("源赖光", "Minamoto no Yorimitsu", "Nguyên Lại Quang"),
    ("晴明", "Seimei", "Tình Minh"),
    ("神乐", "Kagura", "Thần Nhạc"),
    ("镇墓兽", "Tomb Guard", "Trấn Mộ Thú"),
    ("薙魂", "Soul Edge", "Thế Hồn"),
    ("月魔兔", "Lunar Lepus", "Nguyệt Ma Thỏ"),
    ("火灵", "Azure Basan", "Hỏa Linh"),
    ("针女", "Seductress", "Châm Nữ"),
    ("茨球", "Ibaraki Ball", "Tư Cầu"),
    ("咏叹巧韵", "Elegant Chant", "Vịnh Thán Xảo Vận"),
    ("琴月齐鸣", "Moontune Resonance", "Cầm Nguyệt Tề Minh"),
    ("诸律精通", "Rhythm Mastery", "Chư Luật Tinh Thông"),
    ("调率润心", "Harmonious Tuning", "Điều Luật Nhuận Tâm"),
    ("言灵·星", "Spell: Star", "Ngôn Linh Tinh"),
    ("言灵·缚", "Spell: Bind", "Ngôn Linh Phược"),
    ("合守", "Co-Guard", "Hợp Thủ"),
    ("丑女", "Ushi no Toki", "Sửu Nữ"),
    ("草人", "Straw Doll", "Rối Rơm"),
    ("鬼火", "Orbs", "Quỷ Hỏa"),
    ("隐荒", "Possessor + Odokuro", "Ẩn Hoang"),
    ("狂荒", "Kyokotsu + Odokuro", "Cuồng Hoang"),
    ("狂土", "Kyokotsu + Tsuchigumo", "Cuồng Thổ"),
    ("海荒", "Sea Moon + Odokuro", "Hải Hoang"),
    ("海歌", "Sea Moon + Songstress", "Hải Ca"),
    ("契灵", "Bondling", "Khế Linh"),
    ("英杰", "Champion", "Anh Kiệt"),
    ("阴阳师", "Onmyoji", "Âm Dương Sư"),
    ("陆生", "Rikuo", "Rikuo"),
    ("退魔剑", "Exorcism Sword", "Thoái Ma Kiếm"),
    ("蜜桃", "Maki", "Mật Đào"),
    ("芥子", "Karashi", "Giới Tử"),
    ("铁碎牙", "Tessaiga", "Thiết Toái Nha"),
    ("天生牙", "Tenseiga", "Thiên Sinh Nha"),
    ("露琪亚", "Rukia", "Rukia"),
    ("斩魄刀", "Zanpakuto", "Trảm Phách Đao"),
    ("炭治郎", "Tanjiro", "Tanjiro"),
    ("祢豆子", "Nezuko", "Nezuko"),
    ("善逸", "Zenitsu", "Zenitsu"),
    ("伊之助", "Inosuke", "Inosuke"),
    ("银时", "Gintoki", "Gintoki"),
    ("定春", "Sadaharu", "Sadaharu"),
    ("镜音铃", "Kagamine Rin", "Kagamine Rin"),
    ("镜音连", "Kagamine Len", "Kagamine Len"),
    ("猫老师", "Nyanko-sensei", "Madara"),
    ("夏目", "Natsume", "Natsume"),
    ("小樱牌", "Sakura Card", "Thẻ Bài Sakura"),
    ("库洛牌", "Clow Card", "Thẻ Bài Clow"),
    ("小樱", "Sakura", "Sakura"),
    ("小狼", "Syaoran", "Syaoran"),
    ("知世", "Tomoyo", "Tomoyo"),
    ("小可", "Kero", "Kero"),
    ("雪兔", "Yukito", "Yukito"),
]


ZH_COMBAT_GLOSSARY = [
    ("鬼火行动条", "Orb Bar", "thanh Quỷ Hỏa"),
    ("鬼火", "Orbs", "Quỷ Hỏa"),
    ("愿力", "Wish Power", "Nguyện Lực"),
    ("义火", "Righteous Fire", "Nghĩa Hỏa"),
    ("施放妖术技能", "casting a skill", "thi triển kỹ năng"),
    ("施放妖术", "casting a skill", "thi triển kỹ năng"),
    ("妖术技能", "skill", "kỹ năng"),
    ("妖术", "skill", "kỹ năng"),
    ("普攻", "normal attack", "đánh thường"),
    ("先机：", "Upper Hand: ", "Tiên cơ: "),
    ("先机", "Upper Hand", "Tiên cơ"),
    ("唯一效果", "Unique Effect", "Hiệu ứng duy nhất"),
    ("唯一被动", "Unique Passive", "Nội tại duy nhất"),
    ("御魂", "Souls", "Ngự Hồn"),
    ("御灵", "Spirit", "Ngự Linh"),
    ("契灵", "Bondling", "Khế Linh"),
    ("阴阳师", "Onmyoji", "Âm Dương Sư"),
    ("英杰", "Champion", "Anh Kiệt"),
    ("行动条", "Move Bar", "thanh hành động"),
    ("暴击伤害", "CRIT DMG", "ST Chí Mạng"),
    ("效果命中", "Effect HIT", "Chính Xác"),
    ("效果抵抗", "Effect RES", "Kháng Hiệu Ứng"),
    ("基础概率", "base chance", "tỷ lệ cơ bản"),
    ("间接伤害", "indirect damage", "sát thương gián tiếp"),
    ("真实伤害", "true damage", "sát thương chuẩn"),
    ("无视防御", "DEF-ignoring", "bỏ qua Phòng Thủ"),
    ("非召唤物友方", "non-summoned allies", "đồng đội không phải vật triệu hồi"),
    ("非召唤物", "non-summoned", "không phải vật triệu hồi"),
    ("友方全体", "all allies", "toàn bộ đồng đội"),
    ("全体友方", "all allies", "toàn bộ đồng đội"),
    ("敌方全体", "all enemies", "toàn bộ kẻ địch"),
    ("全体敌方", "all enemies", "toàn bộ kẻ địch"),
    ("另一友方", "another ally", "đồng đội khác"),
    ("友方目标", "allied target", "đồng đội"),
    ("敌方目标", "enemy target", "mục tiêu địch"),
    ("友方", "ally", "đồng đội"),
    ("敌方", "enemy", "kẻ địch"),
    ("生命上限", "Max HP", "Máu tối đa"),
    ("最大生命值", "Max HP", "Máu tối đa"),
    ("最大生命", "Max HP", "Máu tối đa"),
    ("初始攻击", "initial ATK", "Tấn Công ban đầu"),
    ("初始防御", "initial DEF", "Phòng Thủ ban đầu"),
    ("护盾", "Shield", "Khiên"),
    ("控制效果", "control effects", "hiệu ứng khống chế"),
    ("增益状态", "buffs", "hiệu ứng có lợi"),
    ("负面状态", "debuffs", "hiệu ứng xấu"),
    ("减益", "debuffs", "hiệu ứng xấu"),
    ("增益", "buffs", "hiệu ứng có lợi"),
    ("印记", "mark", "ấn ký"),
    ("结界", "Realm", "Kết Giới"),
    ("幻境", "Illusion", "Ảo Cảnh"),
    ("协战", "Co-op", "Hiệp Chiến"),
    ("邀战", "assisted attack", "mời đánh cùng"),
    ("放逐", "banish", "trục xuất"),
    ("孤立", "Isolate", "Cô Lập"),
    ("免死", "fatal damage immunity", "miễn tử"),
    ("回合外", "out of turn", "ngoài lượt"),
    ("冷却回合数", "cooldown turns", "số lượt hồi chiêu"),
    ("伤害增加至", "Damage increases to ", "Sát thương tăng lên "),
    ("护盾吸收量增加至", "Shield absorption increases to ", "Lượng hấp thụ của Khiên tăng lên "),
    ("治疗量增加至", "Healing increases to ", "Lượng hồi máu tăng lên "),
    ("攻击加成", "ATK Bonus", "Tấn Công"),
    ("生命加成", "HP Bonus", "Máu"),
    ("防御加成", "DEF Bonus", "Phòng Thủ"),
    ("暴击加成", "CRIT", "Chí Mạng"),
    ("悬赏", "Bounty", "Truy Nã"),
    ("通缉", "Wanted", "Truy Nã"),
    ("式神", "Shikigami", "Thức Thần"),
    ("月暗之冰·清辉", "Dark Moon Ice • Moonbeam", "Hàn Băng Ám Nguyệt • Thanh Huy"),
    ("月暗之冰", "Dark Moon Ice", "Hàn Băng Ám Nguyệt"),
    ("审判之矢·清辉", "Arrow of Judgment • Moonbeam", "Mũi Tên Phán Quyết • Thanh Huy"),
    ("审判之矢", "Arrow of Judgment", "Mũi Tên Phán Quyết"),
    ("月盈之刻", "Full Moon Moment", "Thời Khắc Trăng Tròn"),
    ("满盈状态下", "while in Full Moon", "trong trạng thái Trăng Tròn"),
    ("满盈结束后", "after Full Moon ends", "sau khi kết thúc Trăng Tròn"),
    ("进入满盈", "enters Full Moon", "tiến vào trạng thái Trăng Tròn"),
    ("无法进入满盈", "cannot enter Full Moon", "không thể vào trạng thái Trăng Tròn"),
    ("当友方仅剩自身存活时", "when no other allies remain alive", "khi phe ta chỉ còn bản thân sống sót"),
    ("受到致命伤害时", "when taking lethal damage", "khi chịu sát thương chí tử"),
    ("自身造成击杀时", "when defeating an enemy", "khi tự mình hạ gục kẻ địch"),
    ("造成击杀时", "when defeating an enemy", "khi hạ gục kẻ địch"),
    ("满盈", "Full Moon", "Trăng Tròn"),
    ("暗月", "Dark Moon", "Ám Nguyệt"),
    ("血红铁碎牙", "Red Tessaiga", "Huyết Hồng Thiết Toái Nha"),
    ("金刚铁碎牙", "Adamant Tessaiga", "Kim Cương Thiết Toái Nha"),
    ("龙鳞铁碎牙", "Dragon-Scaled Tessaiga", "Long Lân Thiết Toái Nha"),
    ("漆黑铁碎牙", "Meido Tessaiga", "Hắc Thiết Toái Nha"),
]


def prep_zh_for_target(zh_text: str, tl: str) -> str:
    s = (zh_text or "").strip()
    if not s or tl in ("zh", "zh-CN"):
        return s
    s = s.replace("「", ' "').replace("」", '" ')
    pairs = [(cn, en_nm if tl == "en" else vi_nm) for cn, (en_nm, vi_nm) in HERO_NAMES_EN_VI.items() if len(cn) >= 2]
    pairs.extend([(cn_s, en_s if tl == "en" else vi_s) for cn_s, (en_s, vi_s, _) in SOUL_NAMES_EN_VI.items() if len(cn_s) >= 2])
    pairs.extend([(cn_g, en_g if tl == "en" else vi_g) for cn_g, en_g, vi_g in PROPER_GLOSSARY_EXTRA])
    pairs.extend([(cn_c, en_c if tl == "en" else vi_c) for cn_c, en_c, vi_c in ZH_COMBAT_GLOSSARY])
    for zh_term, dst_term in sorted(pairs, key=lambda kv: len(kv[0]), reverse=True):
        if zh_term in s:
            pad = f" {dst_term} " if tl == "en" else f" {dst_term} "
            s = s.replace(zh_term, pad)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def prep_vi_for_target(vi_text: str, tl: str) -> str:
    s = (vi_text or "").strip()
    if not s or tl == "vi":
        return s
    pairs = [(vi_nm, en_nm if tl == "en" else cn) for cn, (en_nm, vi_nm) in HERO_NAMES_EN_VI.items()]
    pairs.extend([(vi_s, en_s if tl == "en" else cn_s) for cn_s, (en_s, vi_s, _) in SOUL_NAMES_EN_VI.items()])
    pairs.extend([(vi_g, en_g if tl == "en" else cn_g) for cn_g, en_g, vi_g in PROPER_GLOSSARY_EXTRA])
    for vi_term, dst_term in sorted(pairs, key=lambda kv: len(kv[0]), reverse=True):
        if len(vi_term) >= 3 and vi_term in s:
            s = s.replace(vi_term, dst_term)
    if tl == "en":
        s = re.sub(r"\bTốc\s+(\d)\b", r"SPD #\1", s)
        s = re.sub(r"\bTốc\b", "SPD", s)
        s = re.sub(r"\bChiêu\s+(\d)\b", r"Skill \1", s)
        s = s.replace("ST Chí Mạng", "CRIT DMG").replace("Chí Mạng", "CRIT").replace("Chính Xác", "EFF HIT").replace("Kháng", "EFF RES")
        s = re.sub(r"\bCông\b", "ATK", s)
        s = re.sub(r"\bMáu\b", "HP", s)
        s = re.sub(r"\bThủ\b", "DEF", s)
    else:
        s = re.sub(r"\bTốc\s+(\d)\b", r"\1速", s)
        s = re.sub(r"\bChiêu\s+(\d)\b", r"\1技能", s)
        s = re.sub(r"\bCông\b", "攻击", s)
        s = re.sub(r"\bMáu\b", "生命", s)
        s = re.sub(r"\bThủ\b", "防御", s)
    return s


def format_score_badge_i18n(tag: str) -> dict:
    raw = (tag or "").replace("VIDEO MẪU •", "").strip()
    if "đ" in raw:
        num = raw.replace("đ", "").strip()
        return {
            "vi": f"Đỉnh Bảng • {num} Điểm",
            "en": f"Max Score • {num} Pts",
            "zh": f"冲榜高分 · {num}分",
        }
    return {
        "vi": f"Kỷ Lục • {raw} ST",
        "en": f"Top Record • {raw} DMG",
        "zh": f"高分纪录 · {raw}",
    }


def get_tr(text: str, sl: str, tl: str) -> str:
    t = (text or "").strip()
    if not t:
        return ""
    if sl == "vi":
        q = prep_vi_for_target(t, tl)
    elif sl == "zh-CN":
        q = prep_zh_for_target(t, tl)
        if not CJK_RE.search(q):
            return polish_vi_terms(q) if tl == "vi" else (polish_en_terms(q) if tl == "en" else q.strip())
    else:
        q = t
    raw = _TR_CACHE.get(f"{sl}->{tl}:{q}", q)
    if tl == "vi":
        return polish_vi_terms(raw)
    if tl == "en":
        return polish_en_terms(raw)
    if tl in ("zh", "zh-CN"):
        return polish_zh_terms(raw)
    return raw.strip()


def translate_single_live(text: str, sl: str, tl: str) -> str:
    t = (text or "").strip()
    if not t:
        return ""
    ck = f"{sl}->{tl}:{t}"
    if ck not in _TR_CACHE:
        try:
            _TR_CACHE[ck] = _google_translate_single(t, sl, tl).strip()
            _save_tr_cache()
        except Exception:
            _TR_CACHE[ck] = t
    return get_tr(t, sl, tl)


def format_stats_i18n(stats_en: str):
    s = (stats_en or "").strip()
    vi = (
        s.replace("CRIT DMG", "ST Chí Mạng")
        .replace("EFF HIT", "Chính Xác")
        .replace("EFF RES", "Kháng")
        .replace("CRIT", "Chí Mạng")
        .replace("SPD", "Tốc")
        .replace("ATK%", "Công%")
        .replace("ATK", "Công")
        .replace("HP%", "Máu%")
        .replace("HP", "Máu")
        .replace("DEF%", "Thủ%")
        .replace("DEF", "Thủ")
    )
    zh = (
        s.replace("CRIT DMG", "暴伤")
        .replace("EFF HIT", "命中")
        .replace("EFF RES", "抵抗")
        .replace("CRIT", "暴击")
        .replace("SPD", "速度")
        .replace("ATK%", "攻击")
        .replace("ATK", "攻击")
        .replace("HP%", "生命")
        .replace("HP", "生命")
        .replace("DEF%", "防御")
        .replace("DEF", "防御")
    )
    return {"vi": vi, "en": s, "zh": zh}


def parse_member_souls_i18n(souls_en_vn: str):
    en_part = CJK_RE.sub("", souls_en_vn.split("(")[0]).strip()
    en_part = re.sub(r"\s+", " ", en_part)
    if "+" in en_part:
        left_s, right_s = [x.strip() for x in en_part.split("+", 1)]
    else:
        left_s, right_s = en_part, ""

    def map_part(seg: str, target_lang: str):
        if not seg:
            return ""
        items = []
        for piece in seg.split("/"):
            p_clean = piece.strip()
            low = p_clean.lower()
            if not low or low == "def":
                continue
            found_val = None
            for en_k, mapped in (EN_SOUL_TO_VI if target_lang == "vi" else EN_SOUL_TO_ZH).items():
                if en_k in low:
                    found_val = mapped
                    break
            if not found_val:
                found_val = "Tán kiện" if target_lang == "vi" else "散件"
            if found_val not in items:
                items.append(found_val)
        return " / ".join(items)

    def extract_icons(seg: str):
        icons = []
        for piece in seg.split("/"):
            low = piece.strip().lower()
            if not low or low == "def":
                continue
            for kw, ik in SOUL_TOKEN_TO_ICON:
                if kw in low:
                    url = "BROKEN" if ik == "broken" else f"/local-assets/soul_icons/{ik}.png"
                    if url not in icons:
                        icons.append(url)
                    break
        return icons

    vi_l, vi_r = map_part(left_s, "vi"), map_part(right_s, "vi")
    zh_l, zh_r = map_part(left_s, "zh"), map_part(right_s, "zh")

    return {
        "label": {
            "vi": f"{vi_l} + {vi_r}" if vi_r else vi_l,
            "en": en_part,
            "zh": f"{zh_l} + {zh_r}" if zh_r else zh_l,
        },
        "four_icons": (extract_icons(left_s) or ["BROKEN"])[:2],
        "two_icons": extract_icons(right_s)[:1],
    }


def strip_bilingual_to_clean_vi(text: str) -> str:
    """Làm sạch các chuỗi ghi chú song ngữ VI+CN+EN thành câu Tiếng Việt thuần khiết 100% trước khi dịch sang EN/ZH."""
    s = text or ""
    s = (
        s.replace("UR Yuki Gozen", "Yuki Gozen")
        .replace("UR Tuyết Ngự Tiền", "Tuyết Ngự Tiền")
        .replace("UR 雪御前", "雪御前")
    )
    for cn, (en_nm, vi_nm) in sorted(HERO_NAMES_EN_VI.items(), key=lambda kv: len(kv[1][0]), reverse=True):
        s = s.replace(cn, vi_nm)
        if len(en_nm) >= 4:
            s = re.sub(rf"\b{re.escape(en_nm)}\b", vi_nm, s)
    s = s.replace("ÂDS", "Âm Dương Sư")
    s = s.replace("咏叹巧韵", "Vịnh Thán Xảo Vận").replace("琴月齐鸣", "Cầm Nguyệt Tề Minh")
    s = s.replace("诸律精通", "Chư Luật Tinh Thông").replace("调率润心", "Điều Luật Nhuận Tâm")
    s = s.replace("言灵·星", "Ngôn Linh Tinh").replace("言灵·缚", "Ngôn Linh Phược")
    s = s.replace("合守", "Hợp Thủ").replace("镇墓兽", "Trấn Mộ Thú").replace("薙魂", "Thế Hồn").replace("月魔兔", "Nguyệt Ma Thỏ")
    s = s.replace("Ẩn荒", "Ẩn Hoang").replace("Ẩn Niệm + Hoang", "Ẩn Hoang")
    s = re.sub(r"(\d{3,4})đ\b", r"\1 điểm", s)
    s = re.sub(r"\bđiểm\s+Điểm\b", "Điểm", s, flags=re.IGNORECASE)
    s = s.replace("Auto (Smart)", "Tự động").replace("Auto-Cast", "Tự động niệm")
    s = re.sub(r"\bAuto\b", "Tự động", s)
    s = re.sub(r"\bUshi\b", "Sửu Nữ", s)
    s = re.sub(r"\bS([123])\b", r"Chiêu \1", s)
    s = re.sub(r"\bP([123])\b", r"Pha \1", s)
    s = s.replace("CDMG", "ST Chí Mạng").replace("STCM", "ST Chí Mạng").replace("Max HP", "Máu tối đa").replace("Move Bar", "thanh hành động")
    en_to_vi_terms = [
        ("Fujiwara no Michinaga", "Đằng Nguyên Đạo Trường"),
        ("Fujiwara", "Đằng Nguyên"),
        ("Minamoto no Yorimitsu", "Nguyên Lại Quang"),
        ("Yorimitsu", "Nguyên Lại Quang"),
        ("Seimei", "Tình Minh"),
        ("Kagura", "Thần Nhạc"),
        ("Moontune Resonance", "Cầm Nguyệt Tề Minh"),
        ("Moontune", "Cầm Nguyệt Tề Minh"),
        ("Elegant Chant", "Vịnh Thán Xảo Vận"),
        ("Rhythm Mastery", "Chư Luật Tinh Thông"),
        ("Harmonious Tuning", "Điều Luật Nhuận Tâm"),
        ("Lingering Echo", "Dư Âm"),
        ("Inaba", "Nhân Phiên Huy Dạ Cơ"),
        ("Tenjo", "Thiên Thượng Hạ"),
        ("Draft Duel", "Đấu Kỹ Chọn Tướng"),
        ("Champion:", "Anh Kiệt:"),
        ("Champion", "Anh Kiệt"),
        ("Bondling:", "Khế Linh:"),
        ("Bondling", "Khế Linh"),
        ("Onmyoji:", "Âm Dương Sư:"),
        ("Onmyoji", "Âm Dương Sư"),
        ("Tomb Guard / Trấn Mộ Thú", "Trấn Mộ Thú"),
        ("Soul Edge / Thế Hồn", "Thế Hồn"),
        ("Lunar Lepus / Nguyệt Ma Thỏ", "Nguyệt Ma Thỏ"),
        ("Tomb Guard", "Trấn Mộ Thú"),
        ("Soul Edge", "Thế Hồn"),
        ("Lunar Lepus", "Nguyệt Ma Thỏ"),
        ("Azure Basan", "Hỏa Linh"),
        ("Spell: Star", "Ngôn Linh Tinh"),
        ("Spell: Bind", "Ngôn Linh Phược"),
        ("3x Star", "3 Sao"),
        ("3 Star", "3 Sao"),
        ("Auto-Cast", "Tự động niệm"),
        ("Skill 3", "Chiêu 3"),
        ("Skill 2", "Chiêu 2"),
        ("Skill 1", "Chiêu 1"),
        ("Normal", "Đánh thường"),
        ("CRIT DMG", "ST Chí Mạng"),
        ("EFF HIT", "Chính Xác"),
        ("EFF RES", "Kháng"),
        ("CRIT", "Chí Mạng"),
        ("Crit", "Chí Mạng"),
        ("DMG", "sát thương"),
        ("AOE", "diện rộng"),
        ("SPD", "Tốc"),
        ("ATK", "Công"),
        ("DEF", "Phòng Thủ"),
        ("RES", "Kháng"),
        ("skin", "ngoại trang"),
        ("debuff", "hiệu ứng xấu"),
        ("buff", "tăng chỉ số"),
    ]
    for a, b in en_to_vi_terms:
        s = s.replace(a, b)
    s = re.sub(r"\bBind\b", "Ngôn Linh Phược", s)
    s = re.sub(r"\bStar\b", "Ngôn Linh Tinh", s)
    s = re.sub(r"\bLv\.?(\d)\b", r"Cấp \1", s)
    s = re.sub(r"https?://\S+", "", s)
    s = re.sub(r"\s*\([^)]*[\u3400-\u9fff]+[^)]*\)", "", s)
    s = re.sub(r"\s*\[[^\]]*[\u3400-\u9fff]+[^\]]*\]", "", s)
    s = CJK_RE.sub("", s)
    # Gỡ lặp tên kiểu "Trấn Mộ Thú (Trấn Mộ Thú)" nếu có
    s = re.sub(r"(\b[\wÀ-ỹ ]+\b)\s*\(\1\)", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


AUTHOR_NAME_I18N = {
    "Mico林木森": ("Mico Lâm Mộc Sâm", "Mico Linmusen", "Mico林木森"),
    "KiiAsh": ("KiiAsh", "KiiAsh", "KiiAsh"),
    "网友牢顺鸦": ("Lao Thuận Nha", "Laoshunya", "网友牢顺鸦"),
    "阴阳师南风小哥哥": ("Nam Phong", "Nanfeng", "阴阳师南风小哥哥"),
    "顾沐汐兮": ("Cố Mộc Tịch Hy", "Gu Muxixi", "顾沐汐兮"),
    "吾曈": ("Ngô Đồng", "Wu Tong", "吾曈"),
    "Prince班崎": ("Prince Ban Kỳ", "Prince Banqi", "Prince班崎"),
    "惰落珈百璃": ("Đọa Lạc Gia Bách Ly", "Gabriel", "惰落珈百璃"),
    "孑孓すてきだ": ("Kiết Quyết", "Jiejue", "孑孓すてきだ"),
}


def format_author_i18n(raw_author: str) -> dict:
    raw = (raw_author or "").strip()
    m = re.match(r"^(.+?)\s*\(([^)]+)\)\s*$", raw)
    if m:
        handle, date_str = m.group(1).strip(), m.group(2).strip()
    else:
        handle, date_str = raw, ""
    vi_h, en_h, zh_h = AUTHOR_NAME_I18N.get(handle, (strip_bilingual_to_clean_vi(handle) or "Cao Thủ Bilibili", handle, handle))
    if date_str:
        return {
            "vi": f"{vi_h} • {date_str}",
            "en": f"{en_h} • {date_str}",
            "zh": f"{zh_h} · {date_str}",
        }
    return {"vi": vi_h, "en": en_h, "zh": zh_h}


def detect_bondling_icon(text: str) -> str:
    low = (text or "").lower()
    if "lunar lepus" in low or "nguyệt ma thỏ" in low or "月魔兔" in low:
        return "/local-assets/bondling_icons/moon_rabbit.png"
    if "soul edge" in low or "thế hồn" in low or "薙魂" in low:
        return "/local-assets/bondling_icons/soul_edge.png"
    if "azure basan" in low or "hỏa linh" in low or "火灵" in low:
        return "/local-assets/bondling_icons/azure_basan.png"
    return "/local-assets/bondling_icons/tomb_guard.png"


CHAMPION_SKILL_DEFS = {
    "moontune": {
        "icon_url": "/assets/champions/ingame_skills/O7skill5.png",
        "name": {"vi": "Cầm Nguyệt Tề Minh", "en": "Moontune Resonance", "zh": "琴月齐鸣"},
        "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
    },
    "elegant_chant": {
        "icon_url": "/assets/champions/ingame_skills/O7skill4.png",
        "name": {"vi": "Vịnh Thán Xảo Vận", "en": "Elegant Chant", "zh": "咏叹巧韵"},
        "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
    },
    "sonic_feather": {
        "icon_url": "/assets/champions/ingame_skills/O7skill3.png",
        "name": {"vi": "Thần Điểu Kinh Huyền", "en": "Sonic Featherstring", "zh": "神鸟惊弦"},
        "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
    },
    "break_array": {
        "icon_url": "/assets/champions/ingame_skills/O7skill2.png",
        "name": {"vi": "Phá Trận Tấu Khúc", "en": "Frontbreach Prelude", "zh": "破阵奏曲"},
        "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
    },
    "rhythm_mastery": {
        "icon_url": "/assets/champions/ingame_skills/O7skill6.png",
        "name": {"vi": "Chư Luật Tinh Thông", "en": "Rhythm Mastery", "zh": "诸律精通"},
        "kind": {"vi": "Nội tại • Cấp 5–6", "en": "Passive • Lv.5–6", "zh": "被动 · Lv.5–6"},
    },
    "dream_echoes": {
        "icon_url": "/assets/champions/ingame_skills/O7skill8.png",
        "name": {"vi": "Dư Âm Nhập Mộng", "en": "Dream Echoes", "zh": "余音入梦"},
        "kind": {"vi": "Nội tại • Cấp 6", "en": "Passive • Lv.6", "zh": "被动 · Lv.6"},
    },
    "harmonious_tuning": {
        "icon_url": "/assets/champions/ingame_skills/O7skill7.png",
        "name": {"vi": "Điều Luật Nhuận Tâm", "en": "Harmonious Tuning", "zh": "调律润心"},
        "kind": {"vi": "Bắt buộc tháo bỏ", "en": "Must Unequip", "zh": "务必卸下"},
    },
    "seimei_star": {
        "icon_url": "/assets/champions/ingame_skills/O1skill8.png",
        "name": {"vi": "Ngôn Linh • Tinh", "en": "Spell: Star", "zh": "言灵·星"},
        "kind": {"vi": "+30% Sát Thương", "en": "+30% Team DMG", "zh": "全体30%增伤"},
    },
    "seimei_bind": {
        "icon_url": "/assets/champions/ingame_skills/O1skill2.png",
        "name": {"vi": "Ngôn Linh • Phược", "en": "Spell: Bind", "zh": "言灵·缚"},
        "kind": {"vi": "+40% ST Đơn Thể", "en": "+40% Target DMG", "zh": "单体40%易伤"},
    },
    "seimei_death": {
        "icon_url": "/assets/champions/ingame_skills/O1skill5.png",
        "name": {"vi": "Phù Chú • Diệt", "en": "Amulet: Death", "zh": "符咒·灭"},
        "kind": {"vi": "+30% ST Toàn Thể", "en": "+30% Enemy DMG Taken", "zh": "全体30%易伤"},
    },
    "seimei_dragon": {
        "icon_url": "/assets/champions/ingame_skills/O1skill7.png",
        "name": {"vi": "Lôi Đế Chiêu Lai", "en": "Divine Lightning", "zh": "雷帝召来"},
        "kind": {"vi": "Nội tại", "en": "Passive", "zh": "被动"},
    },
    "yori_heaven": {
        "icon_url": "/assets/champions/ingame_skills/O5skill1.png",
        "name": {"vi": "Thiên Kiếm", "en": "Heavenly Blade", "zh": "天剑"},
        "kind": {"vi": "Đánh thường", "en": "Basic", "zh": "普攻"},
    },
    "yori_blood": {
        "icon_url": "/assets/champions/ingame_skills/O5skill5.png",
        "name": {"vi": "Huyết Chi Khế", "en": "Blood Pact", "zh": "血之契"},
        "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
    },
    "yori_demon": {
        "icon_url": "/assets/champions/ingame_skills/O5skill4.png",
        "name": {"vi": "Quỷ Thần Chi Sách", "en": "Weaponized Demon", "zh": "鬼神之策"},
        "kind": {"vi": "Chủ động • Cấp 5", "en": "Active • Lv.5", "zh": "主动 · Lv.5"},
    },
    "yori_fearless": {
        "icon_url": "/assets/champions/ingame_skills/O5skill8.png",
        "name": {"vi": "Vô Úy", "en": "Fearless", "zh": "无畏"},
        "kind": {"vi": "Nội tại • Cấp 5", "en": "Passive • Lv.5", "zh": "被动 · Lv.5"},
    },
}


def parse_champion_and_bondling_i18n(raw_text: str) -> tuple:
    raw = raw_text or ""
    low = raw.lower()
    if "seimei" in low or "tình minh" in low or "晴明" in low:
        eq = [CHAMPION_SKILL_DEFS["seimei_star"]]
        if "death" in low or "灭" in raw:
            eq.append(CHAMPION_SKILL_DEFS["seimei_death"])
        else:
            eq.append(CHAMPION_SKILL_DEFS["seimei_bind"])
        eq.append(CHAMPION_SKILL_DEFS["seimei_dragon"])
        champ = {
            "key": "seimei",
            "avatar_url": "/assets/champions/ingame_skills/O1a.jpg",
            "name": {"vi": "An Bội Tình Minh", "en": "Abe no Seimei", "zh": "安倍晴明"},
            "role_tag": {"vi": "Âm Dương Sư • Tốc 128", "en": "Onmyoji • SPD 128", "zh": "阴阳师 · 128速"},
            "equipped_skills": eq,
            "unequip_skill": None,
        }
    else:
        eq = [CHAMPION_SKILL_DEFS["moontune"]]
        if "sonic featherstring" in low or "神鸟" in raw or "thần điểu" in low:
            eq.append(CHAMPION_SKILL_DEFS["sonic_feather"])
        else:
            eq.append(CHAMPION_SKILL_DEFS["elegant_chant"])
        if "break array" in low or "破阵" in raw:
            eq.append(CHAMPION_SKILL_DEFS["break_array"])
        eq.append(CHAMPION_SKILL_DEFS["rhythm_mastery"])
        if "lingering sound" in low or "余音" in raw:
            eq.append(CHAMPION_SKILL_DEFS["dream_echoes"])
        need_unequip = any(k in low for k in ("tháo", "không mang harmonious", "không lấy lingering/harmonious"))
        champ = {
            "key": "fujiwara",
            "avatar_url": "/assets/champions/ingame_skills/O7a.jpg",
            "name": {"vi": "Đằng Nguyên Đạo Trường", "en": "Fujiwara no Michinaga", "zh": "藤原道长"},
            "role_tag": {"vi": "Anh Kiệt • Tốc 142", "en": "Champion • SPD 142", "zh": "英杰 · 142速"},
            "equipped_skills": eq,
            "unequip_skill": CHAMPION_SKILL_DEFS["harmonious_tuning"] if need_unequip else None,
        }

    # Parse Bondling cleanly without duplicate bilingual names
    b_icon = detect_bondling_icon(raw)
    has_lepus = "lunar lepus" in low or "nguyệt ma" in low or "月魔兔" in raw
    has_tomb = "tomb guard" in low or "trấn mộ" in low or "镇墓兽" in raw
    has_edge = "soul edge" in low or "thế hồn" in low or "薙魂" in raw

    b_names_vi, b_names_en, b_names_zh = [], [], []
    if has_lepus:
        b_names_vi.append("Nguyệt Ma Thỏ")
        b_names_en.append("Lunar Lepus")
        b_names_zh.append("月魔兔")
    if has_tomb:
        b_names_vi.append("Trấn Mộ Thú")
        b_names_en.append("Tomb Guard")
        b_names_zh.append("镇墓兽")
    if has_edge:
        b_names_vi.append("Thế Hồn")
        b_names_en.append("Soul Edge")
        b_names_zh.append("薙魂")
    if not b_names_vi:
        b_names_vi, b_names_en, b_names_zh = ["Trấn Mộ Thú"], ["Tomb Guard"], ["镇墓兽"]

    if "seimei" in low:
        if "death" in low or "灭" in raw:
            imp = {
                "vi": "Ưu tiên 3 Ấn Ngôn Linh • Tinh + Ấn Phù Chú • Diệt",
                "en": "3x Spell: Star + Amulet: Death imprints",
                "zh": "优先 3星 + 灭术印",
            }
        else:
            imp = {
                "vi": "Ưu tiên 3 Ấn Ngôn Linh • Tinh (Khế Linh 3 Sao)",
                "en": "3x Spell: Star imprints (3-Star Bondling)",
                "zh": "优先 3星术印（三星契灵）",
            }
    elif "sonic featherstring" in low or "thần điểu" in low:
        imp = {
            "vi": "Bắt buộc 3 Ấn Cầm Nguyệt Tề Minh + tối thiểu 2 Ấn Thần Điểu Kinh Huyền",
            "en": "Requires 3x Moontune Resonance + at least 2x Sonic Featherstring imprints",
            "zh": "必备 3琴月齐鸣 + 至少2神鸟惊弦术印",
        }
    elif "1x moontune > 3x" in low or "1 齐鸣 > 3 巧韵" in raw:
        imp = {
            "vi": "Ưu tiên 1 Ấn Cầm Nguyệt Tề Minh + 3 Ấn Vịnh Thán Xảo Vận",
            "en": "Priority: 1x Moontune Resonance + 3x Elegant Chant imprints",
            "zh": "优先 1琴月齐鸣 + 3咏叹巧韵术印",
        }
    else:
        imp = {
            "vi": "Ưu tiên 3 Ấn Cầm Nguyệt Tề Minh + nhiều Ấn Vịnh Thán Xảo Vận",
            "en": "Priority: 3x Moontune Resonance + Elegant Chant imprints",
            "zh": "优先 3琴月齐鸣 + 咏叹巧韵术印",
        }

    bondling_cfg = {
        "icon_url": b_icon,
        "name": {
            "vi": " / ".join(b_names_vi),
            "en": " / ".join(b_names_en),
            "zh": " / ".join(b_names_zh),
        },
        "imprint_note": imp,
    }
    return champ, bondling_cfg


def format_skill_entry_i18n(sk: dict) -> dict:
    name_zh = sk.get("name_cn") or ""
    sum_zh = sk.get("summary_cn") or ""
    det_zh = sk.get("detail_cn") or sum_zh
    up_zh = sk.get("upgrades_cn") or []
    raw_ic = str(sk.get("icon_url", "")).rsplit("/", 1)[-1].replace(".png", "") or sk.get("skill_id", "")

    return {
        "skill_id": str(sk.get("skill_id", "")),
        "orb_cost": int(sk.get("orb_cost") or 0),
        "icon_url": f"/cdn-img/skill/{raw_ic}.png",
        "name": {
            "vi": get_tr(name_zh, "zh-CN", "vi"),
            "en": get_tr(name_zh, "zh-CN", "en"),
            "zh": name_zh,
        },
        "summary": {
            "vi": get_tr(sum_zh, "zh-CN", "vi"),
            "en": get_tr(sum_zh, "zh-CN", "en"),
            "zh": sum_zh,
        },
        "detail": {
            "vi": get_tr(det_zh, "zh-CN", "vi"),
            "en": get_tr(det_zh, "zh-CN", "en"),
            "zh": det_zh,
        },
        "upgrades": {
            "vi": [get_tr(u, "zh-CN", "vi") for u in up_zh],
            "en": [get_tr(u, "zh-CN", "en") for u in up_zh],
            "zh": list(up_zh),
        },
        "extra_skills": [
            {
                "name": {
                    "vi": get_tr(ex.get("name_cn", ""), "zh-CN", "vi"),
                    "en": get_tr(ex.get("name_cn", ""), "zh-CN", "en"),
                    "zh": ex.get("name_cn", ""),
                },
                "desc": {
                    "vi": get_tr(ex.get("desc_cn", ""), "zh-CN", "vi"),
                    "en": get_tr(ex.get("desc_cn", ""), "zh-CN", "en"),
                    "zh": ex.get("desc_cn", ""),
                },
            }
            for ex in (sk.get("extra_skills") or [])
        ],
    }


def main():
    with open(os.path.join(SCRATCH_BRAIN, "g37_heroid_list.json"), encoding="utf-8") as f:
        g37 = json.loads(f.read().strip("() ;")).get("data", {})
    with open(os.path.join(SCRATCH_BRAIN, "cbg_game_auto_config.js"), encoding="utf-8") as f:
        raw_cbg = f.read()
    cbg = json.loads(raw_cbg.split("=", 1)[1].strip().rstrip(";"))

    skills_cache_path = os.path.join(DATA_DIR, "skills_cache.json")
    with open(skills_cache_path, encoding="utf-8") as f:
        skills_cache = json.load(f)

    attrs_cache_path = os.path.join(DATA_DIR, "attrs_cache.json")
    attrs_cache = json.load(open(attrs_cache_path, encoding="utf-8")) if os.path.isfile(attrs_cache_path) else {}
    sk_awake_path = os.path.join(DATA_DIR, "skills_awake_cache.json")
    sk_awake_cache = json.load(open(sk_awake_path, encoding="utf-8")) if os.path.isfile(sk_awake_path) else {}

    # 1. Thu thập toàn bộ câu Tiếng Trung (Ngự hồn, Khế linh, Kỹ năng Trước & Sau Thức Tỉnh) & Tiếng Việt để dịch hàng loạt
    zh_pool = []
    vi_pool = []
    zh_pool.extend(collect_awake_zh_strings(sk_awake_cache))

    for row in cbg.get("yuhun_list", []):
        if row[3]:
            zh_pool.append(str(row[3]).strip())
        if row[4]:
            zh_pool.append(str(row[4]).strip())

    for qid in ("100", "101", "102", "103", "104", "105", "106", "107"):
        qr = cbg.get("qiling_list", {}).get(qid, {})
        if qr.get("desc"):
            zh_pool.append(qr["desc"].strip())
        if qr.get("remark"):
            zh_pool.append(qr["remark"].strip())

    for sk_list in skills_cache.values():
        for sk in sk_list:
            for k in ("name_cn", "summary_cn", "detail_cn"):
                if sk.get(k):
                    zh_pool.append(sk[k].strip())
            for u in sk.get("upgrades_cn") or []:
                zh_pool.append(u.strip())
            for ex in sk.get("extra_skills") or []:
                if ex.get("name_cn"):
                    zh_pool.append(ex["name_cn"].strip())
                if ex.get("desc_cn"):
                    zh_pool.append(ex["desc_cn"].strip())

    for boss in SEVEN_DAY_ENCOUNTER_BOSSES:
        teams_iter = [(bs, t) for bs in boss.buff_steps for t in bs.teams] if boss.is_ultra else [(None, t) for t in boss.normal_teams]
        if boss.is_ultra:
            for bs in boss.buff_steps:
                vi_pool.append(strip_bilingual_to_clean_vi(bs.mechanic_summary))
        for _, t in teams_iter:
            vi_pool.append(strip_bilingual_to_clean_vi(t.title))
            vi_pool.append(strip_bilingual_to_clean_vi(t.speed_axis))
            vi_pool.append(strip_bilingual_to_clean_vi(t.onmyoji_bondling))
            if t.buff_note:
                vi_pool.append(strip_bilingual_to_clean_vi(t.buff_note))
            for st in t.workflow_steps:
                vi_pool.append(strip_bilingual_to_clean_vi(st))
            for m in t.members:
                vi_pool.append(strip_bilingual_to_clean_vi(m.note))
                vi_pool.append(strip_bilingual_to_clean_vi(m.skill_lock))

    for d in DRAFT_DUEL_SHIKIGAMI_DB:
        if d.stat_check_note:
            vi_pool.append(strip_bilingual_to_clean_vi(d.stat_check_note))
        if d.why_strong_vn:
            vi_pool.append(strip_bilingual_to_clean_vi(d.why_strong_vn))

    # Chạy dịch hàng loạt song song (đã tiền xử lý thuật ngữ chuẩn Onmyoji cho cả ZH->VI/EN và VI->EN/ZH)
    batch_translate([prep_zh_for_target(x, "vi") for x in zh_pool], "zh-CN", "vi")
    batch_translate([prep_zh_for_target(x, "en") for x in zh_pool], "zh-CN", "en")
    batch_translate([prep_vi_for_target(x, "en") for x in vi_pool], "vi", "en")
    batch_translate([prep_vi_for_target(x, "zh-CN") for x in vi_pool], "vi", "zh-CN")

    # 2. Xuất 7 Boss Phùng Ma & 31 Đội Hình Đơn Ngữ
    today_boss = get_today_encounter_boss()
    encounter_usage_by_cn = {}
    encounter_bosses_out = []

    for b_idx, boss in enumerate(SEVEN_DAY_ENCOUNTER_BOSSES):
        day_i18n = DAYS_I18N[b_idx]
        b_names = BOSS_NAMES_I18N[boss.boss_key]
        cur_buff = get_scheduled_ultra_buff_step(boss, week_delta=0) if boss.is_ultra else None
        nxt_buff = get_scheduled_ultra_buff_step(boss, week_delta=1) if boss.is_ultra else None

        def serialize_team(t, buff_obj=None):
            members_out = []
            for m in t.members:
                cjk_tokens = re.findall(r"[\u3400-\u9fff·]+", m.name_vn_cn)
                cn_name = cjk_tokens[0].strip() if cjk_tokens else ""
                en_nm, vi_nm = HERO_NAMES_EN_VI.get(cn_name, (m.name_en, strip_bilingual_to_clean_vi(m.name_vn_cn)))
                soul_parsed = parse_member_souls_i18n(m.souls_en_vn)
                stats_i18n = format_stats_i18n(m.stats_246)
                note_vi = strip_bilingual_to_clean_vi(m.note)
                lock_vi = strip_bilingual_to_clean_vi(m.skill_lock)

                if cn_name:
                    encounter_usage_by_cn.setdefault(cn_name, []).append(
                        {
                            "boss_key": boss.boss_key,
                            "boss_name": b_names,
                            "day_short": day_i18n["short"],
                            "buff_key": buff_obj.buff_key if buff_obj else "normal",
                            "buff_name": BUFF_NAMES_I18N[buff_obj.buff_key] if buff_obj else {"vi": "Cố định", "en": "Standard", "zh": "常规"},
                            "souls": soul_parsed["label"],
                            "stats": stats_i18n,
                            "bvid": t.bvid,
                        }
                    )

                members_out.append(
                    {
                        "slot_num": m.slot_num,
                        "cn_key": cn_name,
                        "name": {"vi": vi_nm, "en": en_nm, "zh": cn_name or en_nm},
                        "souls": soul_parsed["label"],
                        "four_icons": soul_parsed["four_icons"],
                        "two_icons": soul_parsed["two_icons"],
                        "stats": stats_i18n,
                        "note": {
                            "vi": note_vi,
                            "en": get_tr(note_vi, "vi", "en"),
                            "zh": get_tr(note_vi, "vi", "zh-CN"),
                        },
                        "skill_lock": {
                            "vi": lock_vi,
                            "en": get_tr(lock_vi, "vi", "en"),
                            "zh": get_tr(lock_vi, "vi", "zh-CN"),
                        },
                        "avatar_url": f"/local-assets/shikigami_avatars/{m.avatar_key}.png",
                        "is_green_mark": m.slot_num == t.green_mark_slot,
                    }
                )

            t_vi = strip_bilingual_to_clean_vi(t.title)
            spd_vi = strip_bilingual_to_clean_vi(t.speed_axis)
            onm_vi = strip_bilingual_to_clean_vi(t.onmyoji_bondling)
            bnote_vi = strip_bilingual_to_clean_vi(t.buff_note)
            steps_vi = [strip_bilingual_to_clean_vi(s) for s in t.workflow_steps]

            champ_cfg, bond_cfg = parse_champion_and_bondling_i18n(t.onmyoji_bondling)

            return {
                "team_id": t.team_id,
                "score_badge": format_score_badge_i18n(t.score_tag),
                "bvid": t.bvid,
                "video_url": t.source_url,
                "author": t.author,
                "author_i18n": format_author_i18n(t.author),
                "lineup_code": t.lineup_code,
                "green_mark_slot": t.green_mark_slot,
                "bondling_icon_url": bond_cfg["icon_url"],
                "champion_setup": champ_cfg,
                "bondling_setup": bond_cfg,
                "cover_url": f"/local-assets/encounter_covers/{t.bvid}.jpg",
                "title": {"vi": t_vi, "en": get_tr(t_vi, "vi", "en"), "zh": get_tr(t_vi, "vi", "zh-CN")},
                "speed_axis": {"vi": spd_vi, "en": get_tr(spd_vi, "vi", "en"), "zh": get_tr(spd_vi, "vi", "zh-CN")},
                "onmyoji_bondling": {"vi": onm_vi, "en": get_tr(onm_vi, "vi", "en"), "zh": get_tr(onm_vi, "vi", "zh-CN")},
                "battle_steps": {
                    "vi": steps_vi,
                    "en": [get_tr(s, "vi", "en") for s in steps_vi],
                    "zh": [get_tr(s, "vi", "zh-CN") for s in steps_vi],
                },
                "members": members_out,
            }

        buffs_out = []
        if boss.is_ultra:
            for bs in boss.buff_steps:
                mech_vi = strip_bilingual_to_clean_vi(bs.mechanic_summary)
                buffs_out.append(
                    {
                        "step_num": bs.step_index,
                        "buff_key": bs.buff_key,
                        "name": BUFF_NAMES_I18N[bs.buff_key],
                        "mechanic": {
                            "vi": mech_vi,
                            "en": get_tr(mech_vi, "vi", "en"),
                            "zh": get_tr(mech_vi, "vi", "zh-CN"),
                        },
                        "medallion_url": f"/local-assets/medallions/medallion_{bs.buff_key}.png",
                        "is_this_week": bool(cur_buff and cur_buff.buff_key == bs.buff_key),
                        "is_next_week": bool(nxt_buff and nxt_buff.buff_key == bs.buff_key),
                        "teams": [serialize_team(t, bs) for t in bs.teams],
                    }
                )

        encounter_bosses_out.append(
            {
                "day_index": b_idx,
                "day_short": day_i18n["short"],
                "day_full": day_i18n["full"],
                "boss_key": boss.boss_key,
                "name": b_names,
                "is_ultra": boss.is_ultra,
                "is_today": boss.boss_key == today_boss.boss_key,
                "boss_icon_url": f"/local-assets/soul_icons/{boss.boss_key}.png",
                "this_week_buff_key": cur_buff.buff_key if cur_buff else None,
                "next_week_buff_key": nxt_buff.buff_key if nxt_buff else None,
                "buff_steps": buffs_out,
                "normal_teams": [serialize_team(t, None) for t in boss.normal_teams],
            }
        )

    # 3. Xuất 251 Thức Thần (222 Thức Thần gốc + 29 Thức Thần Liên Động Collab) + Kỹ Năng Đơn Ngữ
    draft_by_cn = {d.name_cn.strip(): d for d in DRAFT_DUEL_SHIKIGAMI_DB}
    i18n_skills_cache = {}
    for hid_k, sk_arr in skills_cache.items():
        i18n_skills_cache[hid_k] = [format_skill_entry_i18n(sk) for sk in sk_arr]

    with open(os.path.join(DATA_DIR, "i18n_skills_cache.json"), "w", encoding="utf-8") as f:
        json.dump(i18n_skills_cache, f, ensure_ascii=False, indent=2)

    x_hero_ids = {str(k) for k in cbg.get("hero_info", {}).get("x_hero", {}).keys()}
    COLLAB_ROLES = {
        563: "orb",
        605: "orb",
        310: "sustain",
        360: "sustain",
        500: "sustain",
        576: "sustain",
        582: "sustain",
        587: "sustain",
        615: "sustain",
        308: "cc_speed",
        336: "cc_speed",
        373: "cc_speed",
        564: "cc_speed",
        567: "cc_speed",
    }

    combined_heroes = {}
    for hid_str, info in g37.items():
        rarity_num = int(info.get("rarity") or 0)
        if rarity_num < 2 or int(info.get("material_type") or 0) != 0:
            continue
        cn_name = str(info.get("name") or "").strip()
        if not cn_name or "呱" in cn_name:
            continue
        combined_heroes[int(hid_str)] = {
            "name": cn_name,
            "rarity": rarity_num,
            "is_collab": hid_str in x_hero_ids,
        }

    for row in cbg.get("hero_list", []):
        if not row or len(row) < 3:
            continue
        hid_str = str(row[0]).strip()
        if hid_str not in x_hero_ids:
            continue
        rarity_num = int(row[2] or 0)
        cn_name = str(row[1] or "").strip()
        if rarity_num < 2 or not cn_name or "呱" in cn_name:
            continue
        combined_heroes[int(hid_str)] = {
            "name": cn_name,
            "rarity": rarity_num,
            "is_collab": True,
        }

    shikigami_out = []
    for hid, info in sorted(combined_heroes.items(), key=lambda kv: kv[0], reverse=True):
        rarity_num = int(info["rarity"])
        cn_name = info["name"]
        is_collab = bool(info.get("is_collab", False))
        rarity = RARITY_MAP.get(rarity_num, "SR")
        en_nm, vi_nm = HERO_NAMES_EN_VI.get(cn_name, (cn_name, cn_name))
        d_entry = draft_by_cn.get(cn_name)
        enc_uses = encounter_usage_by_cn.get(cn_name, [])

        pve_tier = (
            "T0"
            if len(enc_uses) >= 4
            else (
                "T0.5"
                if len(enc_uses) >= 1
                else ("T1" if (not is_collab and rarity in ("UR", "SP", "SSR") and hid >= 520) else "")
            )
        )
        pvp_tier = d_entry.tier if d_entry else ("T0" if (not is_collab and hid >= 595 and rarity in ("UR", "SP", "SSR")) else "")
        role_key = (
            d_entry.role
            if d_entry
            else (
                COLLAB_ROLES[hid]
                if (is_collab and hid in COLLAB_ROLES)
                else (
                    "dps"
                    if any(k in cn_name for k in ("天狗", "雪御前", "紧那罗", "天照", "阿修罗", "雪童子", "季", "平将门", "须佐", "妖刀"))
                    else (
                        "orb"
                        if any(k in cn_name for k in ("辉夜", "追月", "千姬", "座敷", "思金"))
                        else (
                            "sustain"
                            if any(k in cn_name for k in ("缘结", "食灵", "不见岳", "日和", "樱", "桃花", "匣"))
                            else (
                                "cc_speed"
                                if any(k in cn_name for k in ("伊邪那美", "言灵", "孟婆", "阎魔", "面灵气", "神无月", "卑弥呼", "妖琴"))
                                else "dps"
                            )
                        )
                    )
                )
            )
        )

        if enc_uses:
            souls_i18n = enc_uses[0]["souls"]
        elif d_entry and d_entry.best_souls_en:
            souls_i18n = parse_member_souls_i18n(d_entry.best_souls_en)["label"]
        else:
            souls_i18n = None

        if d_entry and d_entry.why_strong_vn:
            w_vi = strip_bilingual_to_clean_vi(d_entry.why_strong_vn)
            summary_i18n = {"vi": w_vi, "en": get_tr(w_vi, "vi", "en"), "zh": get_tr(w_vi, "vi", "zh-CN")}
        elif enc_uses:
            n_t = len(enc_uses)
            b0 = enc_uses[0]["boss_name"]
            summary_i18n = {
                "vi": f"Thức thần chủ chốt xuất hiện trong {n_t} đội hình Phùng Ma điểm tối đa ({b0['vi']}).",
                "en": f"Core meta Shikigami featured in {n_t} top-scoring Encounter lineups ({b0['en']}).",
                "zh": f"逢魔核心式神，登场于 {n_t} 套高分冲榜阵容（{b0['zh']}）。",
            }
        elif is_collab:
            r_obj = ROLE_I18N[role_key]
            summary_i18n = {
                "vi": f"Thức thần Liên Động (Collab) giới hạn bậc {rarity} đảm nhận vai trò {r_obj['vi']}.",
                "en": f"Limited Crossover {rarity} Shikigami specializing as {r_obj['en']}.",
                "zh": f"联动限定{rarity}阶式神，定位为{r_obj['zh']}。",
            }
        else:
            r_obj = ROLE_I18N[role_key]
            summary_i18n = {
                "vi": f"Thức thần bậc {rarity} đảm nhận vai trò {r_obj['vi']}.",
                "en": f"{rarity}-rarity Shikigami specializing as {r_obj['en']}.",
                "zh": f"{rarity}阶式神，定位为{r_obj['zh']}。",
            }

        merged_skills, awk_sk_name = build_merged_awake_skills(hid, sk_awake_cache.get(str(hid), {}), get_tr)
        if not merged_skills:
            merged_skills = i18n_skills_cache.get(str(hid), [])
        else:
            i18n_skills_cache[str(hid)] = merged_skills

        awk_block = build_awakening_info(
            rarity,
            attrs_cache.get(str(hid), {}),
            sk_awake_cache.get(str(hid), {}),
            awk_sk_name,
        )

        shikigami_out.append(
            {
                "heroid": hid,
                "rarity": rarity,
                "is_collab": is_collab,
                "role": role_key,
                "role_label": ROLE_I18N[role_key],
                "pve_tier": pve_tier,
                "pvp_tier": pvp_tier,
                "is_meta_2026": bool(pve_tier in ("T0", "T0.5") or pvp_tier in ("T0+", "T0") or (not is_collab and hid >= 590)),
                "name": {"vi": vi_nm, "en": en_nm, "zh": cn_name},
                "best_souls": souls_i18n,
                "summary": summary_i18n,
                "avatar_url": f"/cdn-img/shishen/{hid}.png",
                "full_art_url": f"/cdn-img/hero/{hid}.png",
                "awakening": awk_block,
                "skills": merged_skills,
                "encounter_teams": enc_uses[:8],
            }
        )

    with open(os.path.join(DATA_DIR, "i18n_skills_cache.json"), "w", encoding="utf-8") as f:
        json.dump(i18n_skills_cache, f, ensure_ascii=False, indent=2)

    # 4. Xuất 70 Bộ Ngự Hồn Chuẩn Xác Thủ Công 100% (Loại bỏ 8 ID rỗng không phải ngự hồn)
    BOSS_SOUL_IDS = {300050, 300051, 300052, 300053, 300054, 300077, 300091}
    souls_out = []
    for row in cbg.get("yuhun_list", []):
        sid = int(row[0])
        cn_s = str(row[1]).strip()
        b2_zh = str(row[3] or "").strip()
        e4_zh = str(row[4] or "").strip()
        if not b2_zh and not e4_zh:
            continue
        en_s, vi_s, local_k = SOUL_NAMES_EN_VI.get(cn_s, (str(row[2]).title(), str(row[2]).title(), ""))
        is_boss = sid in BOSS_SOUL_IDS or not e4_zh

        cat = (
            "boss" if is_boss
            else ("atk" if "攻击" in b2_zh
            else ("crit" if "暴击" in b2_zh
            else ("hp" if "生命" in b2_zh
            else ("def" if "防御" in b2_zh
            else ("hit" if "命中" in b2_zh
            else ("res" if "抵抗" in b2_zh else "special"))))))
        )

        local_icon_file = os.path.join(TOOL_DIR, "assets", "soul_icons", f"{local_k}.png") if local_k else ""
        icon_url = f"/local-assets/soul_icons/{local_k}.png" if (local_k and os.path.isfile(local_icon_file)) else f"/cdn-img/suit/{sid}.png"
        eff_src = e4_zh if e4_zh else b2_zh
        curated_eff = CURATED_SOUL_EFFECTS.get(sid)
        bonus_obj = SOUL_2PC_EXACT["BOSS"] if is_boss else SOUL_2PC_EXACT.get(
            b2_zh,
            {"vi": get_tr(b2_zh, "zh-CN", "vi"), "en": get_tr(b2_zh, "zh-CN", "en"), "zh": b2_zh},
        )

        souls_out.append(
            {
                "soul_id": sid,
                "category": cat,
                "category_label": SOUL_CAT_I18N[cat],
                "is_boss_soul": is_boss,
                "icon_url": icon_url,
                "name": {"vi": vi_s, "en": en_s, "zh": cn_s},
                "bonus_2pc": bonus_obj,
                "effect_4pc": {
                    "vi": curated_eff["vi"] if curated_eff else get_tr(eff_src, "zh-CN", "vi"),
                    "en": curated_eff["en"] if curated_eff else get_tr(eff_src, "zh-CN", "en"),
                    "zh": eff_src,
                },
            }
        )

    # 5. Khế Linh & Anh Kiệt Đơn Ngữ
    BONDLING_I18N = [
        ("100", "tomb_guard", {"vi": "Trấn Mộ Thú", "en": "Tomb Guard", "zh": "镇墓兽"}, {
            "vi": "Chủ lực cho hầu hết Boss Phùng Ma: Khi máu Âm Dương Sư dưới 70%, tăng vĩnh viễn 30% ST Chí Mạng toàn đội.",
            "en": "Best-in-slot for most Encounter Bosses: Permanently grants +30% CRIT DMG to all allies when Onmyoji HP drops below 70%.",
            "zh": "多数逢魔首领首选契灵：阴阳师生命低于70%时，全体友方永久提升30%暴击伤害。",
        }),
        ("105", "soul_edge", {"vi": "Thế Hồn", "en": "Soul Edge", "zh": "薙魂"}, {
            "vi": "Trấn phái Cực Địa Chấn Niệm: Đỡ sát thương chí tử cho đồng đội tối đa 3 lần và tăng 30% sát thương toàn đội trong 2 lượt.",
            "en": "Core for Ultra Namazu: Blocks lethal damage for allies up to 3 times and boosts team damage by 30% for 2 turns.",
            "zh": "极·地震鲶核心契灵：替友方抵挡致死伤害并使全体友方提升30%伤害，持续2回合。",
        }),
        ("106", "moon_rabbit", {"vi": "Nguyệt Ma Thỏ", "en": "Lunar Lepus", "zh": "月魔兔"}, {
            "vi": "Trấn phái Dạ Hoang Hồn: Tiên cơ tăng 30 Tốc cho Anh Kiệt và kéo 20% thanh hành động cho đồng đội đầu hàng sau mỗi lượt.",
            "en": "Core for Nightly Aramitama: Grants +30 SPD at battle start and pulls the frontmost ally's Move Bar by 20% after each turn.",
            "zh": "夜荒魂冲榜首选：先机提升阴阳师30点速度，回合结束后使最前端友方增加20%行动条。",
        }),
        ("101", "azure_basan", {"vi": "Hỏa Linh", "en": "Azure Basan", "zh": "火灵"}, {
            "vi": "Cấp ngay 2 Quỷ Hỏa đầu trận và gây 3 đợt sát thương toàn thể sau lượt Âm Dương Sư.",
            "en": "Generates +2 Orbs at battle start and deals 3 waves of AoE damage after the Onmyoji's turn.",
            "zh": "战斗开始获得2点鬼火，阴阳师回合结束后对全体敌方造成3次伤害。",
        }),
        ("104", "seductress", {"vi": "Châm Nữ", "en": "Seductress", "zh": "针女"}, {
            "vi": "Mỗi 5 đòn chí mạng của chủ lực công cao nhất sẽ bồi thêm sát thương chuẩn theo Tấn Công Âm Dương Sư.",
            "en": "Every 5 critical hits from your highest-ATK ally triggers bonus true damage scaling with Onmyoji ATK.",
            "zh": "攻击最高友方每造成5次暴击伤害，追加一次真实伤害。",
        }),
        ("102", "ibaraki_ball", {"vi": "Tư Cầu", "en": "Ibaraki Ball", "zh": "茨球"}, {
            "vi": "Tăng 100% Chí Mạng cho kỹ năng Âm Dương Sư và bồi thêm 150% sát thương đơn mục tiêu.",
            "en": "Grants +100% CRIT to Onmyoji skills and follows up with 150% single-target bonus damage.",
            "zh": "阴阳师施放技能提升100%暴击，对单体目标追加150%伤害。",
        }),
        ("107", "foxfire", {"vi": "Hồ Hỏa", "en": "Foxfire", "zh": "狐火"}, {
            "vi": "Tăng 30% Chính Xác và triệu hồi Linh Hồ tấn công toàn thể sau mỗi 2 lượt hành động.",
            "en": "Increases Effect HIT by 30% and summons a Spirit Fox AoE attack every 2 Onmyoji turns.",
            "zh": "效果命中提升30%，行动2回合后召唤灵狐攻击敌方全体。",
        }),
        ("103", "kuro", {"vi": "Tiểu Hắc", "en": "Little Kuro", "zh": "小黑"}, {
            "vi": "Tăng 5% Vàng nhận trong Thám Hiểm và tự hồi 12% Máu kèm 30% Thủ cho đồng đội thấp máu nhất.",
            "en": "Boosts Exploration coin gain by 5% and heals the lowest-HP ally for 12% Max HP with +30% DEF.",
            "zh": "探索金币获取提升5%，回合结束后治疗生命最低的友方并提升30%防御。",
        }),
    ]
    qiling_raw = cbg.get("qiling_list", {})
    bondlings_out = []
    for qid, b_key, b_names, b_usage in BONDLING_I18N:
        qr = qiling_raw.get(qid, {})
        d_zh = (qr.get("desc") or "").strip()
        r_zh = (qr.get("remark") or "").strip()
        cur_b = CURATED_BONDLING_EFFECTS.get(qid)
        bondlings_out.append(
            {
                "id": qid,
                "icon_url": f"/local-assets/bondling_icons/{b_key}.png",
                "name": b_names,
                "stat_bonus": {
                    "vi": "Tăng 75% chỉ số thuộc tính cộng thêm cho Âm Dương Sư.",
                    "en": "Increases Onmyoji stat bonus inheritance by 75%.",
                    "zh": r_zh,
                },
                "effect": {
                    "vi": cur_b["vi"] if cur_b else get_tr(d_zh, "zh-CN", "vi"),
                    "en": cur_b["en"] if cur_b else get_tr(d_zh, "zh-CN", "en"),
                    "zh": d_zh,
                },
                "usage": b_usage,
            }
        )

    champions_out = [
        {
            "key": "fujiwara",
            "spd": 142,
            "avatar_url": "/assets/champions/ingame_skills/O7a.jpg",
            "name": {"vi": "Đằng Nguyên Đạo Trường", "en": "Fujiwara no Michinaga", "zh": "藤原道长"},
            "role": {"vi": "Anh Kiệt Âm Luật PvE Số 1", "en": "Top PvE Melody Champion", "zh": "逢魔第一英杰"},
            "skills": [
                CHAMPION_SKILL_DEFS["moontune"],
                CHAMPION_SKILL_DEFS["elegant_chant"],
                CHAMPION_SKILL_DEFS["sonic_feather"],
                CHAMPION_SKILL_DEFS["rhythm_mastery"],
                CHAMPION_SKILL_DEFS["dream_echoes"],
            ],
            "unequip_skill": CHAMPION_SKILL_DEFS["harmonious_tuning"],
            "active": {
                "vi": "Vịnh Thán Xảo Vận Cấp 5 + Cầm Nguyệt Tề Minh Cấp 5 / Thần Điểu Kinh Huyền Cấp 5",
                "en": "Elegant Chant Lv.5 + Moontune Resonance Lv.5 / Sonic Featherstring Lv.5",
                "zh": "咏叹巧韵 Lv.5 + 琴月齐鸣 Lv.5 / 神鸟惊弦 Lv.5",
            },
            "passive": {
                "vi": "Chư Luật Tinh Thông Cấp 5–6 (Cường hóa sát thương Âm Luật)",
                "en": "Rhythm Mastery Lv.5–6 (Amplifies Melody damage)",
                "zh": "诸律精通 Lv.5–6（提升音律伤害）",
            },
            "warning": {
                "vi": "Bắt buộc tháo kỹ năng bị động hồi máu Điều Luật Nhuận Tâm khi đi cùng Y Tà Na Mỹ để không đẩy máu chủ lực vượt ngưỡng.",
                "en": "Must unequip the healing passive Harmonious Tuning in low-HP Izanami setups so your carry stays below the HP threshold.",
                "zh": "搭配伊邪那美控血阵容时，务必卸下回血被动「调律润心」，避免抬高主C血线。",
            },
        },
        {
            "key": "yorimitsu",
            "spd": 142,
            "avatar_url": "/assets/champions/ingame_skills/O5a.jpg",
            "name": {"vi": "Nguyên Lại Quang", "en": "Minamoto no Yorimitsu", "zh": "源赖光"},
            "role": {"vi": "Anh Kiệt Sốc Sát Thương Tốc Chiến", "en": "Burst & Turn-Advance Champion", "zh": "爆发速刷英杰"},
            "skills": [
                CHAMPION_SKILL_DEFS["yori_heaven"],
                CHAMPION_SKILL_DEFS["yori_blood"],
                CHAMPION_SKILL_DEFS["yori_demon"],
                CHAMPION_SKILL_DEFS["yori_fearless"],
            ],
            "unequip_skill": None,
            "active": {
                "vi": "Thiên Kiếm + Huyết Chi Khế / Quỷ Thần Chi Sách",
                "en": "Heavenly Blade + Blood Pact / Weaponized Demon",
                "zh": "天剑 + 血之契 / 鬼神之策",
            },
            "passive": {
                "vi": "Vô Úy (Tăng mạnh ST Chí Mạng cho chủ lực)",
                "en": "Fearless (Boosts carry CRIT DMG)",
                "zh": "无畏（强化主力暴击伤害）",
            },
            "warning": {
                "vi": "Phù hợp nhất cho các bài đánh nhanh Ngự Hồn, Phá Kết Giới và săn Boss ngày ít lượt.",
                "en": "Optimal for fast Soul farming, Realm Raid cleaves, and short burst boss encounters.",
                "zh": "最适合魂土速刷、结界突破与短线爆发副本。",
            },
        },
        {
            "key": "seimei",
            "spd": 128,
            "avatar_url": "/assets/champions/ingame_skills/O1a.jpg",
            "name": {"vi": "An Bội Tình Minh", "en": "Abe no Seimei", "zh": "安倍晴明"},
            "role": {"vi": "Âm Dương Sư Chuẩn Mực Công Thủ", "en": "Classic Damage & Barrier Onmyoji", "zh": "经典增伤阴阳师"},
            "skills": [
                CHAMPION_SKILL_DEFS["seimei_star"],
                CHAMPION_SKILL_DEFS["seimei_bind"],
                CHAMPION_SKILL_DEFS["seimei_death"],
                CHAMPION_SKILL_DEFS["seimei_dragon"],
            ],
            "unequip_skill": None,
            "active": {
                "vi": "Ngôn Linh • Tinh (+30% sát thương) + Ngôn Linh • Phược / Phù Chú • Diệt",
                "en": "Spell: Star (+30% DMG) + Spell: Bind / Amulet: Death",
                "zh": "言灵·星（30%增伤）+ 言灵·缚 / 符咒·灭",
            },
            "passive": {
                "vi": "Lôi Đế Chiêu Lai",
                "en": "Divine Lightning Counter",
                "zh": "雷帝召来",
            },
            "warning": {
                "vi": "Trấn phái Quỷ Linh Ca Kỹ 200M+ & Lung Xa 4500 Điểm (Tốc 128 đi ngay sau Sửu Thời Chi Nữ 131).",
                "en": "Core for 200M+ Ghostly Songstress & 4500-Pt Oboroguruma (SPD 128 acting right after Ushi no Toki 131).",
                "zh": "鬼灵歌伎2亿+与胧车4500分阵容核心（128速紧接131速丑女施放星与缚/灭）。",
            },
        },
    ]

    # 6. Draft Duel, Demon Duel & PvP Đơn Ngữ
    draft_out = []
    for d in DRAFT_DUEL_SHIKIGAMI_DB:
        en_nm, vi_nm = HERO_NAMES_EN_VI.get(d.name_cn.strip(), (d.name_en, d.name_vn))
        w_vi = strip_bilingual_to_clean_vi(d.why_strong_vn)
        st_vi = strip_bilingual_to_clean_vi(d.stat_check_note)
        souls_p = parse_member_souls_i18n(d.best_souls_en)["label"] if d.best_souls_en else None
        draft_out.append(
            {
                "key": d.key,
                "cn_key": d.name_cn.strip(),
                "rarity": "SSR" if d.name_cn.strip() == "雪御前" else d.rarity,
                "tier": d.tier,
                "role": d.role,
                "role_label": ROLE_I18N.get(d.role, ROLE_I18N["dps"]),
                "base_score": d.base_score,
                "ai_iq": d.ai_iq,
                "orb_cost": d.orb_cost,
                "is_trap": bool(d.tier == "T2_TRAP" or d.auto_ai_hazard),
                "name": {"vi": vi_nm, "en": en_nm, "zh": d.name_cn.strip()},
                "best_souls": souls_p,
                "stat_note": {"vi": st_vi, "en": get_tr(st_vi, "vi", "en"), "zh": get_tr(st_vi, "vi", "zh-CN")} if st_vi else None,
                "analysis": {"vi": w_vi, "en": get_tr(w_vi, "vi", "en"), "zh": get_tr(w_vi, "vi", "zh-CN")},
            }
        )

    DEMON_TITLES_I18N = {
        "torrid": {"vi": "Liệt Hỏa 6 • Săn Mặt Trời", "en": "6 Torrid • Sun-Hunting General", "zh": "六灼炎 · 猎日将军"},
        "fox_spirit": {"vi": "Hồ Linh 6 • Cát Diệp Chủ Lực", "en": "6 Fox Spirit • Kuzunoha Carry", "zh": "六狐灵 · 葛叶核心"},
        "frost": {"vi": "Hàn Sương 6 • Tuyết Ngự Tiền", "en": "6 Frost • Yuki Gozen Freeze", "zh": "六寒霜 · 雪御前"},
        "mt_oe": {"vi": "Đại Giang Sơn 6 • Cường Thể", "en": "6 Mt. Oe • Strong Body Brawlers", "zh": "六大江山 · 强身狂战"},
        "underworld": {"vi": "Âm Giới 6 • Triệu Hồi Diêm Ma", "en": "6 Underworld • Enma Summon", "zh": "六冥界 · 阎魔召唤"},
        "mt_septem": {"vi": "Thất Giác Sơn 6 • Hiệp Chiến", "en": "6 Mt. Septem • Follow-Up Volley", "zh": "六七角山 · 协战追击"},
        "arakawa": {"vi": "Hoang Xuyên 6 • Hồi Âm", "en": "6 Arakawa • Echoes Burst", "zh": "六荒川 · 回响爆发"},
        "heian_kyo": {"vi": "Bình An Kinh 6 • Liên Kích", "en": "6 Heian-Kyo • Tempo Strike", "zh": "六平安京 · 速攻连击"},
        "sealand": {"vi": "Hải Quốc 6 • Hộ Giáp Đại Nhạc", "en": "6 Sealand • Otakemaru Armor", "zh": "六海国 · 大岳丸重甲"},
    }
    en_lower_to_hero = {v[0].lower(): (k, v[0], v[1]) for k, v in HERO_NAMES_EN_VI.items()}
    en_lower_to_hero["lavaforged fukengaku"] = ("云间不见岳", "Cloudpeak Fukengaku", "Vân Gian Bất Kiến Nhạc")
    en_lower_to_hero["yuki"] = ("雪童子", "Yuki", "Tuyết Đồng Tử")
    en_lower_to_hero["komatsu"] = ("小松丸", "Komatsumaru", "Tiểu Tùng Hoàn")
    en_lower_to_hero["uminocho"] = ("灵海蝶", "Reikaicho", "Linh Hải Điệp")

    demon_out = []
    for skey, st in DEMON_DUEL_STRATEGIES.items():
        if skey == "auto_lineup":
            continue
        t_i18n = DEMON_TITLES_I18N.get(skey, {"vi": st.short_vn, "en": st.preset_title_en, "zh": st.preset_title_en})
        units_out = []
        for uk in st.roster_units:
            sp = SHIKIGAMI_CATALOG.get(uk)
            if not sp:
                continue
            cn_u, en_u, vi_u = en_lower_to_hero.get(sp.display_en.lower(), (sp.display_en, sp.display_en, sp.display_en))
            souls_u = parse_member_souls_i18n(" / ".join(sp.best_souls[:3]))["label"]
            units_out.append(
                {
                    "cn_key": cn_u,
                    "cost": sp.cost,
                    "is_core": uk in st.core_shikigami,
                    "name": {"vi": vi_u, "en": en_u, "zh": cn_u},
                    "row": (
                        {"vi": "Hàng Trước", "en": "Front Row", "zh": "前排"}
                        if sp.row == "front"
                        else {"vi": "Hàng Sau", "en": "Back Row", "zh": "后排"}
                    ),
                    "souls": souls_u,
                }
            )
        demon_out.append(
            {
                "key": skey,
                "preset_code": st.preset_title_en,
                "title": t_i18n,
                "units": units_out,
            }
        )

    pvp_out = [
        {
            "id": "pvp_auto_surf",
            "badge": {"vi": "T0 TỰ ĐỘNG • TỶ LỆ THẮNG ~68%", "en": "T0 FULL AUTO • ~68% WINRATE", "zh": "T0 全自动挂机 · 胜率 ~68%"},
            "title": {
                "vi": "Đội Hình Tự Động Leo Danh Sĩ 8 Sao Công Thủ Toàn Diện",
                "en": "Balanced Auto-Climb to Celebrity 8-Star Lineup",
                "zh": "攻守兼备全自动上名士8星阵容",
            },
            "style": {
                "vi": "Tự động hoàn toàn từ Bậc 6 lên Danh Sĩ 8 Sao • Âm Dương Sư: Tình Minh",
                "en": "Hands-free Auto from Tier 6 to Celebrity 8-Star • Onmyoji: Seimei",
                "zh": "六段至名士全程自动挂机 · 阴阳师：晴明",
            },
            "video_bvid": "BV1k3S4zWEY5",
            "video_url": "https://www.bilibili.com/video/BV1k3S4zWEY5/",
            "summary": {
                "vi": "Cát Diệp cấp Hợp Thủ bảo vệ cả đội khỏi sốc sát thương lượt đầu, Kình Tịch Thiên Cơ duy trì Khiên cùng Quỷ Hỏa, Bình Tướng Môn và Ngôn Linh ép sân liên tục.",
                "en": "Kuzunoha grants Co-Guard immunity against turn-1 cleave, Senhime Resurgent sustains Shields and Orbs, while Taira no Masakado and Kotodama dominate tempo.",
                "zh": "葛叶提供合守免疫首轮爆发，鲸汐千姬维持护盾与鬼火，平将门配合言灵压制全场节奏。",
            },
            "units": [
                {"cn": "葛叶", "souls": "Fortune Cat / Soultaker", "stats": "SPD / ATK% / CRIT DMG"},
                {"cn": "鲸汐千姬", "souls": "Azure Basan / Sea Sprite", "stats": "SPD / HP% / CRIT"},
                {"cn": "平将门", "souls": "Shadow / Sea Moon Fire Jade", "stats": "SPD / ATK% / CRIT DMG"},
                {"cn": "言灵", "souls": "Temptress / Dawn Fairy", "stats": "SPD / EFF HIT / HP%"},
                {"cn": "禅心云外镜", "souls": "Fortune Cat / Merrow", "stats": "SPD / DEF% / HP%"},
            ],
        },
        {
            "id": "pvp_shiranui_counter",
            "badge": {"vi": "T0 PHẢN CÔNG • KHẮC CHẾ TỐC CAO", "en": "T0 COUNTER • ANTI-CLEAVE", "zh": "T0 后手反打 · 克制一速"},
            "title": {
                "vi": "Đội Hình Bất Tri Hỏa Đa Động Phổ Công Không Tốn Lửa",
                "en": "Zero-Orb Shiranui Normal-Attack Counter Lineup",
                "zh": "离吞葛零火普攻多动反打阵容",
            },
            "style": {
                "vi": "Thủ phản công miễn nhiễm khóa lửa • Anh Kiệt: Nguyên Lại Quang",
                "en": "Zero-Orb bruiser counter immune to Orb denial • Champion: Yorimitsu",
                "zh": "不吃鬼火无视控火 · 英杰：源赖光",
            },
            "video_bvid": "BV1iUhJ6FEP9",
            "video_url": "https://www.bilibili.com/video/BV1iUhJ6FEP9/",
            "summary": {
                "vi": "Không phụ thuộc Quỷ Hỏa nên khắc chế hoàn toàn Ngôn Linh; đối phương càng hành động nhiều lượt thì Thần Khải Hoang nổ thiên thạch ngoài lượt càng mạnh.",
                "en": "Completely independent of Orbs, countering Kotodama; the more turns enemies take, the harder Divine Prophet Susabi punishes with out-of-turn meteors.",
                "zh": "完全不依赖鬼火克制言灵，敌方行动越频繁，神启荒回合外星爆惩罚越致命。",
            },
            "units": [
                {"cn": "不知火", "souls": "Jizo Statue / Sea Sprite", "stats": "HP% / HP% / CRIT"},
                {"cn": "鬼王酒吞童子", "souls": "Fortune Cat / Merrow", "stats": "SPD / HP% / HP%"},
                {"cn": "葛叶", "souls": "Kyokotsu / Scarlet", "stats": "SPD / ATK% / CRIT DMG"},
                {"cn": "笼梦祸津神", "souls": "Sea Sprite / Soul Edge", "stats": "SPD / HP% / HP%"},
                {"cn": "神启荒", "souls": "Fenikkusu / Shadow", "stats": "ATK% / ATK% / CRIT DMG"},
            ],
        },
        {
            "id": "pvp_amaterasu_cleave",
            "badge": {"vi": "T0.5 TỐC CHIẾN • DỌN BÀN 15 GIÂY", "en": "T0.5 SPEED CLEAVE • 15S CLEAR", "zh": "T0.5 一速双拉 · 15秒速推"},
            "title": {
                "vi": "Đội Hình Tốc 1 Song Kéo Thiên Chiếu & Bình Tướng Môn",
                "en": "Double-Pull Amaterasu & Masakado Speed Cleave",
                "zh": "面镰双拉天照平将门一波流",
            },
            "style": {
                "vi": "Cướp Tốc 1 dứt điểm trong 1 lượt • Âm Dương Sư: Thần Nhạc",
                "en": "Turn-1 speed opener for rapid weekly wins • Onmyoji: Kagura",
                "zh": "抢一速首轮清场速刷周胜 · 阴阳师：神乐",
            },
            "video_bvid": "BV1k3S4zWEY5",
            "video_url": "https://www.bilibili.com/video/BV1k3S4zWEY5/",
            "summary": {
                "vi": "Lựa chọn nhanh nhất để hoàn thành 20 trận thắng tuần hoặc bứt tốc lên 3000 điểm khi sở hữu bộ Tán kiện Tốc 1 cao.",
                "en": "Fastest option for clearing 20 weekly wins or sprinting to 3000 score when you have a high-SPD broken opener set.",
                "zh": "拥有高一速散件时，速刷每周20胜与冲刺3000分效率最高的阵容。",
            },
            "units": [
                {"cn": "空相面灵气", "souls": "Broken Set", "stats": "SPD / HP% / HP%"},
                {"cn": "神无月", "souls": "Azure Basan", "stats": "SPD / HP% / HP%"},
                {"cn": "因幡辉夜姬", "souls": "Sea Sprite", "stats": "SPD / HP% / CRIT DMG"},
                {"cn": "天照", "souls": "Sea Moon Fire Jade + Ghostly Songstress", "stats": "ATK% / ATK% / CRIT DMG"},
                {"cn": "平将门", "souls": "Watcher / Kyokotsu", "stats": "ATK% / ATK% / CRIT DMG"},
            ],
        },
    ]
    for p in pvp_out:
        u_fmt = []
        for u in p["units"]:
            en_u, vi_u = HERO_NAMES_EN_VI.get(u["cn"], (u["cn"], u["cn"]))
            u_fmt.append(
                {
                    "cn_key": u["cn"],
                    "name": {"vi": vi_u, "en": en_u, "zh": u["cn"]},
                    "souls": parse_member_souls_i18n(u["souls"])["label"],
                    "stats": format_stats_i18n(u["stats"]),
                }
            )
        p["units"] = u_fmt

    build_hero_bonds_system(
        shikigami_out,
        souls_out,
        bondlings_out,
        encounter_bosses_out,
        pvp_out,
        SHIKIGAMI_CATALOG,
        en_lower_to_hero,
    )
    cg_videos_out = build_cg_archive_i18n(shikigami_out)

    schedules_i18n = {
        "duel": {
            "vi": "19:00 – 11:59",
            "en": "07:00 – 23:59",
            "zh": "07:00 – 23:59",
        },
        "encounter": {
            "vi": "05:00 – 11:59",
            "en": "17:00 – 23:59",
            "zh": "17:00 – 23:59",
        },
        "draft": {
            "vi": "T2–T6: 06:00–11:59 • T7–CN: 21:00–11:59",
            "en": "Mon–Fri: 18:00–23:59 • Sat–Sun: 09:00–23:59",
            "zh": "周一至五 18:00–23:59 • 周末 09:00–23:59",
        },
        "demon": {
            "vi": "24/7",
            "en": "24/7",
            "zh": "24/7",
        },
    }

    hub_i18n = {
        "version": "2026.12",
        "counts": {
            "shikigami": len(shikigami_out),
            "collab": sum(1 for x in shikigami_out if x.get("is_collab")),
            "souls": len(souls_out),
            "videos": 31,
            "cg_videos": len(cg_videos_out),
            "draft": len(draft_out),
            "demon": len(demon_out),
        },
        "schedules": schedules_i18n,
        "encounter_bosses": encounter_bosses_out,
        "shikigami": shikigami_out,
        "souls": souls_out,
        "bondlings": bondlings_out,
        "champions": champions_out,
        "draft_duel": draft_out,
        "demon_duel": demon_out,
        "pvp_archetypes": pvp_out,
        "cg_videos": cg_videos_out,
    }

    # KIỂM ĐỊNH NGHIÊM NGẶT: Đảm bảo 0% chữ Hán lọt vào bất kỳ trường 'vi' hoặc 'en' nào, và 0% dấu Tiếng Việt lọt vào 'en' hoặc 'zh'!
    cjk_leaks = []
    vi_leaks_in_en = []

    def audit_node(node, path=""):
        if isinstance(node, dict):
            if set(node.keys()) == {"vi", "en", "zh"}:
                for lg in ("vi", "en"):
                    val = node[lg]
                    vals = val if isinstance(val, list) else [val]
                    for item in vals:
                        if isinstance(item, str) and CJK_RE.search(item):
                            cjk_leaks.append((path + "." + lg, item))
                for lg in ("en", "zh"):
                    val = node[lg]
                    vals = val if isinstance(val, list) else [val]
                    for item in vals:
                        if isinstance(item, str) and VI_DIACRITIC_RE.search(item):
                            vi_leaks_in_en.append((path + "." + lg, item))
                return
            for k, v in node.items():
                if k in ("cn_key", "author"):
                    continue
                audit_node(v, f"{path}.{k}")
        elif isinstance(node, list):
            for idx, v in enumerate(node):
                audit_node(v, f"{path}[{idx}]")

    audit_node(hub_i18n)
    print(f"AUDIT: CJK leaks in VI/EN = {len(cjk_leaks)} | VI diacritic leaks in EN/ZH = {len(vi_leaks_in_en)}")
    if cjk_leaks:
        for p, s in cjk_leaks[:10]:
            print("  CJK LEAK:", p, s)
    if vi_leaks_in_en:
        for p, s in vi_leaks_in_en[:10]:
            print("  VI LEAK:", p, s)

    out_path = os.path.join(DATA_DIR, "hub_i18n.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(hub_i18n, f, ensure_ascii=False, indent=2)
    print(f"SAVED {out_path} ({os.path.getsize(out_path) // 1024} KB)")


if __name__ == "__main__":
    main()
