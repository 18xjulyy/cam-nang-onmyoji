# -*- coding: utf-8 -*-
"""
Lightweight Sequential Section-by-Section 1080p Vietsub Hardsub Masking & Typesetting Runner
(`vietsub_section_runner.py`) for Cẩm Nang Onmyoji.

User Requirements Enforced (`pro_v3_orig_names`):
1. Lightweight Sequential Execution (`cho nhẹ máy`, `từng phần một`):
   - Processes strictly ONE video at a time (`max_workers=1`) and ONE section per invocation (`--section=PhungMa`, etc.).
   - Runs at Windows `BELOW_NORMAL_PRIORITY_CLASS` (`0x00004000`) with max 2 CPU threads (`OMP_NUM_THREADS=2`,
     FFmpeg `-threads 2`) so the PC stays cool, quiet, and 100% responsive for daily use / gaming.
2. Zero Song Lyrics (`không dịch lời nhạc`):
   - Multi-layer Audio + OCR Anti-Lyrics Gate:
     * Video-level ASR commentary check: if <20% (or <2) of Whisper segments contain Onmyoji gameplay/hero/soul/tactical
       vocabulary, the audio track is classified as BGM music/song and 100% of ASR cues are discarded.
     * Segment-window lyric filter: blocks music symbols (`♪`, `作词`, `作曲`, `演唱`...), poetic pop-lyric vocabulary,
       and isolated vocal BGM lines during silent narrator gaps; also blocks burned-in KTV/music-player lyrics in OCR.
3. Keep Original Shikigami & Onmyoji Names (`giữ nguyên tên thức thần gốc`, e.g. `思金神 -> Omoikane`, `葛叶 -> Kuzunoha`,
   `卑弥呼 -> Himiko`, `须佐之男 -> Susanoo`, `天照 -> Amaterasu`, `纺愿缘结神 -> SP Enmusubi`...):
   - Uses authentic original Japanese/Global names for all 251 Shikigami + Onmyoji masters across both translated
     Chinese captions/voiceover AND curated tactical HUD notes (never Sino-Vietnamese like "Tư Kim Thần").
4. Studio 1920x1080 Hardsub Overlay + In-Place Google Drive Update + Immediate Temp File Deletion.
"""

import ctypes
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time

# Cap math/ONNX threads to 2 BEFORE importing numpy/torch/onnxruntime so CPU stays super light!
os.environ["OMP_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"
os.environ["OPENBLAS_NUM_THREADS"] = "2"
os.environ["NUMEXPR_NUM_THREADS"] = "2"

# Lower current Python process priority to BELOW_NORMAL on Windows for zero UI/gaming lag
if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
    except Exception:
        pass

import av  # noqa: E402
import cv2  # noqa: E402
import imageio_ffmpeg  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402
from PIL import ImageFont  # noqa: E402

try:
    cv2.setNumThreads(2)
except Exception:
    pass
try:
    torch.set_num_threads(2)
except Exception:
    pass

_TORCH_LIB = os.path.join(os.path.dirname(torch.__file__), "lib")
os.environ["PATH"] = _TORCH_LIB + os.pathsep + os.environ.get("PATH", "")
if hasattr(os, "add_dll_directory") and os.path.isdir(_TORCH_LIB):
    os.add_dll_directory(_TORCH_LIB)

from faster_whisper import WhisperModel  # noqa: E402
from rapidocr_onnxruntime import RapidOCR  # noqa: E402

WEB_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(WEB_ROOT, "scripts")
DATA_DIR = os.path.join(WEB_ROOT, "data")
sys.path.insert(0, SCRIPTS_DIR)

import build_i18n_database as bid  # noqa: E402

HUB_JSON = os.path.join(WEB_ROOT, "public", "data", "hub_i18n.json")
KIRIN_JSON = os.path.join(WEB_ROOT, "public", "data", "guild_kirin_i18n.json")
RIFT_JSON = os.path.join(WEB_ROOT, "public", "data", "rift_bosses_i18n.json")
DEFENSE_JSON = os.path.join(WEB_ROOT, "public", "data", "boss_defense_i18n.json")
BILI_MANIFEST_PATH = os.path.join(DATA_DIR, "drive_bilibili_vietsub_manifest.json")

TEMP_SEQ_DIR = os.path.join(
    r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch",
    "tmp_vietsub_light_seq",
)

BELOW_NORMAL_FLAG = 0x00004000 if os.name == "nt" else 0
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
YTDLP_EXE = shutil.which("yt-dlp") or r"C:\Users\Admin\AppData\Local\Programs\Python\Python312\Scripts\yt-dlp.EXE"
GDRIVE_CMD = shutil.which("gdrive") or "gdrive"
FONT_BOLD_PATH = (
    r"C:\Windows\Fonts\segoeuib.ttf"
    if os.path.isfile(r"C:\Windows\Fonts\segoeuib.ttf")
    else r"C:\Windows\Fonts\arialbd.ttf"
)
ASS_FONT_NAME = "Segoe UI" if "segoeuib" in FONT_BOLD_PATH.lower() else "Arial"

CJK_RE = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u9fff\uf900-\ufaff]")
ZH_CHAR_RE = re.compile(r"[\u3400-\u9fff]")

# ==============================================================================
# 1. ORIGINAL SHIKIGAMI & ONMYOJI NAMES (Omoikane, Kuzunoha, Himiko, Susanoo...)
# ==============================================================================

# Clean SP/UR original Japanese/Global names without awkward English adjectives
SP_UR_CLEAN_ORIGINAL_OVERRIDES = {
    "大天狗·高天铁羽": "UR Ootengu",
    "妖刀姬·绯夜猎刃": "UR Yoto Hime",
    "笼梦祸津神": "SP Magatsuhi",
    "百羽凤凰火": "SP Hououka",
    "天火命铃彦姬": "SP Suzuhikohime",
    "蚀月吸血姬": "SP Vampira",
    "灼华桃花妖": "SP Momo",
    "梦山白藏主": "SP Hakuzosu",
    "梦引蝴蝶精": "SP Butterfly",
    "妙主九命猫": "SP Kyuumei Neko",
    "云间不见岳": "SP Fukengaku",
    "时曜泷夜叉姬": "SP Takiyashahime",
    "晴思日和坊": "SP Hiyoribo",
    "瑶音紧那罗": "SP Kinnara",
    "神酿星熊童子": "SP Hoshiguma",
    "心友犬神": "SP Inugami",
    "遥念烟烟罗": "SP Enenra",
    "龙吟铃鹿御前": "SP Suzuka Gozen",
    "晨晖惠比寿": "SP Ebisu",
    "福悦座敷童子": "SP Zashiki",
    "鲸汐千姬": "SP Senhime",
    "本真三尾狐": "SP Mio",
    "渺念萤草": "SP Kusa",
    "纺愿缘结神": "SP Enmusubi",
    "寻森小鹿男": "SP Shishio",
    "修罗鬼童丸": "SP Kidomaru",
    "流光追月神": "SP Oitsuki",
    "禅心云外镜": "SP Ungaikyo",
    "神启荒": "SP Susabi",
    "心狩鬼女红叶": "SP Momiji",
    "大夜摩天阎魔": "SP Enma",
    "神堕八岐大蛇": "SP Orochi",
    "梦寻山兔": "SP Yamausagi",
    "因幡辉夜姬": "Inaba Kaguya",
    "绘世花鸟卷": "SP Hana",
    "空相面灵气": "SP Menreiki",
    "蝉冰雪女": "SP Yuki Onna",
    "夜溟彼岸花": "SP Higanbana",
    "初翎山风": "SP Yamakaze",
    "麓铭大岳丸": "SP Otakemaru",
    "待宵姑获鸟": "SP Ubume",
    "缚骨清姬": "SP Kiyohime",
    "浮世青行灯": "SP Aoandon",
    "聆海金鱼姬": "SP Kingyo",
    "天剑韧心鬼切": "SP Onikiri",
    "鬼王酒吞童子": "SP Shuten Doji",
    "烬天玉藻前": "SP Tamamonomae",
    "骁浪荒川之主": "SP Arakawa",
    "御怨般若": "SP Hannya",
    "赤影妖刀姬": "SP Yoto Hime",
    "苍风一目连": "SP Ichimokuren",
    "稻荷神御馔津": "SP Miketsu",
    "炼狱茨木童子": "SP Ibaraki Doji",
    "少羽大天狗": "SP Ootengu",
    "蝴蝶精": "Kochosei",
    "兵俑": "Samurai X",
    "妖琴师": "Maestro",
    "书翁": "Bukkuman",
    "追月神": "Oitsuki",
    "丑时之女": "Ushi no Toki",
    "蝎女": "Sasori",
    "思金神": "Omoikane",
}


def build_original_hero_maps() -> tuple[dict[str, str], list[tuple[str, str]]]:
    """
    Returns:
      1) zh_to_orig: Chinese Shikigami name -> Original Japanese/Global name (e.g. '思金神' -> 'Omoikane')
      2) vi_to_orig_pairs: Sorted longest-first (Sino-Vietnamese name -> Original name) to convert
         any Vietnamese metadata strings so 0 Sino-Vietnamese Shikigami names appear anywhere.
    """
    zh_to_orig: dict[str, str] = {}
    vi_to_orig: dict[str, str] = {}

    # Exclude single-syllable or soul/boss-colliding Sino-Vietnamese words from blind substring replacement
    ambiguous_vi_words = {"Hoang", "Quý", "Lung", "Giác", "Dịch", "Huân", "Chậm", "Hoang Khô Lâu", "Ngôn Linh"}
    for zh_k, (en_nm, vi_nm) in bid.HERO_NAMES_EN_VI.items():
        orig = SP_UR_CLEAN_ORIGINAL_OVERRIDES.get(zh_k, en_nm)
        zh_to_orig[zh_k] = orig
        if vi_nm and vi_nm != orig and vi_nm not in ambiguous_vi_words:
            vi_to_orig[vi_nm] = orig

    # Common shortened Sino-Vietnamese forms used in team titles & notes
    extra_vi_aliases = {
        "Tư Kim Trần": "Omoikane",
        "Tư Kim Thần": "Omoikane",
        "Phường Nguyện Duyên Kết Thần": "SP Enmusubi",
        "Phường Nguyện Duyên": "SP Enmusubi",
        "SP Duyên Kết Thần": "SP Enmusubi",
        "SP Duyên": "SP Enmusubi",
        "Vân Gian Bất Kiến Nhạc": "SP Fukengaku",
        "Vân Gian": "SP Fukengaku",
        "Nhân Phiên Huy Dạ Cơ": "Inaba Kaguya",
        "Nhân Phiên Huy Dạ": "Inaba Kaguya",
        "Nhân Phiên": "Inaba Kaguya",
        "Dao Âm Khẩn Na La": "SP Kinnara",
        "SP Khẩn Na La": "SP Kinnara",
        "Kình Tịch Thiên Cơ": "SP Senhime",
        "SP Thiên Cơ": "SP Senhime",
        "Lộc Minh Đại Nhạc Hoàn": "SP Otakemaru",
        "Lộc Minh": "SP Otakemaru",
        "Quỷ Vương Tửu Thôn Đồng Tử": "SP Shuten Doji",
        "Quỷ Vương Tửu Thôn": "SP Shuten Doji",
        "Long Ngâm Linh Lộc Ngự Tiền": "SP Suzuka Gozen",
        "Long Ngâm Linh Lộc": "SP Suzuka Gozen",
        "Thần Huy Huệ Bỉ Thọ": "SP Ebisu",
        "Tâm Thú Quỷ Nữ Hồng Diệp": "SP Momiji",
        "Tâm Thú Hồng Diệp": "SP Momiji",
        "Không Tướng Diện Linh Khí": "SP Menreiki",
        "Phược Cốt Thanh Cơ": "SP Kiyohime",
        "Lưu Quang Truy Nguyệt Thần": "SP Oitsuki",
        "Lưu Quang Truy Nguyệt": "SP Oitsuki",
        "Tẫn Thiên Ngọc Tảo Tiền": "SP Tamamonomae",
        "Thời Diệu Lung Dạ Xoa Cơ": "SP Takiyashahime",
        "Lung Mộng Họa Tân Thần": "SP Magatsuhi",
        "SR Bọ Cạp Hiến Tế 2★": "Sasori 2★",
        "Bọ Cạp Chưa Thức Tỉnh": "Sasori chưa Thức Tỉnh",
        "Bọ Cạp 2★": "Sasori 2★",
        "An Bội Tình Minh": "Seimei",
        "Tình Minh": "Seimei",
        "Thần Nhạc": "Kagura",
        "Nguyên Bác Nhã": "Hiromasa",
        "Bác Nhã": "Hiromasa",
        "Bát Bách Tỳ Khâu Ni": "Yao Bikuni",
        "Nguyên Lại Quang": "Yorimitsu",
        "Đằng Nguyên Đạo Trường": "Fujiwara",
        "Đằng Nguyên": "Fujiwara",
    }
    vi_to_orig.update(extra_vi_aliases)
    vi_pairs = sorted(vi_to_orig.items(), key=lambda kv: len(kv[0]), reverse=True)
    return (zh_to_orig, vi_pairs)


ZH_HERO_TO_ORIG, VI_HERO_TO_ORIG_PAIRS = build_original_hero_maps()


def convert_vi_text_to_orig_hero_names(s: str) -> str:
    if not s:
        return ""
    # Temporarily shield Soul/Boss/Skill terms that share tokens with Shikigami names
    shields = [
        ("Cực Hoang Khô Lâu", "__SH_CHKL__"),
        ("Hoang Khô Lâu", "__SH_HKL__"),
        ("Dạ Hoang Hồn", "__SH_DHH__"),
        ("Lung Xa", "__SH_LX__"),
        ("Ngôn Linh: Tinh", "__SH_NLT__"),
        ("Ngôn Linh: Diệt", "__SH_NLD__"),
        ("Ngôn Linh: Sinh", "__SH_NLS__"),
        ("Ngôn Linh: Thủ", "__SH_NLTH__"),
        ("Ngôn Linh Tinh", "__SH_NLT__"),
        ("Ngôn Linh Phược", "__SH_NLP__"),
    ]
    for src_t, tok in shields:
        s = s.replace(src_t, tok)
    for vi_nm, orig_nm in VI_HERO_TO_ORIG_PAIRS:
        if vi_nm in s:
            s = s.replace(vi_nm, orig_nm)
    restore_map = {
        "__SH_CHKL__": "Cực Hoang Khô Lâu",
        "__SH_HKL__": "Hoang Khô Lâu",
        "__SH_DHH__": "Dạ Hoang Hồn",
        "__SH_LX__": "Lung Xa",
        "__SH_NLT__": "Ngôn Linh: Tinh",
        "__SH_NLD__": "Ngôn Linh: Diệt",
        "__SH_NLS__": "Ngôn Linh: Sinh",
        "__SH_NLTH__": "Ngôn Linh: Thủ",
        "__SH_NLP__": "Ngôn Linh: Phược",
    }
    for tok, dst_t in restore_map.items():
        s = s.replace(tok, dst_t)
    return s


# ==============================================================================
# 2. MULTI-LAYER ANTI-SONG-LYRICS ENGINE (`không dịch lời nhạc`)
# ==============================================================================

MUSIC_META_MARKERS = (
    "♪", "♫", "♬", "♩", "作词", "作曲", "编曲", "演唱", "混音", "母带", "吉他", "贝斯",
    "歌词", "纯音乐", "伴奏", "前奏", "间奏", "副歌", "原唱", "翻唱", "录音", "制作人",
    "Music", "Lyrics", "Vocal", "LRC",
)

POETIC_LYRIC_WORDS = (
    "温柔", "寂寞", "孤独", "眼泪", "泪水", "哭泣", "思念", "想念", "拥抱", "亲吻",
    "回忆", "爱情", "爱过", "深爱", "恋人", "心碎", "心动", "星辰", "星空", "大海",
    "岁月", "青春", "彷徨", "流浪", "飞翔", "翅膀", "梦里", "梦境", "风吹", "雨落",
    "花开", "花落", "月光", "阳光", "夕阳", "黎明", "黄昏", "永恒", "永远", "一辈子",
    "来生", "红尘", "人间", "悲伤", "忧伤", "幸福", "微笑", "告别", "离别", "重逢",
    "守候", "远方", "故乡", "姑娘", "誓言", "诺言", "呼吸", "心跳", "爱你", "想你",
    "等你", "放手", "转身", "擦肩", "执着", "眷恋", "惆怅", "沧桑", "彼岸花开",
)

# Strong Onmyoji gameplay / build / boss / operation anchors
GAMEPLAY_ANCHOR_TERMS = tuple(
    set(
        [k for k in ZH_HERO_TO_ORIG.keys() if len(k) >= 2]
        + [k for k in bid.SOUL_NAMES_EN_VI.keys() if len(k) >= 2]
        + [
            "阴阳师", "式神", "御魂", "契灵", "御灵", "晴明", "神乐", "源赖光", "博雅", "比丘尼",
            "速度", "一速", "二速", "三速", "尾速", "配速", "超星", "吃星", "暴击", "爆伤", "暴伤",
            "满暴", "面板", "攻击", "生命", "防御", "命中", "抵抗", "阵容", "技能", "二技能", "三技能",
            "普攻", "妖术", "疾风", "绿标", "红标", "主标", "标记", "鬼火", "愿力", "拉条", "增伤",
            "伤害", "4400", "4500", "满分", "出分", "登顶", "冲榜", "挂机", "自动", "手动", "操作",
            "阶段", "回合", "开局", "小怪", "首领", "副将", "精英", "草人", "合守", "下潜", "镜像",
            "真话", "假话", "花魁", "侍女", "魅惑", "麒麟", "退治", "暗域", "逢魔", "歌伎", "蜃气楼",
            "荒骷髅", "地震鲶", "土蜘蛛", "胧车", "夜荒魂", "斗魂", "狂风", "咒术", "猛火", "疾行",
            "巧劲", "易碎", "替换", "下位", "觉醒", "未觉醒", "不觉醒", "献祭", "散件", "狂荒", "狂土",
            "海荒", "隐荒", "镇土", "镇荒", "兵荒", "伤荒", "涂荒", "大缘", "小缘", "那美", "因幡",
            "云岳", "麓丸", "鬼吞", "酒吞", "丑女", "小袖", "空面", "缚姬", "茨球", "小黑", "阵容码",
        ]
    )
)

COMMENTARY_GRAMMAR_HINTS = (
    "我们", "这里", "然后", "接着", "注意", "如果", "直接", "点击", "选择", "切换",
    "锁定", "第一", "第二", "第三", "最后", "可以", "需要", "建议", "大家", "这套",
    "这个", "之后", "时候", "即可", "就行", "打法", "流程", "配置", "面板",
)


def has_gameplay_anchor(txt: str) -> bool:
    if not txt:
        return False
    if re.search(r"\d{2,}", txt):  # Speed/damage/score/percentage numbers like 128, 175, 4500, 70%
        return True
    return any(k in txt for k in GAMEPLAY_ANCHOR_TERMS)


def is_song_lyric_text(txt: str) -> bool:
    if not txt:
        return True
    if any(m in txt for m in MUSIC_META_MARKERS):
        return True
    if has_gameplay_anchor(txt):
        return False
    if any(pw in txt for pw in POETIC_LYRIC_WORDS):
        return True
    return False


# ==============================================================================
# 3. SHORTHAND REWRITES & PROPER NOUN GLOSSARY (WITH ORIGINAL HERO NAMES!)
# ==============================================================================

OCR_TYPO_FIXES = [
    ("宾界小鬼", "冥界小鬼"),
    ("冥界小思", "冥界小鬼"),
    ("情落珈百璃", "惰落珈百璃"),
    ("顶号一", "顶号→"),
    ("取消战斗一重新", "取消战斗→重新"),
    ("战斗一重新", "战斗→重新"),
    ("登录一", "登录→"),
]

ZH_IDIOM_REWRITES = [
    # Multi-hero lineup abbreviations
    ("美惠须因吞", "伊邪那美、晨晖惠比寿、须佐之男、因幡辉夜姬、鬼王酒吞童子"),
    ("美惠照因吞", "伊邪那美、晨晖惠比寿、天照、因幡辉夜姬、鬼王酒吞童子"),
    ("千帝蝎", "千姬、帝释天、蝎女"),
    ("追美丑食缘猫", "流光追月神、伊邪那美、丑时之女、食灵、缘结神、猫川"),
    ("封美丑食缘猫", "封阳君、伊邪那美、丑时之女、食灵、缘结神、猫川"),
    ("千缘美照因", "千姬、纺愿缘结神、伊邪那美、天照、因幡辉夜姬"),
    ("平神美缘岳", "平将门、神无月、伊邪那美、纺愿缘结神、云间不见岳"),
    ("葛神美缘岳", "葛叶、神无月、伊邪那美、纺愿缘结神、云间不见岳"),
    ("空食帝叶千", "空相面灵气、食灵、帝释天、心狩鬼女红叶、鲸汐千姬"),
    ("空食帝蝎叶因", "空相面灵气、食灵、帝释天、蝎女、心狩鬼女红叶、因幡辉夜姬"),
    ("离吞吞", "不知火与双酒吞童子"),
    ("离吞食", "不知火、酒吞童子、食灵"),
    ("惠吞", "晨晖惠比寿与鬼王酒吞童子"),
    ("美照", "伊邪那美与天照"),
    ("美须", "伊邪那美与须佐之男"),
    ("因岳", "因幡辉夜姬与不见岳"),
    ("缘岳", "纺愿缘结神与不见岳"),
    # Operation locks & target marks
    ("绿标", "，绿标标记"),
    ("红标", "，红标标记"),
    ("左标", "，标记左侧"),
    ("右标", "，标记右侧"),
    ("主标", "，主标记"),
    ("草人连boss", "草人连接首领"),
    ("草人连本体", "草人连接首领本体"),
    ("锁二技能", "锁定二技能，"),
    ("锁2技能", "锁定二技能，"),
    ("锁三技能", "锁定三技能，"),
    ("锁3技能", "锁定三技能，"),
    ("锁二", "锁定二技能，"),
    ("锁2", "锁定二技能，"),
    ("锁三", "锁定三技能，"),
    ("锁3", "锁定三技能，"),
    ("锁妖术", "锁定妖术，"),
    ("切妖术", "切换为妖术，"),
    ("锁疾风", "锁定疾风，"),
    ("锁星", "锁定言灵星，"),
    ("锁灭", "锁定言灵灭，"),
    ("星灭", "带言灵星与言灵灭"),
    ("生灭", "带言灵生与言灵灭"),
    ("星盾", "带言灵星与言灵守"),
    ("锁普攻", "锁定普通攻击，"),
    ("切普攻", "切换为普通攻击，"),
    ("开普攻", "开启普通攻击，"),
    # Phùng Ma & Guild Boss mechanics
    ("打完只有", "打完总伤害只有"),
    ("大退不消耗次数", "退出游戏重进不会消耗挑战次数"),
    ("大退重打", "退出游戏重进并重新挑战"),
    ("大退重进", "退出游戏重进"),
    ("大退", "退出游戏重进"),
    ("凹小麒麟给输出御魂", "反复重进挑选合适的小麒麟来给主力提供御魂加成"),
    ("凹小麒麟", "反复重进挑选合适的小麒麟"),
    ("直接顶号", "直接用另一设备登录挤下当前账号"),
    ("顶号", "用另一设备登录挤下当前账号"),
    ("点取消战斗", "点击取消战斗"),
    ("除了输出", "除了主力输出式神之外，"),
    ("给输出", "给主力输出式神"),
    ("人多快寮", "人数多打得快的公会"),
    ("快寮", "打得快的公会"),
    ("顺位寮", "前排大公会"),
    ("阴阳寮", "公会"),
    ("寮友", "公会成员"),
    ("协战位", "公会协战借用位"),
    ("协战", "公会协战"),
    ("通用阵容打法", "通用阵容与打法"),
    ("视频最后有阵容图片码", "视频最后附有阵容图与阵容预设码"),
    ("阵容图片码", "阵容图与阵容预设码"),
    ("图片码", "阵容图与阵容预设码"),
    ("阵容码", "阵容预设码"),
    ("算不出", "无法自动配出"),
    ("算不出来", "无法自动配出"),
    ("然后再算御魂", "然后再自动计算御魂"),
    ("算御魂", "自动计算御魂"),
    ("可散件", "可以带散件御魂"),
    ("带散件", "佩戴散件御魂"),
    ("下位替代", "可替换方案"),
    ("上位替代", "更优替换方案"),
    ("全自动挂机", "全程自动挂机"),
    ("挂机", "自动挂机"),
    ("早班车", "đội xe sớm"),
    ("晚班车", "đội xe muộn"),
    ("登顶", "đạt Top 1"),
    ("满分", "4500 điểm tối đa"),
    ("超星", "速度大于128"),
    ("吃星", "吃到言灵星加成"),
    ("一速", "第一速度"),
    ("二速", "第二速度"),
    ("三速", "第三速度"),
    ("四速", "第四速度"),
    ("五速", "第五速度"),
    ("尾速", "最低速度"),
    ("一攻", "攻击最高"),
    ("二攻", "攻击第二"),
    ("献祭位", "低血量献祭辅助"),
    ("献祭", "阵亡献祭"),
    ("不觉醒", "未觉醒"),
    ("满技能", "技能满级"),
    ("二号机", "第二只同名式神"),
]

# Proper Terms Dictionary -> Shikigami & Masters in ORIGINAL NAMES, Souls/Bosses/Skills in Vietnamese!
EXACT_PROPER_TERMS = [
    # Phùng Ma 7 Ngày Bosses & Weekly Mutation Buffs
    ("极·蜃气楼", "Cực Thận Khí Lâu"),
    ("极蜃气楼", "Cực Thận Khí Lâu"),
    ("极·荒骷髅", "Cực Hoang Khô Lâu"),
    ("极荒骷髅", "Cực Hoang Khô Lâu"),
    ("极·地震鲶", "Cực Địa Chấn Niệm"),
    ("极地震鲶", "Cực Địa Chấn Niệm"),
    ("极·土蜘蛛", "Cực Thổ Tri Thù"),
    ("极土蜘蛛", "Cực Thổ Tri Thù"),
    ("鬼灵歌伎", "Quỷ Linh Ca Kỹ"),
    ("夜荒魂", "Dạ Hoang Hồn"),
    ("异变·斗魂", "Buff Đấu Hồn"),
    ("异变·狂风", "Buff Cuồng Phong"),
    ("异变·咒术", "Buff Chú Thuật"),
    ("异变·猛火", "Buff Mạnh Hỏa"),
    ("异变·疾行", "Buff Tật Hành"),
    ("异变·巧劲", "Buff Xảo Kình"),
    ("异变·易碎", "Buff Dễ Vỡ"),
    ("秘宝小纸人", "Giấy Nhỏ Kho Báu"),
    ("三印土", "3 Ấn Thổ"),
    ("3印土", "3 Ấn Thổ"),
    ("合守", "Hợp Thủ"),
    # Guild Bosses
    ("水火风雷麒麟", "Thủy • Hỏa • Phong • Lôi Kỳ Lân"),
    ("水火风麒麟", "Thủy • Hỏa • Phong Kỳ Lân"),
    ("火风麒麟", "Hỏa • Phong Kỳ Lân"),
    ("水麒麟", "Thủy Kỳ Lân"),
    ("火麒麟", "Hỏa Kỳ Lân"),
    ("风麒麟", "Phong Kỳ Lân"),
    ("雷麒麟", "Lôi Kỳ Lân"),
    ("小麒麟", "Tiểu Kỳ Lân"),
    ("狩猎战麒麟", "Săn Kỳ Lân"),
    ("狩猎战", "Săn Kỳ Lân"),
    ("麒麟", "Kỳ Lân"),
    ("首领退治", "Boss Defense"),
    ("冥界小鬼", "Minh Giới Tiểu Quỷ"),
    ("黑白包子", "Hắc Bạch Bao Tử"),
    ("黑包子", "Hắc Bao Tử"),
    ("白包子", "Bạch Bao Tử"),
    ("铁鼠", "Thiết Thử"),
    ("年兽", "Niên Thú"),
    ("狭间暗域", "Hiệp Gian Ám Vực"),
    ("暗神龙", "Ám Thần Long"),
    ("暗孔雀", "Ám Khổng Tước"),
    ("暗白藏主", "Ám Bạch Tạng Chủ"),
    ("暗黑豹", "Ám Hắc Báo"),
    # Soul 4+2 combos (Vietnamese)
    ("狂骨荒骷髅", "Cuồng Cốt + Hoang Khô Lâu"),
    ("狂骨土蜘蛛", "Cuồng Cốt + Thổ Tri Thù"),
    ("狂骨歌伎", "Cuồng Cốt + Ca Kỹ"),
    ("破势荒骷髅", "Phá Thế + Hoang Khô Lâu"),
    ("海月荒骷髅", "Hải Nguyệt + Hoang Khô Lâu"),
    ("海月火玉", "Hải Nguyệt Hỏa Ngọc"),
    ("隐念荒骷髅", "Ẩn Niệm + Hoang Khô Lâu"),
    ("隐念土蜘蛛", "Ẩn Niệm + Thổ Tri Thù"),
    ("镇墓兽土蜘蛛", "Trấn Mộ Thú + Thổ Tri Thù"),
    ("镇墓兽荒骷髅", "Trấn Mộ Thú + Hoang Khô Lâu"),
    ("兵主部荒骷髅", "Binh Chủ Bộ + Hoang Khô Lâu"),
    ("伤魂鸟荒骷髅", "Thương Hồn Điểu + Hoang Khô Lâu"),
    ("伤魂鸟土蜘蛛", "Thương Hồn Điểu + Thổ Tri Thù"),
    ("涂佛荒骷髅", "Đồ Phật + Hoang Khô Lâu"),
    ("火灵蜃气楼", "Hỏa Linh + Thận Khí Lâu"),
    ("招财蜃气楼", "Chiêu Tài + Thận Khí Lâu"),
    ("遗念火", "Di Niệm Hỏa"),
    ("钓瓶火", "Điếu Bình Hỏa"),
    ("狂荒", "Cuồng Cốt + Hoang Khô Lâu"),
    ("狂土", "Cuồng Cốt + Thổ Tri Thù"),
    ("狂歌", "Cuồng Cốt + Ca Kỹ"),
    ("破荒", "Phá Thế + Hoang Khô Lâu"),
    ("海荒", "Hải Nguyệt + Hoang Khô Lâu"),
    ("海土", "Hải Nguyệt + Thổ Tri Thù"),
    ("海歌", "Hải Nguyệt + Ca Kỹ"),
    ("隐荒", "Ẩn Niệm + Hoang Khô Lâu"),
    ("隐土", "Ẩn Niệm + Thổ Tri Thù"),
    ("隐歌", "Ẩn Niệm + Ca Kỹ"),
    ("镇土", "Trấn Mộ Thú + Thổ Tri Thù"),
    ("镇荒", "Trấn Mộ Thú + Hoang Khô Lâu"),
    ("兵荒", "Binh Chủ Bộ + Hoang Khô Lâu"),
    ("兵土", "Binh Chủ Bộ + Thổ Tri Thù"),
    ("伤荒", "Thương Hồn Điểu + Hoang Khô Lâu"),
    ("伤土", "Thương Hồn Điểu + Thổ Tri Thù"),
    ("心荒", "Tâm Nhãn + Hoang Khô Lâu"),
    ("针歌", "Châm Nữ + Ca Kỹ"),
    ("涂荒", "Đồ Phật + Hoang Khô Lâu"),
    ("散件御魂", "Ngự Hồn Set Lẻ"),
    ("散件", "Set Lẻ"),
    # Stat slot combos
    ("攻攻爆伤", "Công/Công/STCM"),
    ("攻攻暴伤", "Công/Công/STCM"),
    ("攻攻爆", "Công/Công/STCM"),
    ("攻攻暴", "Công/Công/Chí Mạng"),
    ("速攻爆", "Tốc/Công/STCM"),
    ("速攻暴", "Tốc/Công/Chí Mạng"),
    ("速攻攻", "Tốc/Công/Công"),
    ("速攻生", "Tốc/Công/Máu"),
    ("速命生", "Tốc/Chính Xác/Máu"),
    ("速命攻", "Tốc/Chính Xác/Công"),
    ("速生生", "Tốc/Máu/Máu"),
    ("速生暴", "Tốc/Máu/Chí Mạng"),
    ("生生暴", "Máu/Máu/Chí Mạng"),
    ("生生生", "Máu/Máu/Máu"),
    ("防防防", "Thủ/Thủ/Thủ"),
    ("速防防", "Tốc/Thủ/Thủ"),
    ("攻攻攻", "Công/Công/Công"),
    # Shikigami Chinese nicknames -> ORIGINAL SHIKIGAMI NAMES!
    ("SP缘结神", "SP Enmusubi"),
    ("sp缘结神", "SP Enmusubi"),
    ("SP缘", "SP Enmusubi"),
    ("sp缘", "SP Enmusubi"),
    ("大缘", "SP Enmusubi"),
    ("小缘", "Enmusubi"),
    ("SP不见岳", "SP Fukengaku"),
    ("sp不见岳", "SP Fukengaku"),
    ("SP岳", "SP Fukengaku"),
    ("sp岳", "SP Fukengaku"),
    ("云岳", "SP Fukengaku"),
    ("SP千姬", "SP Senhime"),
    ("sp千姬", "SP Senhime"),
    ("SP千", "SP Senhime"),
    ("sp千", "SP Senhime"),
    ("鲸千", "SP Senhime"),
    ("SP紧那罗", "SP Kinnara"),
    ("sp紧那罗", "SP Kinnara"),
    ("SP紧", "SP Kinnara"),
    ("sp紧", "SP Kinnara"),
    ("音紧", "SP Kinnara"),
    ("SP惠比寿", "SP Ebisu"),
    ("sp惠比寿", "SP Ebisu"),
    ("SP老头", "SP Ebisu"),
    ("sp老头", "SP Ebisu"),
    ("老头", "Ebisu"),
    ("SP铃鹿", "SP Suzuka Gozen"),
    ("sp铃鹿", "SP Suzuka Gozen"),
    ("大铃鹿", "SP Suzuka Gozen"),
    ("龙铃", "SP Suzuka Gozen"),
    ("0617", "Suzuka Gozen"),
    ("SP红叶", "SP Momiji"),
    ("sp红叶", "SP Momiji"),
    ("叶王", "SP Momiji"),
    ("SP清姬", "SP Kiyohime"),
    ("sp清姬", "SP Kiyohime"),
    ("缚姬", "SP Kiyohime"),
    ("腹肌", "SP Kiyohime"),
    ("SP追月", "SP Oitsuki"),
    ("sp追月", "SP Oitsuki"),
    ("流追", "SP Oitsuki"),
    ("SP面", "SP Menreiki"),
    ("sp面", "SP Menreiki"),
    ("空面", "SP Menreiki"),
    ("一线目", "SP Menreiki"),
    ("SP辉夜", "Inaba Kaguya"),
    ("sp辉夜", "Inaba Kaguya"),
    ("因幡", "Inaba Kaguya"),
    ("大辉夜", "Inaba Kaguya"),
    ("SP花鸟", "SP Hana"),
    ("绘卷", "SP Hana"),
    ("SP大岳丸", "SP Otakemaru"),
    ("麓丸", "SP Otakemaru"),
    ("大舅妈", "SP Tamamonomae"),
    ("烬玉", "SP Tamamonomae"),
    ("大舅", "Tamamonomae"),
    ("茶几", "Takiyashahime"),
    ("SP茶几", "SP Takiyashahime"),
    ("sp茶几", "SP Takiyashahime"),
    ("鬼王酒吞", "SP Shuten Doji"),
    ("鬼吞", "SP Shuten Doji"),
    ("酒吞", "Shuten Doji"),
    ("那美", "Izanami"),
    ("美妈", "Izanami"),
    ("须佐", "Susanoo"),
    ("电电", "Susanoo"),
    ("丑女", "Ushi no Toki"),
    ("小袖", "Kosode no Te"),
    ("阿离", "Shiranui"),
    ("大蛇", "Orochi"),
    ("思金神", "Omoikane"),
    # Onmyoji Masters (Original Global/JP names) & Skills
    ("八百比丘尼", "Yao Bikuni"),
    ("源赖光", "Yorimitsu"),
    ("藤原道长", "Fujiwara"),
    ("晴明", "Seimei"),
    ("神乐", "Kagura"),
    ("源博雅", "Hiromasa"),
    ("博雅", "Hiromasa"),
    ("言灵星", "Ngôn Linh: Tinh"),
    ("言灵灭", "Ngôn Linh: Diệt"),
    ("言灵生", "Ngôn Linh: Sinh"),
    ("言灵守", "Ngôn Linh: Thủ"),
    ("疾风", "Tật Phong"),
    ("天下布武", "Thiên Hạ Bố Vũ"),
    ("鬼神之策", "Quỷ Thần Chi Sách"),
    ("镇墓兽契灵", "Khế Linh Trấn Mộ Thú"),
    ("火灵契灵", "Khế Linh Hỏa Linh"),
    ("茨球", "Khế Linh Tư Cầu"),
    ("小黑", "Khế Linh Tiểu Hắc"),
    ("月魔兔", "Khế Linh Nguyệt Ma Thỏ"),
    ("针女契灵", "Khế Linh Châm Nữ"),
    ("契灵", "Khế Linh"),
    ("阵容预设码", "Mã Đội Hình"),
    ("阵容助手", "Trợ Lý Đội Hình"),
    ("绿标标记", "Đánh Dấu Xanh"),
    ("红标标记", "Đánh Dấu Đỏ"),
    ("普通攻击", "Đánh Thường"),
    ("普攻", "Đánh Thường"),
    ("二技能", "Kỹ Năng 2"),
    ("三技能", "Kỹ Năng 3"),
    ("满暴击", "100% Chí Mạng"),
    ("满暴", "100% Chí Mạng"),
    ("取消战斗", "Hủy trận đấu"),
    ("草人", "Rối Rơm"),
]


def _build_master_terms_with_orig_heroes() -> list[tuple[str, str]]:
    combined: dict[str, str] = {}
    # 1. All 78 Souls -> Vietnamese Soul names
    for zh_k, (_, vi_nm, _) in bid.SOUL_NAMES_EN_VI.items():
        if len(zh_k) >= 2:
            combined[zh_k] = vi_nm
    # 2. All 251 Shikigami -> ORIGINAL JAPANESE / GLOBAL NAMES (e.g. 思金神 -> Omoikane)!
    for zh_k, orig_nm in ZH_HERO_TO_ORIG.items():
        if len(zh_k) >= 2:
            combined[zh_k] = orig_nm
    # 3. Explicit shorthands & mechanics (override e.g. 荒骷髅 soul/boss before UR hero if standalone, keep soul combo exact)
    for zh_k, target_v in EXACT_PROPER_TERMS:
        combined[zh_k] = target_v
    combined["荒骷髅"] = "Hoang Khô Lâu"
    return sorted(combined.items(), key=lambda kv: len(kv[0]), reverse=True)


MASTER_PROPER_TERMS = _build_master_terms_with_orig_heroes()

SOUL_PANEL_STAT_MAP = {
    "攻击": "Tấn Công",
    "生命": "Máu",
    "防御": "Phòng Thủ",
    "速度": "Tốc Độ",
    "暴击": "Chí Mạng",
    "暴击伤害": "ST Chí Mạng",
    "效果命中": "Chính Xác",
    "效果抵抗": "Kháng",
}

PROMO_AND_WATERMARK_SUBSTRINGS = (
    "bilibili", "哔哩哔哩", "一键三连", "点赞", "投币", "点关注", "关注不迷路",
    "点个关注", "不定时更新", "随缘更新", "感谢观看", "谢谢观看", "下期再见",
    "珈百璃", "天真·珈", "陈小包", "阵容菌", "蓬莱山辉夜", "输出吞", "金刚武神兽",
    "Subtitles", "Thank you",
) + MUSIC_META_MARKERS

MARQUEE_BROADCAST_SUBSTRINGS = (
    "属目！", "金光灿灿", "抽签中获得", "退治已开启", "被禁言", "遇见大人", "萌山遇妖记", "契约书",
)

EXACT_HUD_CHROME_IGNORE = {
    "自动", "准备", "退治", "退治详情", "阴阳术", "式神录", "战报", "集结", "进场", "击破",
    "同服", "满", "备战", "普攻", "妖术", "妖术贰", "妖术叁", "当前成绩", "挑战成功", "战斗胜利",
    "鬼火获得", "造成伤害增加", "行动提前", "驱散", "封印", "抵抗", "免疫", "吸收", "护盾",
    "回合", "行动条", "伤害统计", "点击屏幕继续", "点击式神区域进行配置", "排行榜", "奖励",
    "队伍预设", "最高伤害造成者", "最高伤害造成者:", "最高伤害造成者：", "设置成功",
    "寮境", "装扮", "神社", "祈愿", "结界", "寮信息", "互动", "动作", "结界突破",
}

HUD_COUNTER_RE = re.compile(
    r"^(挑战人数|我的伤害|人数|队伍|分组|默认分组|道馆|魂土|极蜃气楼|突破进度|前往挑战|奖励剩余|Lv\.?|S\d+|\d+号).*$"
)


# ==============================================================================
# 4. ALL-SECTION CATALOG LOADER (PhungMa, SanKyLan, AmVuc, BossDefense, DauKy)
# ==============================================================================

def collect_all_sections_catalog() -> list[dict]:
    hub = json.load(open(HUB_JSON, encoding="utf-8"))
    kirin = json.load(open(KIRIN_JSON, encoding="utf-8"))
    rift = json.load(open(RIFT_JSON, encoding="utf-8"))
    defense = json.load(open(DEFENSE_JSON, encoding="utf-8"))

    by_bvid: dict[str, dict] = {}

    def register(bvid: str, category: str, section_vi: str, boss_cn: str, team_obj: dict, mechanic_vi: str = ""):
        if not bvid or bvid in by_bvid:
            return
        raw_title_vi = ((team_obj.get("title") or {}).get("vi") or section_vi).strip()
        # Strip trailing "(BV1...)" from display banner and convert all hero names to original names!
        raw_title_vi = re.sub(r"\s*\(BV[0-9A-Za-z]+\)\s*$", "", raw_title_vi).strip()
        title_vi = convert_vi_text_to_orig_hero_names(raw_title_vi)
        speed_vi = convert_vi_text_to_orig_hero_names(((team_obj.get("speed_axis") or {}).get("vi") or "").strip())
        mechanic_clean = convert_vi_text_to_orig_hero_names(mechanic_vi)

        champ = team_obj.get("champion_setup") or {}
        champ_nm = convert_vi_text_to_orig_hero_names(((champ.get("name") or {}).get("vi") or "").strip())
        champ_sk = ", ".join(
            convert_vi_text_to_orig_hero_names(((sk.get("name") or {}).get("vi") or "").strip())
            for sk in (champ.get("skills") or [])
            if ((sk.get("name") or {}).get("vi") or "").strip()
        )

        member_tips = []
        team_heroes_zh_orig: list[tuple[str, str]] = []
        for mem in (team_obj.get("members") or [])[:6]:
            nm_zh = ((mem.get("name") or {}).get("zh") or "").strip()
            nm_en = ((mem.get("name") or {}).get("en") or "").strip()
            nm_vi = ((mem.get("name") or {}).get("vi") or "").strip()
            orig_nm = ZH_HERO_TO_ORIG.get(nm_zh) or convert_vi_text_to_orig_hero_names(nm_vi) or nm_en
            sl_vi = convert_vi_text_to_orig_hero_names(((mem.get("souls") or {}).get("vi") or "").strip())
            st_vi = convert_vi_text_to_orig_hero_names(((mem.get("stats") or {}).get("vi") or "").strip())
            nt_vi = convert_vi_text_to_orig_hero_names(((mem.get("note") or {}).get("vi") or "").strip())
            if nm_zh and orig_nm and len(nm_zh) >= 2:
                team_heroes_zh_orig.append((nm_zh, orig_nm))
            if orig_nm:
                line = f"{orig_nm}: {sl_vi}" + (f" ({st_vi})" if st_vi else "") + (f" — {nt_vi}" if nt_vi else "")
                member_tips.append(line[:128])

        by_bvid[bvid] = {
            "bvid": bvid,
            "category": category,
            "section_vi": convert_vi_text_to_orig_hero_names(section_vi),
            "boss_cn": boss_cn,
            "title_vi": title_vi,
            "speed_vi": speed_vi,
            "champ_vi": f"{champ_nm} ({champ_sk})" if (champ_nm and champ_sk) else champ_nm,
            "mechanic_vi": mechanic_clean,
            "member_tips": member_tips,
            "team_heroes_zh_orig": team_heroes_zh_orig,
        }

    # 1. Phùng Ma 7 Ngày (31 videos)
    for b in hub.get("encounter_bosses", []):
        b_vi = ((b.get("name") or {}).get("vi") or "Phùng Ma").strip()
        b_cn = ((b.get("name") or {}).get("zh") or "逢魔之时").strip()
        for t in b.get("normal_teams", []):
            register(t.get("bvid", ""), "PhungMa", f"Phùng Ma • {b_vi}", b_cn, t)
        for s in b.get("buff_steps", []):
            bf_vi = ((s.get("name") or {}).get("vi") or "").strip()
            bf_desc = ((s.get("desc") or {}).get("vi") or "").strip()
            for t in s.get("teams", []):
                register(t.get("bvid", ""), "PhungMa", f"Phùng Ma • {b_vi} ({bf_vi})", b_cn, t, bf_desc)

    # 2. Săn Kỳ Lân (14 videos)
    for r in kirin.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Săn Kỳ Lân").strip()
        r_cn = r.get("boss_cn") or "狩猎战麒麟"
        for m in r.get("modes", []):
            for st in m.get("stages", []):
                mech = ((st.get("mechanic_note") or {}).get("vi") or "").strip()
                register((st.get("team") or {}).get("bvid", ""), "SanKyLan", f"Săn Kỳ Lân • {r_vi}", r_cn, st.get("team") or {}, mech)

    # 3. Hiệp Gian Ám Vực (14 videos)
    rank_vi_map = {"chief": "Thủ Lĩnh", "deputy": "Phó Tướng", "elite": "Tinh Anh"}
    for r in rift.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Hiệp Gian Ám Vực").strip()
        r_cn = ((r.get("short_name") or {}).get("zh") or "狭间暗域").strip()
        for m in r.get("modes", []):
            rk = rank_vi_map.get(m.get("rift_rank", ""), ((m.get("badge") or {}).get("vi") or "").strip())
            sec_label = f"Ám Vực • {r_vi}" + (f" ({rk})" if rk else "")
            for st in m.get("stages", []):
                mech = ((st.get("mechanic_note") or {}).get("vi") or "").strip()
                register((st.get("team") or {}).get("bvid", ""), "AmVuc", sec_label, r_cn, st.get("team") or {}, mech)

    # 4. Boss Defense (6 videos)
    for r in defense.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Boss Defense").strip()
        r_cn = r.get("boss_cn") or "首领退治"
        for m in r.get("modes", []):
            for st in m.get("stages", []):
                mech = ((st.get("mechanic_note") or {}).get("vi") or "").strip()
                register((st.get("team") or {}).get("bvid", ""), "BossDefense", f"Boss Defense • {r_vi}", f"首领退治 {r_cn}", st.get("team") or {}, mech)

    # 5. Đấu Kỹ (2 videos)
    for a in hub.get("pvp_archetypes", []):
        bv = a.get("video_bvid", "")
        if bv and bv not in by_bvid:
            a_vi = convert_vi_text_to_orig_hero_names(((a.get("title") or {}).get("vi") or "Đấu Kỹ").strip())
            sum_vi = convert_vi_text_to_orig_hero_names(((a.get("summary") or {}).get("vi") or "").strip())
            tips = []
            for u in (a.get("units") or [])[:5]:
                uzh = ((u.get("name") or {}).get("zh") or "").strip()
                uvi = ((u.get("name") or {}).get("vi") or "").strip()
                unm = ZH_HERO_TO_ORIG.get(uzh) or convert_vi_text_to_orig_hero_names(uvi)
                usl = convert_vi_text_to_orig_hero_names(((u.get("souls") or {}).get("vi") or "").strip())
                urole = convert_vi_text_to_orig_hero_names(((u.get("role") or {}).get("vi") or "").strip())
                if unm:
                    tips.append(f"{unm}: {usl} — {urole}"[:125])
            by_bvid[bv] = {
                "bvid": bv,
                "category": "DauKy",
                "section_vi": f"Đấu Kỹ • {a_vi}",
                "boss_cn": "阴阳师斗技",
                "title_vi": a_vi,
                "speed_vi": sum_vi[:125],
                "champ_vi": "",
                "mechanic_vi": "",
                "member_tips": tips,
                "team_heroes_zh_orig": [],
            }

    return list(by_bvid.values())


# ==============================================================================
# 5. TRANSLATION ENGINE (ORIGINAL HERO NAMES + VIETNAMESE MECHANICS)
# ==============================================================================

def _normalize_zh_numbers_and_units(s: str) -> str:
    def _wan_repl(m):
        val = float(m.group(1))
        m_val = val / 100.0
        if abs(m_val - round(m_val)) < 1e-6:
            return f"{int(round(m_val))}M"
        return f"{m_val:.2f}".rstrip("0").rstrip(".") + "M"

    def _yi_repl(m):
        val = float(m.group(1))
        m_val = val * 100.0
        if abs(m_val - round(m_val)) < 1e-6:
            return f"{int(round(m_val))}M"
        return f"{m_val:.1f}".rstrip("0").rstrip(".") + "M"

    s = re.sub(r"(\d+(?:\.\d+)?)\s*万", _wan_repl, s)
    s = re.sub(r"(\d+(?:\.\d+)?)\s*亿", _yi_repl, s)
    return s


def translate_onmyoji_zh_batch(texts: list[str], meta: dict | None = None) -> list[str]:
    if not texts:
        return []

    extra_terms: list[tuple[str, str]] = []
    if meta:
        for zh_nm, orig_nm in meta.get("team_heroes_zh_orig") or []:
            extra_terms.append((zh_nm, orig_nm))
            if zh_nm == "孔雀明王":
                extra_terms.append(("孔雀", "Kujaku-Myoo"))
        if meta.get("category") == "AmVuc" and not any(zh_nm == "孔雀明王" for zh_nm, _ in (meta.get("team_heroes_zh_orig") or [])):
            extra_terms.append(("神龙", "Ám Thần Long"))
            extra_terms.append(("孔雀", "Ám Khổng Tước"))
            extra_terms.append(("黑豹", "Ám Hắc Báo"))

    terms_list = extra_terms + MASTER_PROPER_TERMS

    prepped_records = []
    need_neural = []

    for raw_txt in texts:
        t0 = (raw_txt or "").strip()
        for bad_ocr, good_ocr in OCR_TYPO_FIXES:
            if bad_ocr in t0:
                t0 = t0.replace(bad_ocr, good_ocr)
        if not t0 or is_song_lyric_text(t0):
            prepped_records.append(("empty", "", {}))
            continue

        stat_clean = re.sub(r"^[SABCsabc\s·•]+", "", t0).strip()
        if stat_clean in SOUL_PANEL_STAT_MAP and len(t0) <= 6:
            prepped_records.append(("exact", SOUL_PANEL_STAT_MAP[stat_clean], {}))
            continue
        if t0 == "阵容码":
            prepped_records.append(("exact", "Mã Đội Hình", {}))
            continue

        direct_hit = None
        for zh_k, target_v in terms_list:
            if t0 == zh_k:
                direct_hit = target_v
                break
        if direct_hit:
            prepped_records.append(("exact", direct_hit, {}))
            continue

        z = _normalize_zh_numbers_and_units(t0)
        z = re.sub(
            r"(绿标|红标)([\u4e00-\u9fff]{2,3})(那美|伊邪|千姬|神乐|晴明|源赖光|因幡|不见岳|大缘|食灵|丑女|惠吞|惠比寿|酒吞|鬼吞|天照|平将门|神无月|葛叶|咲耶|卑弥呼|紧那罗)",
            r"\1\2，\3",
            z,
        )
        for k_zh, v_zh in ZH_IDIOM_REWRITES:
            if k_zh in z:
                z = z.replace(k_zh, v_zh)

        z = re.sub(r"[，,]{2,}", "，", z).strip("，, ")

        tok_map: dict[str, str] = {}
        tok_idx = 0
        for zh_k, target_v in terms_list:
            if zh_k in z:
                tk = f"ZXT{tok_idx:02d}TXZ"
                tok_idx += 1
                tok_map[tk] = target_v
                z = z.replace(zh_k, f" {tk} ")

        z = re.sub(r"\s+", " ", z).strip()
        if CJK_RE.search(z):
            need_neural.append(z)
            prepped_records.append(("neural", z, tok_map))
        else:
            prepped_records.append(("tokens_only", z, tok_map))

    if need_neural:
        bid.batch_translate(need_neural, "zh-CN", "vi")

    results = []
    for kind, payload, tok_map in prepped_records:
        if kind == "empty":
            results.append("")
            continue
        if kind == "exact":
            results.append(payload)
            continue
        tr = bid._TR_CACHE.get(f"zh-CN->vi:{payload}", payload) if kind == "neural" else payload
        for tk, target_v in tok_map.items():
            tr = re.sub(re.escape(tk), target_v, tr, flags=re.IGNORECASE)
        tr = _polish_vi_with_orig_heroes(tr)
        results.append(tr)

    return results


def _polish_vi_with_orig_heroes(s: str) -> str:
    if not s:
        return ""
    s = bid.polish_vi_terms(s)
    s = CJK_RE.sub("", s)
    # Guarantee 100% of any residual Sino-Vietnamese hero names become Original Names (e.g. Tư Kim Thần -> Omoikane)
    s = convert_vi_text_to_orig_hero_names(s)
    replacements = [
        ("Cancel Battle", "Hủy trận đấu"),
        ("cancel battle", "hủy trận đấu"),
        ("Qilin", "Kỳ Lân"),
        ("Kirk", "Kỳ Lân"),
        ("Yuhun", "Ngự Hồn"),
        ("yuhun", "Ngự Hồn"),
        ("linh hồn hoàng gia", "Ngự Hồn"),
        ("phần thưởng linh hồn", "Ngự Hồn"),
        ("linh hồn", "Ngự Hồn"),
        ("dòng sản phẩm", "đội hình"),
        ("Dòng sản phẩm", "Đội hình"),
        ("đội ngũ", "đội hình"),
        ("người ưu tú", "Tinh Anh"),
        ("kẻ ưu tú", "Tinh Anh"),
        ("một tinh hoa", "1 Tinh Anh"),
        ("hai tinh hoa", "2 Tinh Anh"),
        ("ba tinh hoa", "3 Tinh Anh"),
        ("tinh hoa cuối cùng", "Tinh Anh cuối cùng"),
        ("tinh hoa", "Tinh Anh"),
        ("tổng thiệt hại", "tổng sát thương"),
        ("Tổng thiệt hại", "Tổng sát thương"),
        ("thiệt hại", "sát thương"),
        ("thức thần đầu ra chính", "chủ lực sát thương"),
        ("thần thức đầu ra chính", "chủ lực sát thương"),
        ("đầu ra chính", "chủ lực sát thương"),
        ("đòn tấn công thông thường", "Đánh Thường"),
        ("tấn công thông thường", "Đánh Thường"),
        ("tấn công cơ bản", "Đánh Thường"),
        ("kỹ năng thứ hai", "Kỹ Năng 2"),
        ("kỹ năng thứ ba", "Kỹ Năng 3"),
        ("đánh thức", "Thức Tỉnh"),
        ("Đánh thức", "Thức Tỉnh"),
        ("chưa được Thức Tỉnh", "chưa Thức Tỉnh"),
        ("không được Thức Tỉnh", "chưa Thức Tỉnh"),
        ("Ngự Hồn Set Lẻ Ngự Hồn", "Ngự Hồn Set Lẻ"),
        ("Ngự Hồn Ngự Hồn", "Ngự Hồn"),
        ("chải Tiểu Kỳ Lân", "chọn Tiểu Kỳ Lân"),
        ("chơi lại Kỳ Lân", "đánh lại Kỳ Lân"),
        ("Gõ lại Kỳ Lân", "đánh lại Kỳ Lân"),
        ("trận đấu trùm", "trận Thủ Lĩnh"),
        ("là loại phổ thông", "dùng chung được"),
        ("là phổ quát", "dùng chung được"),
        ("phổ quát", "dùng chung"),
        ("bang hội", "Hội"),
        ("Bang hội", "Hội"),
        ("hiệp hội", "Hội"),
        ("→", " → "),
    ]
    for old_k, new_v in replacements:
        s = s.replace(old_k, new_v)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([,.;:?!])", r"\1", s)
    s = s.strip(" -–—·•,.;:|")
    if s and s[0].islower():
        s = s[0].upper() + s[1:]
    return s


# ==============================================================================
# 6. FAST LIGHTWEIGHT OCR + ANTI-LYRIC ASR + HARDSUB OVERLAY TYPESETTER
# ==============================================================================

def compute_1080p_viewport(src_w: int, src_h: int) -> tuple[int, int, int, int]:
    s = min(1920.0 / max(1, src_w), 1080.0 / max(1, src_h))
    vw = int(round(src_w * s))
    vh = int(round(src_h * s))
    vx1 = (1920 - vw) // 2
    vy1 = (1080 - vh) // 2
    return (vx1, vy1, vx1 + vw, vy1 + vh)


def fast_two_scale_ocr(
    ocr_engine: RapidOCR,
    frame_960: np.ndarray,
    vp: tuple[int, int, int, int],
) -> list:
    oh, ow = frame_960.shape[:2]
    dt_boxes, _ = ocr_engine.text_det(frame_960)
    if dt_boxes is None or len(dt_boxes) == 0:
        return []

    vx1, vy1, vx2, vy2 = vp
    vw = max(1, vx2 - vx1)
    vh = max(1, vy2 - vy1)
    sx = vw / float(ow)
    sy = vh / float(oh)

    kept_boxes = []
    for box in dt_boxes:
        b = np.asarray(box, dtype=np.float32)
        xs = b[:, 0]
        ys = b[:, 1]
        x1 = vx1 + float(np.min(xs)) * sx
        x2 = vx1 + float(np.max(xs)) * sx
        y1 = vy1 + float(np.min(ys)) * sy
        y2 = vy1 + float(np.max(ys)) * sy
        bw = max(1.0, x2 - x1)
        bh = y2 - y1
        nx1 = (x1 - vx1) / vw
        nx2 = (x2 - vx1) / vw
        ny1 = (y1 - vy1) / vh
        ny2 = (y2 - vy1) / vh

        if nx2 <= 0.25 and ny2 <= 0.125:
            continue
        if nx2 <= 0.16 and ny1 >= 0.78:
            continue
        if nx1 >= 0.76 and ny1 >= 0.88:
            continue
        if ny2 <= 0.078 and bh < 42:
            continue
        if ny1 >= 0.82 and nx1 >= 0.48 and bh < 36:
            continue
        if bh > 1.75 * bw:
            continue
        in_stat_col = (0.09 <= nx1 <= 0.36 and 17 <= bh <= 58)
        in_hero_hdr = (0.18 <= nx1 <= 0.50 and ny2 <= 0.135 and bh >= 22)
        if bh < 23.0 and not (in_stat_col or in_hero_hdr):
            continue
        kept_boxes.append(b)

    if not kept_boxes:
        return []

    crops = ocr_engine.get_crop_img_list(frame_960, kept_boxes)
    rec_res, _ = ocr_engine.text_rec(crops)
    if not rec_res:
        return []

    out = []
    for b, (txt, score) in zip(kept_boxes, rec_res):
        if txt and float(score) >= 0.68:
            out.append([b.tolist(), txt, float(score)])
    return out


def classify_and_filter_frame_boxes(
    raw_ocr_res: list,
    ocr_w: int,
    ocr_h: int,
    vp: tuple[int, int, int, int],
) -> list[dict]:
    if not raw_ocr_res:
        return []
    vx1, vy1, vx2, vy2 = vp
    vw = max(1, vx2 - vx1)
    vh = max(1, vy2 - vy1)
    sx = vw / float(ocr_w)
    sy = vh / float(ocr_h)

    mapped = []
    stat_hits = 0
    for box, txt, score in raw_ocr_res:
        txt = (txt or "").strip()
        if float(score) < 0.70 or not txt:
            continue
        xs = [pt[0] for pt in box]
        ys = [pt[1] for pt in box]
        x1 = vx1 + min(xs) * sx
        x2 = vx1 + max(xs) * sx
        y1 = vy1 + min(ys) * sy
        y2 = vy1 + max(ys) * sy
        nx1 = (x1 - vx1) / vw
        nx2 = (x2 - vx1) / vw
        ny1 = (y1 - vy1) / vh
        ny2 = (y2 - vy1) / vh
        bh = y2 - y1
        stat_key = re.sub(r"^[SABCsabc\s·•]+", "", txt).strip()
        if stat_key in SOUL_PANEL_STAT_MAP and 0.09 <= nx1 <= 0.34 and 18 <= bh <= 56:
            stat_hits += 1
        mapped.append(
            {
                "x1": x1, "y1": y1, "x2": x2, "y2": y2,
                "nx1": nx1, "ny1": ny1, "nx2": nx2, "ny2": ny2,
                "bh": bh, "txt": txt, "stat_key": stat_key, "score": float(score),
            }
        )

    is_soul_panel = stat_hits >= 3
    accepted = []

    for item in mapped:
        txt = item["txt"]
        for bad_ocr, good_ocr in OCR_TYPO_FIXES:
            if bad_ocr in txt:
                txt = txt.replace(bad_ocr, good_ocr)
                item["txt"] = txt
        zh_chars = ZH_CHAR_RE.findall(txt)
        if not zh_chars:
            continue

        # Reject watermarks, marquees, AND burned-in song lyrics!
        if any(p in txt for p in PROMO_AND_WATERMARK_SUBSTRINGS):
            continue
        if any(m in txt for m in MARQUEE_BROADCAST_SUBSTRINGS):
            continue
        if is_song_lyric_text(txt):
            continue

        nx1, ny1, nx2, ny2, bh = item["nx1"], item["ny1"], item["nx2"], item["ny2"], item["bh"]
        if nx2 <= 0.25 and ny2 <= 0.125:
            continue
        if nx2 <= 0.16 and ny1 >= 0.78:
            continue
        if nx1 >= 0.76 and ny1 >= 0.88:
            continue
        if ny2 <= 0.078 and bh < 42:
            continue

        if is_soul_panel:
            if nx2 <= 0.12:
                continue
            if item["stat_key"] in SOUL_PANEL_STAT_MAP and 0.09 <= nx1 <= 0.34 and len(txt) <= 6:
                if item["stat_key"] in ("攻击", "生命", "防御", "速度", "暴击"):
                    item["x1"] = item["x2"] - 86
                item["txt"] = item["stat_key"]
                item["kind"] = "soul_stat"
                accepted.append(item)
                continue
            if 0.18 <= nx1 <= 0.48 and ny2 <= 0.13 and len(zh_chars) >= 2 and bh >= 24:
                item["kind"] = "soul_hero"
                accepted.append(item)
                continue

        clean_t = txt.strip(" :：·•-—~～!！?？")
        if clean_t in EXACT_HUD_CHROME_IGNORE:
            continue
        if HUD_COUNTER_RE.match(clean_t):
            continue

        bw = max(1.0, item["x2"] - item["x1"])
        if bh > 1.75 * bw and len(zh_chars) <= 4:
            continue
        if nx2 <= 0.23 and bh < 42 and not has_gameplay_anchor(txt):
            continue
        if re.match(r"^[<＜\(（]?60[>＞\)）]?", clean_t):
            continue
        if ny1 >= 0.82 and nx1 >= 0.48 and bh < 36 and len(zh_chars) <= 4:
            continue

        has_kw = has_gameplay_anchor(txt)
        is_bottom_sub = (ny1 >= 0.68 and 0.12 <= ((nx1 + nx2) * 0.5) <= 0.88 and bh >= 28 and len(zh_chars) >= 4)
        is_large_callout = (bh >= 45 and len(zh_chars) >= 3) or (bh >= 34 and len(zh_chars) >= 4 and has_kw)
        is_guide_sentence = (bh >= 25 and len(zh_chars) >= 5 and has_kw)
        is_speech_bubble = (bh >= 24 and len(zh_chars) >= 6 and any(p in txt for p in ("！", "!", "，", "。", "：", ":")) and has_kw)

        if is_bottom_sub or is_large_callout or is_guide_sentence or is_speech_bubble:
            if clean_t == "阵容码" and bh < 56 and nx1 > 0.55:
                item["kind"] = "qr_header"
                accepted.append(item)
                continue
            item["kind"] = "bottom_sub" if (ny1 >= 0.72 and bh <= 68) else "callout"
            accepted.append(item)

    return group_frame_boxes_into_blocks(accepted)


def group_frame_boxes_into_blocks(items: list[dict]) -> list[dict]:
    if not items:
        return []
    singles = []
    mergeable = []
    for it in items:
        if it.get("kind") in ("soul_stat", "soul_hero", "qr_header"):
            singles.append(
                {
                    "x1": it["x1"], "y1": it["y1"], "x2": it["x2"], "y2": it["y2"],
                    "zh": it["txt"], "kind": it["kind"], "lines": [it["txt"]], "score": it["score"],
                }
            )
        else:
            mergeable.append(it)

    if not mergeable:
        return singles

    mergeable.sort(key=lambda b: ((b["y1"] + b["y2"]) * 0.5, b["x1"]))
    rows: list[dict] = []
    for it in mergeable:
        yc = (it["y1"] + it["y2"]) * 0.5
        placed = False
        for r in reversed(rows):
            ryc = (r["y1"] + r["y2"]) * 0.5
            r_bh = r.get("bh", r["y2"] - r["y1"])
            min_h = min(it["bh"], r_bh)
            max_h = max(it["bh"], r_bh)
            if (min_h / max(1.0, max_h)) >= 0.72 and abs(yc - ryc) <= 0.42 * min_h and (it["x1"] - r["x2"]) <= 1.6 * max_h and (r["x1"] - it["x2"]) <= 1.6 * max_h:
                r["txt"] = (r["txt"] + " " + it["txt"]) if it["x1"] >= r["x1"] else (it["txt"] + " " + r["txt"])
                r["x1"] = min(r["x1"], it["x1"])
                r["y1"] = min(r["y1"], it["y1"])
                r["x2"] = max(r["x2"], it["x2"])
                r["y2"] = max(r["y2"], it["y2"])
                r["bh"] = max_h
                r["score"] = max(r["score"], it["score"])
                placed = True
                break
        if not placed:
            rows.append(dict(it))

    rows.sort(key=lambda r: (r["y1"], r["x1"]))
    blocks: list[dict] = []
    for r in rows:
        rh = r["y2"] - r["y1"]
        rw = r["x2"] - r["x1"]
        merged_into = None
        for b in reversed(blocks):
            if len(b["lines"]) >= 8:
                continue
            last_h = b["last_lh"]
            v_gap = r["y1"] - b["y2"]
            if -0.45 * max(rh, last_h) <= v_gap <= 0.54 * max(rh, last_h):
                if 0.60 <= (rh / max(1.0, last_h)) <= 1.65:
                    bw = b["x2"] - b["x1"]
                    x_overlap = min(b["x2"], r["x2"]) - max(b["x1"], r["x1"])
                    center_dx = abs(((b["x1"] + b["x2"]) * 0.5) - ((r["x1"] + r["x2"]) * 0.5))
                    left_dx = abs(b["x1"] - r["x1"])
                    if x_overlap >= 0.25 * min(bw, rw) or center_dx <= 140 or left_dx <= 45:
                        merged_into = b
                        break
        if merged_into is not None:
            merged_into["x1"] = min(merged_into["x1"], r["x1"])
            merged_into["y1"] = min(merged_into["y1"], r["y1"])
            merged_into["x2"] = max(merged_into["x2"], r["x2"])
            merged_into["y2"] = max(merged_into["y2"], r["y2"])
            merged_into["lines"].append(r["txt"])
            merged_into["last_lh"] = rh
            merged_into["score"] = max(merged_into["score"], r["score"])
            if r.get("kind") == "callout":
                merged_into["kind"] = "callout"
        else:
            blocks.append(
                {
                    "x1": r["x1"], "y1": r["y1"], "x2": r["x2"], "y2": r["y2"],
                    "lines": [r["txt"]], "last_lh": rh, "kind": r.get("kind", "callout"), "score": r["score"],
                }
            )

    for b in blocks:
        b["zh"] = _join_chinese_block_lines(b["lines"])
        b.pop("last_lh", None)
    return singles + blocks


def _join_chinese_block_lines(lines: list[str]) -> str:
    if not lines:
        return ""
    out = lines[0].strip()
    for nxt in lines[1:]:
        nxt = nxt.strip()
        if not nxt:
            continue
        if out.endswith(("。", "！", "!", "？", "?", "；", ";", "：", ":", "~", "～")):
            out += " " + nxt
        elif out.endswith(("，", ",", "、", "→", "->")):
            out += nxt
        elif len(out) >= 18 and not any(nxt.startswith(p) for p in ("绿标", "红标", "点", "能多开", "只有", "视频")):
            out += nxt
        else:
            out += "， " + nxt
    return out


def _box_iou(a: dict, b: dict) -> float:
    ix1, iy1 = max(a["x1"], b["x1"]), max(a["y1"], b["y1"])
    ix2, iy2 = min(a["x2"], b["x2"]), min(a["y2"], b["y2"])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    if inter <= 0:
        return 0.0
    area_a = max(1.0, (a["x2"] - a["x1"]) * (a["y2"] - a["y1"]))
    area_b = max(1.0, (b["x2"] - b["x1"]) * (b["y2"] - b["y1"]))
    return inter / (area_a + area_b - inter)


def _zh_similarity(s1: str, s2: str) -> float:
    if s1 == s2:
        return 1.0
    c1, c2 = set(ZH_CHAR_RE.findall(s1)), set(ZH_CHAR_RE.findall(s2))
    if not c1 or not c2:
        return 0.0
    return len(c1 & c2) / max(1, min(len(c1), len(c2)))


def extract_full_duration_ocr_tracks(
    ocr_engine: RapidOCR,
    mp4_path: str,
    src_w: int,
    src_h: int,
    duration: float,
    work_dir: str,
    bvid: str,
) -> list[dict]:
    step = 2.0 if duration <= 360 else (2.5 if duration <= 660 else 3.0)
    vp = compute_1080p_viewport(src_w, src_h)
    frames_dir = os.path.join(work_dir, f"ocr_seq_{bvid}")
    os.makedirs(frames_dir, exist_ok=True)

    active_tracks: list[dict] = []
    finished_tracks: list[dict] = []

    try:
        subprocess.run(
            [
                FFMPEG_EXE, "-y", "-hide_banner", "-loglevel", "error",
                "-threads", "2",
                "-i", mp4_path,
                "-vf", f"fps=1/{step},scale=960:-2:flags=bicubic",
                "-q:v", "3",
                os.path.join(frames_dir, "f_%04d.jpg"),
            ],
            capture_output=True,
            creationflags=BELOW_NORMAL_FLAG,
            check=False,
        )
        jpgs = sorted(f for f in os.listdir(frames_dir) if f.endswith(".jpg"))
        prev_thumb = None
        prev_blocks: list[dict] = []

        for idx_f, fn in enumerate(jpgs):
            ts = round((idx_f + 0.5) * step, 2)
            if ts >= duration:
                break
            frame = cv2.imread(os.path.join(frames_dir, fn))
            if frame is None:
                continue
            oh, ow = frame.shape[:2]
            thumb = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (240, 135))

            if prev_thumb is not None and float(np.mean(np.abs(thumb.astype(np.int16) - prev_thumb.astype(np.int16)))) < 1.9:
                frame_blocks = [dict(b) for b in prev_blocks]
            else:
                raw_res = fast_two_scale_ocr(ocr_engine, frame, vp)
                frame_blocks = classify_and_filter_frame_boxes(raw_res, ow, oh, vp)
                prev_thumb = thumb
                prev_blocks = [dict(b) for b in frame_blocks]

            used_tracks = set()
            for blk in frame_blocks:
                best_tr = None
                best_score = -1.0
                for t_i, tr in enumerate(active_tracks):
                    if t_i in used_tracks or (ts - tr["last_t"]) > (step * 1.9 + 0.25) or tr["kind"] != blk["kind"]:
                        continue
                    iou = _box_iou(tr, blk)
                    sim = _zh_similarity(tr["best_zh"], blk["zh"])
                    cy_diff = abs(((tr["y1"] + tr["y2"]) * 0.5) - ((blk["y1"] + blk["y2"]) * 0.5))
                    if (iou >= 0.35 and sim >= 0.56) or (cy_diff <= 34 and sim >= 0.72) or (iou >= 0.68 and sim >= 0.45):
                        if iou + sim > best_score:
                            best_score = iou + sim
                            best_tr = (t_i, tr)

                if best_tr is not None:
                    t_i, tr = best_tr
                    used_tracks.add(t_i)
                    tr["last_t"] = ts
                    tr["hits"] += 1
                    tr["x1"] = min(tr["x1"], blk["x1"])
                    tr["y1"] = min(tr["y1"], blk["y1"])
                    tr["x2"] = max(tr["x2"], blk["x2"])
                    tr["y2"] = max(tr["y2"], blk["y2"])
                    if (len(ZH_CHAR_RE.findall(blk["zh"])) * blk["score"]) > (
                        len(ZH_CHAR_RE.findall(tr["best_zh"])) * tr["best_score"] * 1.03
                    ):
                        tr["best_zh"] = blk["zh"]
                        tr["best_score"] = blk["score"]
                else:
                    active_tracks.append(
                        {
                            "first_t": ts, "last_t": ts, "hits": 1,
                            "x1": blk["x1"], "y1": blk["y1"], "x2": blk["x2"], "y2": blk["y2"],
                            "best_zh": blk["zh"], "best_score": blk["score"], "kind": blk["kind"],
                        }
                    )

            still_active = []
            for tr in active_tracks:
                if (ts - tr["last_t"]) > (step * 1.9 + 0.25):
                    finished_tracks.append(tr)
                else:
                    still_active.append(tr)
            active_tracks = still_active

        finished_tracks.extend(active_tracks)
    finally:
        shutil.rmtree(frames_dir, ignore_errors=True)

    half_pad_start = step * 0.52
    half_pad_end = step * 0.58
    final_tracks = []
    for tr in finished_tracks:
        if is_song_lyric_text(tr["best_zh"]):
            continue
        zh_n = len(ZH_CHAR_RE.findall(tr["best_zh"]))
        if tr["hits"] == 1 and tr["kind"] in ("soul_stat", "soul_hero") and tr["best_score"] < 0.82:
            continue
        if tr["hits"] == 1 and zh_n < 3 and tr["kind"] not in ("soul_stat", "soul_hero"):
            continue
        st = max(0.0, round(tr["first_t"] - half_pad_start, 2))
        ed = min(round(duration - 0.08, 2), round(tr["last_t"] + half_pad_end, 2))
        if ed - st < 0.85:
            ed = min(round(duration - 0.08, 2), round(st + 1.1, 2))
        final_tracks.append(
            {
                "start": st, "end": ed,
                "x1": round(tr["x1"], 1), "y1": round(tr["y1"], 1),
                "x2": round(tr["x2"], 1), "y2": round(tr["y2"], 1),
                "zh": tr["best_zh"], "kind": tr["kind"],
            }
        )

    final_tracks.sort(key=lambda x: (x["start"], x["y1"], x["x1"]))
    for i in range(len(final_tracks)):
        for j in range(i + 1, len(final_tracks)):
            a, b = final_tracks[i], final_tracks[j]
            if b["start"] >= a["end"]:
                break
            if _box_iou(a, b) >= 0.25:
                if b["start"] > a["start"] + 0.35:
                    a["end"] = round(b["start"] - 0.03, 2)
                else:
                    b["start"] = round(a["end"] + 0.03, 2)

    return [t for t in final_tracks if t["end"] - t["start"] >= 0.40]


def transcribe_commentary_no_song_lyrics(whisper_model: WhisperModel, mp4_path: str) -> tuple[list[dict], int]:
    """
    Transcribes ONLY genuine Mandarin gameplay voiceover and strictly drops 100% of BGM song lyrics!
    Returns (kept_cues, dropped_lyric_cues_count).
    """
    res = subprocess.run(
        [
            FFMPEG_EXE, "-hide_banner", "-loglevel", "error",
            "-threads", "2",
            "-i", mp4_path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-",
        ],
        capture_output=True,
        creationflags=BELOW_NORMAL_FLAG,
    )
    if res.returncode != 0 or len(res.stdout) < 16000:
        return ([], 0)

    audio = np.frombuffer(res.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    segs, _ = whisper_model.transcribe(
        audio,
        language="zh",
        initial_prompt="阴阳师攻略解说，御魂，配速，阵容，狂骨，荒骷髅，破势，海月火玉，隐念，满暴，绿标，锁二技能，普攻。",
        beam_size=2,
        vad_filter=True,
        vad_parameters={"threshold": 0.45, "min_speech_duration_ms": 250, "min_silence_duration_ms": 320},
        no_speech_threshold=0.52,
        log_prob_threshold=-0.92,
        compression_ratio_threshold=2.2,
        condition_on_previous_text=False,
    )

    raw_cues = []
    for s in segs:
        if getattr(s, "no_speech_prob", 0.0) > 0.50 or getattr(s, "avg_logprob", 0.0) < -0.90:
            continue
        txt = (s.text or "").strip()
        if len(ZH_CHAR_RE.findall(txt)) < 2:
            continue
        if any(p in txt for p in PROMO_AND_WATERMARK_SUBSTRINGS):
            continue
        if len(set(txt)) <= 2 and len(txt) >= 5:
            continue
        st = round(float(s.start), 2)
        ed = round(max(st + 1.0, float(s.end)), 2)
        raw_cues.append({"start": st, "end": ed, "zh": txt, "anchor": has_gameplay_anchor(txt)})

    if not raw_cues:
        return ([], 0)

    # Gate 1: Video-level BGM Song Detector!
    # Real Onmyoji commentary videos mention gameplay/heroes/souls/numbers in >= 20% of cues (and >= 2 cues).
    anchor_count = sum(1 for c in raw_cues if c["anchor"])
    if anchor_count < 2 or (anchor_count / float(len(raw_cues))) < 0.20:
        return ([], len(raw_cues))

    # Gate 2: Segment-window lyric filter (blocks BGM singing during silent commentary intervals!)
    kept = []
    dropped = 0
    for i, c in enumerate(raw_cues):
        txt = c["zh"]
        if is_song_lyric_text(txt):
            dropped += 1
            continue
        has_guide_talk = c["anchor"] or any(h in txt for h in COMMENTARY_GRAMMAR_HINTS)
        near_anchor = False
        if not has_guide_talk:
            if i > 0 and (c["start"] - raw_cues[i - 1]["end"]) <= 1.8 and raw_cues[i - 1]["anchor"]:
                near_anchor = True
            if i + 1 < len(raw_cues) and (raw_cues[i + 1]["start"] - c["end"]) <= 1.8 and raw_cues[i + 1]["anchor"]:
                near_anchor = True
        if not (has_guide_talk or near_anchor):
            dropped += 1
            continue

        st, ed = c["start"], c["end"]
        if kept and txt == kept[-1]["zh"] and (st - kept[-1]["end"]) < 1.0:
            kept[-1]["end"] = ed
            continue
        if kept and st < kept[-1]["end"]:
            kept[-1]["end"] = max(kept[-1]["start"] + 0.55, round(st - 0.04, 2))
        kept.append({"start": st, "end": ed, "zh": txt})

    return (kept, dropped)


def fuse_ocr_and_asr_tracks(
    ocr_tracks: list[dict],
    asr_cues: list[dict],
    vp: tuple[int, int, int, int],
    duration: float,
) -> list[dict]:
    vx1, vy1, vx2, vy2 = vp
    vh = max(1, vy2 - vy1)
    bottom_ocr = [t for t in ocr_tracks if t["kind"] == "bottom_sub" or t["y1"] >= (vy1 + 0.66 * vh)]

    voice_only_tracks = []
    for ac in asr_cues:
        st, ed = ac["start"], ac["end"]
        overlapped = any((min(ed, bo["end"]) - max(st, bo["start"])) >= 0.32 for bo in bottom_ocr)
        if not overlapped:
            cy = vy2 - 62
            voice_only_tracks.append(
                {
                    "start": st,
                    "end": min(round(duration - 0.08, 2), ed),
                    "x1": 560.0, "y1": float(cy - 24), "x2": 1360.0, "y2": float(cy + 24),
                    "zh": ac["zh"], "kind": "voice_sub",
                }
            )
    return ocr_tracks + voice_only_tracks


# ==============================================================================
# 7. STUDIO ASS VECTOR ROUNDED CARD + PIXEL-FIT TYPESETTER
# ==============================================================================

_FONT_CACHE: dict[int, ImageFont.FreeTypeFont] = {}


def _get_pil_font(px_size: int) -> ImageFont.FreeTypeFont:
    px_size = max(14, min(72, int(px_size)))
    if px_size not in _FONT_CACHE:
        _FONT_CACHE[px_size] = ImageFont.truetype(FONT_BOLD_PATH, px_size)
    return _FONT_CACHE[px_size]


def _measure_line_px(text: str, ass_fs: int) -> tuple[int, int]:
    pil_px = max(13, int(round(ass_fs * 0.81)))
    fnt = _get_pil_font(pil_px)
    bbox = fnt.getbbox(text or "A")
    return (int(math.ceil((bbox[2] - bbox[0]) * 1.04)), int(math.ceil(ass_fs * 1.06)))


def _wrap_vi_to_width(text: str, ass_fs: int, max_w: int) -> list[str]:
    words = (text or "").split()
    if not words:
        return []
    lines = []
    cur = words[0]
    for w in words[1:]:
        cand = cur + " " + w
        if _measure_line_px(cand, ass_fs)[0] <= max_w:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def fit_vietnamese_into_chinese_box(vi_text: str, bx1: float, by1: float, bx2: float, by2: float, kind: str) -> dict:
    ch_w = max(40.0, bx2 - bx1)
    ch_h = max(24.0, by2 - by1)
    cx, cy = (bx1 + bx2) * 0.5, (by1 + by2) * 0.5

    if kind == "soul_stat":
        pad_x, pad_y, max_allow_w, fs_candidates = 8, 4, min(260, int(ch_w + 110)), [26, 24, 22, 20]
    elif kind in ("soul_hero", "qr_header"):
        pad_x, pad_y, max_allow_w, fs_candidates = 12, 6, min(460, int(max(ch_w + 160, 220))), [32, 29, 26, 24]
    elif kind == "voice_sub":
        pad_x, pad_y, max_allow_w, fs_candidates = 24, 12, 1520, [38, 35, 32]
    else:
        pad_x, pad_y = 18, 11
        max_half_w = min(cx - 32.0, 1920.0 - 32.0 - cx)
        max_allow_w = int(max(ch_w + 180, min(1680.0, max(ch_w * 1.32, 720.0), max_half_w * 2.0)))
        start_fs = min(46, max(27, int(round(ch_h * 0.62))))
        if ch_h >= 120:
            est_lines = max(2, min(7, int(round(ch_h / 54.0))))
            start_fs = min(42, max(26, int(round((ch_h / est_lines) * 0.74))))
        fs_candidates = list(range(start_fs, 21, -2))

    chosen_fs, chosen_lines, chosen_tw, chosen_th = fs_candidates[-1], [vi_text], 200, 34
    target_inner_w = max(140, max_allow_w - 2 * pad_x)
    pref_inner_w = int(min(target_inner_w, max(ch_w + 110, 420 if kind in ("callout", "bottom_sub") else ch_w + 60)))

    for fs in fs_candidates:
        for try_w in (pref_inner_w, target_inner_w):
            lines = _wrap_vi_to_width(vi_text, fs, try_w)
            tw = max((_measure_line_px(ln, fs)[0] for ln in lines), default=100)
            th = len(lines) * int(round(fs * 1.12))
            if tw <= try_w and (th <= ch_h + 36 or fs == fs_candidates[-1]):
                chosen_fs, chosen_lines, chosen_tw, chosen_th = fs, lines, tw, th
                break
        else:
            continue
        if chosen_th <= ch_h + 26:
            break

    ch_mask_x1 = bx1 - (8 if kind == "soul_stat" else 14)
    ch_mask_x2 = bx2 + (8 if kind == "soul_stat" else 14)
    ch_mask_y1 = by1 - (5 if kind == "soul_stat" else 9)
    ch_mask_y2 = by2 + (5 if kind == "soul_stat" else 9)

    if kind == "soul_stat":
        rx1 = max(12.0, ch_mask_x1)
        rx2 = max(ch_mask_x2, rx1 + chosen_tw + 2 * pad_x)
        ry1 = min(ch_mask_y1, cy - chosen_th * 0.5 - pad_y)
        ry2 = max(ch_mask_y2, cy + chosen_th * 0.5 + pad_y)
    elif kind == "voice_sub":
        rx1, rx2 = cx - (chosen_tw * 0.5 + pad_x), cx + (chosen_tw * 0.5 + pad_x)
        ry1, ry2 = cy - (chosen_th * 0.5 + pad_y), cy + (chosen_th * 0.5 + pad_y)
    else:
        vi_x1, vi_x2 = cx - (chosen_tw * 0.5 + pad_x), cx + (chosen_tw * 0.5 + pad_x)
        if vi_x1 < 24.0:
            sh = 24.0 - vi_x1
            vi_x1 += sh
            vi_x2 += sh
        if vi_x2 > 1896.0:
            sh = vi_x2 - 1896.0
            vi_x1 -= sh
            vi_x2 -= sh
        rx1 = max(8.0, min(ch_mask_x1, vi_x1))
        rx2 = min(1912.0, max(ch_mask_x2, vi_x2))
        ry1 = max(8.0, min(ch_mask_y1, cy - chosen_th * 0.5 - pad_y))
        ry2 = min(1072.0, max(ch_mask_y2, cy + chosen_th * 0.5 + pad_y))

    return {
        "rx1": int(round(rx1)), "ry1": int(round(ry1)),
        "rx2": int(round(rx2)), "ry2": int(round(ry2)),
        "fs": chosen_fs, "lines": chosen_lines, "kind": kind,
    }


def _ass_rounded_rect_drawing(x1: int, y1: int, x2: int, y2: int, r: int = 12) -> str:
    r = max(4, min(r, (x2 - x1) // 3, (y2 - y1) // 3))
    k = int(round(r * 0.55))
    return (
        f"m {x1 + r} {y1} l {x2 - r} {y1} b {x2 - k} {y1} {x2} {y1 + k} {x2} {y1 + r} "
        f"l {x2} {y2 - r} b {x2} {y2 - k} {x2 - k} {y2} {x2 - r} {y2} "
        f"l {x1 + r} {y2} b {x1 + k} {y2} {x1} {y2 - k} {x1} {y2 - r} "
        f"l {x1} {y1 + r} b {x1} {y1 + k} {x1 + k} {y1} {x1 + r} {y1}"
    )


def _highlight_ass_vi_line(s: str) -> str:
    s = (s or "").replace("\\", "").replace("{", "(").replace("}", ")")
    gold = r"{\1c&H0072E2FF&}"
    white = r"{\1c&H00FAFBFD&}"
    patterns = [
        r"(Đánh Dấu Xanh|Đánh Dấu Đỏ|Khóa Kỹ Năng \d|khóa Kỹ Năng \d|khóa Tật Phong|Khóa Tật Phong|khóa Đánh Thường|Khóa Đánh Thường|Đánh Thường|100% Chí Mạng|Mã Đội Hình)",
        r"([>≥<≤]?\d+(?:\.\d+)?(?:M\+?|\s*%|s\b))",
    ]
    for pat in patterns:
        s = re.sub(pat, lambda m: f"{gold}{m.group(1)}{white}", s)
    return s


def fmt_ass_time(sec: float) -> str:
    sec = max(0.0, float(sec))
    h, m, s = int(sec // 3600), int((sec % 3600) // 60), int(sec % 60)
    cs = min(99, int(round((sec - int(sec)) * 100)))
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def build_studio_overlay_ass(meta: dict, fused_tracks: list[dict], vp: tuple[int, int, int, int], duration: float) -> str:
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: MaskBox,{ASS_FONT_NAME},20,&H001F1713,&H001F1713,&H385BB4E6,&H68000000,0,0,0,0,100,100,0,0,1,1.8,3,7,0,0,0,1
Style: MaskStat,{ASS_FONT_NAME},20,&H001D1714,&H001D1714,&H505BB4E6,&H00000000,0,0,0,0,100,100,0,0,1,1.2,0,7,0,0,0,1
Style: OverlayText,{ASS_FONT_NAME},34,&H00FAFBFD,&H0000FFFF,&H00100D0B,&H50000000,-1,0,0,0,100,100,0.2,0,1,1.6,1,5,10,10,10,1
Style: TopHud,{ASS_FONT_NAME},27,&H0086E2FF,&H0000FFFF,&H1417120F,&H1417120F,-1,0,0,0,100,100,0.3,0,3,9,0,8,45,45,16,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = [header]
    vx1, vy1, vx2, vy2 = vp

    has_early_top_ocr = any(t["start"] < 6.5 and t["y1"] < (vy1 + 115) for t in fused_tracks)
    if not has_early_top_ocr:
        t1_end = min(duration - 0.5, 6.8)
        top_txt = f"Cẩm Nang Onmyoji • {meta['section_vi']} — {meta['title_vi']}"[:108]
        top_y = max(14, vy1 + 12)
        events.append(f"Dialogue: 2,0:00:00.25,{fmt_ass_time(t1_end)},TopHud,,0,0,0,,{{\\an8\\pos(960,{top_y})}}{top_txt}")

    fitted_events = []
    for tr in fused_tracks:
        vi = (tr.get("vi") or "").strip()
        if not vi:
            continue
        fit = fit_vietnamese_into_chinese_box(vi, tr["x1"], tr["y1"], tr["x2"], tr["y2"], tr["kind"])
        fit["start"], fit["end"] = tr["start"], tr["end"]
        fitted_events.append(fit)

    # Inject curated Tactical Guide HUD notes during silent gameplay stretches (using ORIGINAL Shikigami names!)
    guide_notes = []
    if meta.get("speed_vi"):
        guide_notes.append(f"Trục tốc chuẩn: {meta['speed_vi']}")
    if meta.get("champ_vi"):
        guide_notes.append(f"Âm Dương Sư: {meta['champ_vi']}")
    if meta.get("mechanic_vi"):
        guide_notes.append(meta["mechanic_vi"])
    for tip in meta.get("member_tips") or []:
        guide_notes.append(tip)

    if guide_notes:
        t_probe, note_idx = 3.2, 0
        while t_probe + 6.0 < duration and note_idx < len(guide_notes):
            win_end = t_probe + 6.2
            busy = any(not (fe["end"] < t_probe - 0.6 or fe["start"] > win_end + 0.6) for fe in fitted_events)
            if not busy:
                cy = vy2 - 62
                fit = fit_vietnamese_into_chinese_box(guide_notes[note_idx], 520.0, float(cy - 24), 1400.0, float(cy + 24), "voice_sub")
                fit["start"] = round(t_probe, 2)
                fit["end"] = round(min(duration - 0.2, win_end), 2)
                fitted_events.append(fit)
                note_idx += 1
                t_probe = win_end + 4.5
            else:
                t_probe += 2.0

    fitted_events.sort(key=lambda e: (e["start"], e["ry1"]))

    for i in range(len(fitted_events)):
        a = fitted_events[i]
        if a["kind"] == "soul_stat":
            continue
        for j in range(i + 1, len(fitted_events)):
            b = fitted_events[j]
            if b["start"] >= a["end"] - 0.05:
                break
            if b["kind"] == "soul_stat":
                continue
            if (min(a["rx2"], b["rx2"]) - max(a["rx1"], b["rx1"])) > 40 and b["ry1"] < a["ry2"] + 4:
                shift = (a["ry2"] + 5) - b["ry1"]
                if b["ry2"] + shift <= 1074:
                    b["ry1"] += shift
                    b["ry2"] += shift

    for fe in fitted_events:
        t_s, t_e = fmt_ass_time(fe["start"]), fmt_ass_time(fe["end"])
        rx1, ry1, rx2, ry2 = fe["rx1"], fe["ry1"], fe["rx2"], fe["ry2"]
        if fe["kind"] == "soul_stat":
            path = _ass_rounded_rect_drawing(rx1, ry1, rx2, ry2, r=6)
            events.append(f"Dialogue: 4,{t_s},{t_e},MaskStat,,0,0,0,,{{\\an7\\pos(0,0)\\p1}}{path}{{\\p0}}")
            txt_ass = "\\N".join(fe["lines"]).replace("{", "(").replace("}", ")")
            events.append(f"Dialogue: 5,{t_s},{t_e},OverlayText,,0,0,0,,{{\\an4\\pos({rx1 + 8},{(ry1 + ry2) // 2})\\fs{fe['fs']}\\1c&H008CE6FF&}}{txt_ass}")
        else:
            rad = 10 if (ry2 - ry1) < 56 else 14
            path = _ass_rounded_rect_drawing(rx1, ry1, rx2, ry2, r=rad)
            events.append(f"Dialogue: 4,{t_s},{t_e},MaskBox,,0,0,0,,{{\\an7\\pos(0,0)\\p1}}{path}{{\\p0}}")
            if fe["kind"] == "callout" and (ry2 - ry1) >= 64 and (rx2 - rx1) >= 340:
                acc = _ass_rounded_rect_drawing(rx1 + 5, ry1 + 10, rx1 + 10, ry2 - 10, r=2)
                events.append(f"Dialogue: 5,{t_s},{t_e},MaskStat,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H0064CEFA&\\p1}}{acc}{{\\p0}}")
            txt_ass = r"\N".join(_highlight_ass_vi_line(ln) for ln in fe["lines"])
            events.append(f"Dialogue: 6,{t_s},{t_e},OverlayText,,0,0,0,,{{\\an5\\pos({(rx1 + rx2) // 2},{(ry1 + ry2) // 2})\\fs{fe['fs']}}}{txt_ass}")

    return "\n".join(events) + "\n"


# ==============================================================================
# 8. SEQUENTIAL LIGHTWEIGHT RUNNER (`1 VIDEO AT A TIME`, `-threads 2`)
# ==============================================================================

def probe_dims_and_dur(mp4_path: str) -> tuple[int, int, float]:
    with av.open(mp4_path) as cont:
        v = cont.streams.video[0]
        w, h = int(v.codec_context.width), int(v.codec_context.height)
        dur = float(cont.duration / 1_000_000.0) if cont.duration else 0.0
    if dur <= 1.0:
        cap = cv2.VideoCapture(mp4_path)
        fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
        fc = cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0
        cap.release()
        dur = max(10.0, float(fc / fps)) if fc > 0 else 60.0
    return (w, h, dur)


def download_bilibili_1080p(bvid: str, boss_cn: str, out_raw_mp4: str) -> None:
    target = f"https://www.bilibili.com/video/{bvid}"
    cmd = [
        YTDLP_EXE, "--no-playlist", "--no-warnings", "--ffmpeg-location", FFMPEG_EXE,
        "-f", "bestvideo[height<=1080][vcodec^=avc1]+bestaudio[ext=m4a]/bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<=1080]+bestaudio/best",
        "--merge-output-format", "mp4", "--retries", "4", "--fragment-retries", "4",
        "-o", out_raw_mp4, target,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=BELOW_NORMAL_FLAG)
    if res.returncode == 0 and os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000:
        return
    # Fallback search if BVID offline
    cmd_fb = [
        YTDLP_EXE, "--no-playlist", "--no-warnings", "--max-downloads", "1", "--ffmpeg-location", FFMPEG_EXE,
        "-f", "bestvideo[height<=1080]+bestaudio/best", "--merge-output-format", "mp4",
        "-o", out_raw_mp4, f"bilisearch3:阴阳师 {boss_cn} 阵容",
    ]
    subprocess.run(cmd_fb, capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=BELOW_NORMAL_FLAG)
    if not (os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000):
        raise RuntimeError(f"yt-dlp 1080p download failed for {bvid}")


def burn_1080p_lightweight(raw_mp4: str, ass_file: str, out_mp4: str, work_dir: str) -> None:
    rel_in, rel_ass, rel_out = os.path.basename(raw_mp4), os.path.basename(ass_file), os.path.basename(out_mp4)
    vf = (
        "scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,"
        f"setsar=1,ass={rel_ass}"
    )
    for copy_audio in (True, False):
        audio_args = ["-c:a", "copy"] if copy_audio else ["-c:a", "aac", "-b:a", "160k"]
        cmd = [
            FFMPEG_EXE, "-y", "-hide_banner", "-loglevel", "error",
            "-i", rel_in, "-vf", vf, "-r", "30",
            "-c:v", "libx264", "-preset", "superfast", "-crf", "22",
            "-maxrate", "3800k", "-bufsize", "7600k",
            "-threads", "2",
            "-pix_fmt", "yuv420p", *audio_args, "-movflags", "+faststart", rel_out,
        ]
        res = subprocess.run(cmd, cwd=work_dir, capture_output=True, text=True, creationflags=BELOW_NORMAL_FLAG)
        if res.returncode == 0 and os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 50_000:
            return
    raise RuntimeError(f"FFmpeg 1080p encode failed on {rel_in}")


def gdrive_update_inplace(file_id: str, filepath: str) -> None:
    for attempt in range(14):
        res = subprocess.run(
            [GDRIVE_CMD, "mutate", "update", file_id, filepath, "--mime-type", "video/mp4"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", creationflags=BELOW_NORMAL_FLAG,
        )
        combined = f"{res.stdout}\n{res.stderr}".strip()
        if res.returncode == 0:
            return
        if any(k in combined for k in ("rateLimitExceeded", "403", "429", "500", "503")) or "timeout" in combined.lower():
            wait_s = min(15, 3 + attempt * 2)
            print(f"    [RATE/TRANSIENT] Waiting {wait_s}s before Drive retry #{attempt+1}...", flush=True)
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"gdrive mutate update failed for {file_id}: {combined}")
    raise RuntimeError(f"gdrive mutate update exceeded retries for {file_id}")


def load_manifest() -> dict:
    return json.load(open(BILI_MANIFEST_PATH, encoding="utf-8"))


def save_manifest(m: dict) -> None:
    tmp = BILI_MANIFEST_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    os.replace(tmp, BILI_MANIFEST_PATH)


def run_section_sequential(section: str, limit: int | None = None, force: bool = False) -> None:
    all_cat = collect_all_sections_catalog()
    sec_cat = [m for m in all_cat if m["category"].lower() == section.lower()]
    if not sec_cat:
        raise ValueError(f"Unknown section '{section}'. Valid: PhungMa, SanKyLan, AmVuc, BossDefense, DauKy")

    manifest = load_manifest()
    vids_map = manifest.get("videos", {})

    todo = [
        m for m in sec_cat
        if m["bvid"] in vids_map and (force or not vids_map[m["bvid"]].get("pro_v3_orig_names"))
    ]
    if limit is not None:
        todo = todo[:limit]

    already = sum(1 for m in sec_cat if vids_map.get(m["bvid"], {}).get("pro_v3_orig_names"))
    print(
        f"=== LIGHTWEIGHT SEQUENTIAL RUNNER [{section}]: {len(todo)} to process (already v3: {already}/{len(sec_cat)}) | 1-worker BELOW_NORMAL priority ===",
        flush=True,
    )
    if not todo:
        return

    whisper_model = WhisperModel(
        "mobiuslabsgmbh/faster-whisper-large-v3-turbo",
        device="cuda" if torch.cuda.is_available() else "cpu",
        compute_type="float16" if torch.cuda.is_available() else "int8",
        local_files_only=True,
    )
    ocr_engine = RapidOCR(use_cls=False, det_limit_type="max", det_limit_side_len=736)
    print("Models ready (1x GPU Whisper + 1x Light 2-thread RapidOCR). Starting sequential loop...", flush=True)

    os.makedirs(TEMP_SEQ_DIR, exist_ok=True)

    for idx, meta in enumerate(todo, 1):
        bvid = meta["bvid"]
        entry = vids_map[bvid]
        drive_id = entry["drive_id"]
        raw_mp4 = os.path.join(TEMP_SEQ_DIR, f"raw_{bvid}.mp4")
        ass_fp = os.path.join(TEMP_SEQ_DIR, f"sub_{bvid}.ass")
        out_mp4 = os.path.join(TEMP_SEQ_DIR, f"out_{bvid}.mp4")

        try:
            t0 = time.time()
            download_bilibili_1080p(bvid, meta["boss_cn"], raw_mp4)
            t_dl = time.time() - t0

            src_w, src_h, dur = probe_dims_and_dur(raw_mp4)
            vp = compute_1080p_viewport(src_w, src_h)

            t1 = time.time()
            asr_cues, dropped_lyrics = transcribe_commentary_no_song_lyrics(whisper_model, raw_mp4)
            ocr_tracks = extract_full_duration_ocr_tracks(ocr_engine, raw_mp4, src_w, src_h, dur, TEMP_SEQ_DIR, bvid)

            fused = fuse_ocr_and_asr_tracks(ocr_tracks, asr_cues, vp, dur)
            vi_list = translate_onmyoji_zh_batch([tr["zh"] for tr in fused], meta=meta)
            for tr, vi in zip(fused, vi_list):
                tr["vi"] = vi
            fused = [tr for tr in fused if tr.get("vi")]
            t_sub = time.time() - t1

            with open(ass_fp, "w", encoding="utf-8-sig") as f:
                f.write(build_studio_overlay_ass(meta, fused, vp, dur))

            t2 = time.time()
            burn_1080p_lightweight(raw_mp4, ass_fp, out_mp4, TEMP_SEQ_DIR)
            t_enc = time.time() - t2
            if os.path.isfile(raw_mp4):
                os.remove(raw_mp4)

            ow, oh, _ = probe_dims_and_dur(out_mp4)
            out_mb = os.path.getsize(out_mp4) / 1024 / 1024

            t3 = time.time()
            gdrive_update_inplace(drive_id, out_mp4)
            t_up = time.time() - t3

            entry["section_vi"] = meta["section_vi"]
            entry["asr_cues"] = len(asr_cues)
            entry["dropped_bgm_lyrics"] = dropped_lyrics
            entry["ocr_cues"] = len(ocr_tracks)
            entry["vi_cues"] = len(fused)
            entry["resolution"] = f"{ow}x{oh}"
            entry["src_resolution"] = f"{src_w}x{src_h}"
            entry["size_mb"] = round(out_mb, 2)
            entry["upgraded_1080p"] = True
            entry["pro_v3_orig_names"] = True
            save_manifest(manifest)

            print(
                f"  [{section} {idx}/{len(todo)}] OK {bvid} | dur={dur:.0f}s | ocr={len(ocr_tracks)} asr={len(asr_cues)} (blocked_lyrics={dropped_lyrics}) vi={len(fused)} | {out_mb:.1f}MB | dl={t_dl:.1f}s sub={t_sub:.1f}s enc={t_enc:.1f}s up={t_up:.1f}s -> {drive_id}",
                flush=True,
            )
        except Exception as err:
            print(f"  [ERR] {bvid}: {err}", flush=True)
        finally:
            for fp in (raw_mp4, ass_fp, out_mp4):
                try:
                    if os.path.isfile(fp):
                        os.remove(fp)
                except Exception:
                    pass
            time.sleep(0.4)

    shutil.rmtree(TEMP_SEQ_DIR, ignore_errors=True)
    print(f"=== SECTION [{section}] COMPLETED & TEMP CLEANED ===", flush=True)


if __name__ == "__main__":
    sec = "PhungMa"
    lim = None
    force_flag = "--force" in sys.argv
    for arg in sys.argv[1:]:
        if arg.startswith("--section="):
            sec = arg.split("=", 1)[1]
        elif arg.startswith("--limit="):
            lim = int(arg.split("=", 1)[1])
    run_section_sequential(sec, limit=lim, force=force_flag)
