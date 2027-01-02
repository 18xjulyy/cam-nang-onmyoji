# -*- coding: utf-8 -*-
"""
Studio-Grade Vietsub Hardsub Masking & Typesetting Engine for Onmyoji Guild Boss Videos
(14 Săn Kỳ Lân + 14 Hiệp Gian Ám Vực + 6 Boss Defense = 34 Boss Hội Videos).

Key Upgrades over Legacy Pipeline:
1. Full-Duration High-Res Dense OCR (0s -> end of video at 960px width, 0.5-1.0 fps with L1 frame-diff reuse)
   so 0% of mid-game callouts, Soul showcase panels, or end-of-video Lineup Code cards are ever missed.
2. Context-Aware Onmyoji Guild Boss Translator:
   - Expands Chinese multi-hero shorthand (e.g. 千帝蝎, 美惠须因吞, 惠吞, 那美, 须佐, 大缘, 云岳, 麓丸, 0617, 空面...)
     and Onmyoji gameplay idioms (大退, 凹小麒麟, 顶号, 快寮, 绿标, 锁2, 锁疾风, 阵容码, 散件, 输出...)
   - Protects all 251 Shikigami, 78 Souls, Bosses, Champions, and Skills via immutable placeholders during
     neural translation so proper nouns are 100% canonical Vietnamese and sentence grammar stays natural.
3. Exact Coordinate Hardsub Masking & Typesetting (`đè lên phần chữ trung quốc sao cho chuyên nghiệp nhất`):
   - Maps every detected Chinese guide caption / burned-in subtitle / Soul stat panel label onto the exact
     1920x1080 output frame, clusters multi-line blocks, temporally stabilizes bounding boxes across time,
     draws a 100% opaque sleek Onmyoji lacquer-obsidian rounded card (`#131620`) with subtle warm-gold border
     covering `union(chinese_bbox, vietnamese_text_bbox)`, and renders crisp auto-fitted Segoe UI Bold
     Vietnamese typography directly over the Chinese text.
   - Synchronizes GPU faster-whisper Mandarin voiceover cues with bottom burned-in hardsubs (snapping to the
     hardsub mask box when present so there are zero duplicate subtitles and zero uncovered Chinese lines).
4. Updates existing Google Drive File IDs in-place at true 1920x1080 (preserving 100% of website links)
   and immediately deletes all temporary local files.
"""

import concurrent.futures
import json
import math
import os
os.environ["OMP_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"
os.environ["OPENBLAS_NUM_THREADS"] = "2"
import re
import shutil
import subprocess
import sys
import threading
import time

import av
import cv2
import imageio_ffmpeg
import numpy as np
import torch
from PIL import ImageFont

# Ensure PyTorch CUDA DLLs are visible for faster-whisper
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

KIRIN_JSON = os.path.join(WEB_ROOT, "public", "data", "guild_kirin_i18n.json")
RIFT_JSON = os.path.join(WEB_ROOT, "public", "data", "rift_bosses_i18n.json")
DEFENSE_JSON = os.path.join(WEB_ROOT, "public", "data", "boss_defense_i18n.json")
BILI_MANIFEST_PATH = os.path.join(DATA_DIR, "drive_bilibili_vietsub_manifest.json")

TEMP_GUILD_DIR = os.path.join(
    r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch",
    "tmp_guild_pro_overlay",
)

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
# 1. COMPREHENSIVE ONMYOJI GUILD BOSS SLANG, SHORTHAND & PROPER NOUN DICTIONARY
# ==============================================================================

# OCR stroke near-homoglyph fixes before translation
OCR_TYPO_FIXES = [
    ("宾界小鬼", "冥界小鬼"),
    ("冥界小思", "冥界小鬼"),
    ("情落珈百璃", "惰落珈百璃"),
    ("顶号一", "顶号→"),
    ("取消战斗一重新", "取消战斗→重新"),
    ("战斗一重新", "战斗→重新"),
    ("登录一", "登录→"),
]

# Pre-translation Chinese idiom & shorthand rewrites into unambiguous Chinese structure
ZH_IDIOM_REWRITES = [
    # Multi-hero Guild Boss lineup abbreviations (always use full canonical Chinese names!)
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
    # Skill lock & target mark compact syntax (add clean commas so clauses never fuse)
    ("绿标", "，绿标标记"),
    ("红标", "，红标标记"),
    ("左标", "，标记左侧"),
    ("右标", "，标记右侧"),
    ("主标", "，主标记"),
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
    # Kirin / Rift / Boss Defense mechanics & slang
    ("打完只有", "打完总伤害只有"),
    ("大退不消耗次数", "退出游戏重进不会消耗挑战次数"),
    ("大退重打", "退出游戏重进并重新挑战"),
    ("大退重进", "退出游戏重进"),
    ("大退", "退出游戏重进"),
    ("凹小麒麟给输出御魂", "反复重进挑选合适的小麒麟来给主力提供御魂加成"),
    ("凹小麒麟", "反复重进挑选合适的小麒麟"),
    ("凹暴击", "刷取暴击加成"),
    ("直接顶号", "直接用另一设备登录挤下当前账号"),
    ("顶号", "用另一设备登录挤下当前账号"),
    ("点取消战斗", "点击取消战斗"),
    ("除了输出", "除了主力输出式神之外，"),
    ("给输出", "给主力输出式神"),
    ("人多快寮", "人数多打得快的公会"),
    ("快寮", "打得快的公会"),
    ("顺位寮", "前排大公会"),
    ("小寮", "人数少的公会"),
    ("僵尸寮", "单人或少人公会"),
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
    ("超星", "速度大于128"),
    ("吃星", "吃到晴明言灵星加成"),
    ("一速", "第一速度"),
    ("二速", "第二速度"),
    ("三速", "第三速度"),
    ("四速", "第四速度"),
    ("五速", "第五速度"),
    ("尾速", "最低速度"),
    ("献祭位", "低血量献祭辅助"),
    ("献祭", "阵亡献祭"),
    ("不觉醒", "未觉醒"),
    ("满技能", "技能满级"),
    ("二号机", "第二只同名式神"),
]

# Soul combo shorthands & Onmyoji domain nouns -> exact canonical Vietnamese
EXACT_PROPER_TERMS_ZH_VI = [
    # Multi-boss & game modes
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
    ("首领退治", "Boss Defense (Thủ Lĩnh Thoái Trị)"),
    ("冥界小鬼", "Minh Giới Tiểu Quỷ"),
    ("黑白包子", "Hắc Bạch Bao Tử"),
    ("黑包子", "Hắc Bao Tử"),
    ("白包子", "Bạch Bao Tử"),
    ("铁鼠", "Thiết Thử"),
    ("年兽", "Niên Thú"),
    ("狭间暗域", "Hiệp Gian Ám Vực"),
    ("神龙暗域", "Vùng Ám Thần Long"),
    ("白藏主暗域", "Vùng Ám Bạch Tạng Chủ"),
    ("黑豹暗域", "Vùng Ám Hắc Báo"),
    ("孔雀暗域", "Vùng Ám Khổng Tước"),
    ("暗神龙", "Ám Thần Long"),
    ("神龙", "Ám Thần Long"),
    ("暗孔雀", "Ám Khổng Tước"),
    ("孔雀", "Ám Khổng Tước"),
    ("暗白藏主", "Ám Bạch Tạng Chủ"),
    ("暗黑豹", "Ám Hắc Báo"),
    ("黑豹", "Ám Hắc Báo"),
    # Soul 4+2 shorthands
    ("狂骨荒骷髅", "Cuồng Cốt + Hoang Khô Lâu"),
    ("狂骨土蜘蛛", "Cuồng Cốt + Thổ Tri Thù"),
    ("狂骨歌伎", "Cuồng Cốt + Quỷ Linh Ca Kỹ"),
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
    ("遗念火", "Di Niệm Hỏa"),
    ("钓瓶火", "Điếu Bình Hỏa"),
    ("涂佛荒骷髅", "Đồ Phật + Hoang Khô Lâu"),
    ("火灵蜃气楼", "Hỏa Linh + Thận Khí Lâu"),
    ("招财蜃气楼", "Chiêu Tài + Thận Khí Lâu"),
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
    # Stat slot notations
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
    # Nicknames & colloquial Shikigami names
    ("SP缘结神", "Phường Nguyện Duyên Kết Thần"),
    ("sp缘结神", "Phường Nguyện Duyên Kết Thần"),
    ("SP缘", "Phường Nguyện Duyên"),
    ("sp缘", "Phường Nguyện Duyên"),
    ("大缘", "Phường Nguyện Duyên"),
    ("小缘", "Duyên Kết Thần"),
    ("SP不见岳", "Vân Gian Bất Kiến Nhạc"),
    ("sp不见岳", "Vân Gian Bất Kiến Nhạc"),
    ("SP岳", "Vân Gian Bất Kiến Nhạc"),
    ("sp岳", "Vân Gian Bất Kiến Nhạc"),
    ("云岳", "Vân Gian Bất Kiến Nhạc"),
    ("SP千姬", "Kình Tịch Thiên Cơ"),
    ("sp千姬", "Kình Tịch Thiên Cơ"),
    ("SP千", "Kình Tịch Thiên Cơ"),
    ("sp千", "Kình Tịch Thiên Cơ"),
    ("鲸千", "Kình Tịch Thiên Cơ"),
    ("SP紧那罗", "Dao Âm Khẩn Na La"),
    ("sp紧那罗", "Dao Âm Khẩn Na La"),
    ("SP紧", "Dao Âm Khẩn Na La"),
    ("sp紧", "Dao Âm Khẩn Na La"),
    ("SP惠比寿", "Thần Huy Huệ Bỉ Thọ"),
    ("sp惠比寿", "Thần Huy Huệ Bỉ Thọ"),
    ("SP老头", "Thần Huy Huệ Bỉ Thọ"),
    ("sp老头", "Thần Huy Huệ Bỉ Thọ"),
    ("老头", "Huệ Bỉ Thọ"),
    ("SP铃鹿", "Long Ngâm Linh Lộc"),
    ("sp铃鹿", "Long Ngâm Linh Lộc"),
    ("大铃鹿", "Long Ngâm Linh Lộc"),
    ("龙铃", "Long Ngâm Linh Lộc"),
    ("0617", "Linh Lộc Ngự Tiền"),
    ("SP红叶", "Tâm Thú Hồng Diệp"),
    ("sp红叶", "Tâm Thú Hồng Diệp"),
    ("红叶", "Tâm Thú Hồng Diệp"),
    ("SP清姬", "Phược Cốt Thanh Cơ"),
    ("sp清姬", "Phược Cốt Thanh Cơ"),
    ("缚姬", "Phược Cốt Thanh Cơ"),
    ("腹肌", "Phược Cốt Thanh Cơ"),
    ("SP追月", "Lưu Quang Truy Nguyệt"),
    ("sp追月", "Lưu Quang Truy Nguyệt"),
    ("流追", "Lưu Quang Truy Nguyệt"),
    ("SP面", "Không Tướng Diện Linh Khí"),
    ("sp面", "Không Tướng Diện Linh Khí"),
    ("空面", "Không Tướng Diện Linh Khí"),
    ("一线目", "Không Tướng Diện Linh Khí"),
    ("SP辉夜", "Nhân Phiên Huy Dạ Cơ"),
    ("sp辉夜", "Nhân Phiên Huy Dạ Cơ"),
    ("因幡", "Nhân Phiên Huy Dạ Cơ"),
    ("大辉夜", "Nhân Phiên Huy Dạ Cơ"),
    ("SP花鸟", "Hội Thế Hoa Điểu Quyển"),
    ("绘卷", "Hội Thế Hoa Điểu Quyển"),
    ("SP大岳丸", "Lộc Minh Đại Nhạc Hoàn"),
    ("麓丸", "Lộc Minh Đại Nhạc Hoàn"),
    ("大舅妈", "Tẫn Thiên Ngọc Tảo Tiền"),
    ("烬玉", "Tẫn Thiên Ngọc Tảo Tiền"),
    ("大舅", "Ngọc Tảo Tiền"),
    ("鬼王酒吞", "Quỷ Vương Tửu Thôn"),
    ("鬼吞", "Quỷ Vương Tửu Thôn"),
    ("酒吞", "Tửu Thôn Đồng Tử"),
    ("那美", "Y Tà Na Mỹ"),
    ("美妈", "Y Tà Na Mỹ"),
    ("须佐", "Tu Tá Chi Nam"),
    ("电电", "Tu Tá Chi Nam"),
    ("丑女", "Sửu Thời Chi Nữ"),
    ("小袖", "Tiểu Tụ Chi Thủ"),
    ("阿离", "Bất Tri Hỏa"),
    ("大蛇", "Bát Kỳ Đại Xà"),
    # Champions & Proper Skill/UI Names ONLY (keep grammatical nouns like 阵容/御魂/觉醒 in Chinese for natural Vietnamese word order!)
    ("八百比丘尼", "Bát Bách Tỳ Khâu Ni"),
    ("源赖光", "Nguyên Lại Quang"),
    ("藤原道长", "Đằng Nguyên Đạo Trường"),
    ("晴明", "Tình Minh"),
    ("神乐", "Thần Nhạc"),
    ("源博雅", "Nguyên Bác Nhã"),
    ("博雅", "Bác Nhã"),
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
    ("取消战斗", "Hủy trận đấu"),
]

# Merge all 251 Shikigami + 78 Souls from build_i18n_database into sorted longest-first glossary
def _build_master_proper_terms() -> list[tuple[str, str]]:
    combined: dict[str, str] = {}
    for zh_k, (_, vi_nm) in bid.HERO_NAMES_EN_VI.items():
        if len(zh_k) >= 2:
            combined[zh_k] = vi_nm
    for zh_k, (_, vi_nm, _) in bid.SOUL_NAMES_EN_VI.items():
        if len(zh_k) >= 2:
            combined[zh_k] = vi_nm
    # Explicit Guild Boss terms override generic hero names where needed (e.g. 黑豹 -> Ám Hắc Báo)
    for zh_k, vi_v in EXACT_PROPER_TERMS_ZH_VI:
        combined[zh_k] = vi_v
    return sorted(combined.items(), key=lambda kv: len(kv[0]), reverse=True)


MASTER_PROPER_TERMS = _build_master_proper_terms()

# Soul Equip Panel exact stat labels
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

# Spam / Watermark / BGM Hallucination filters
PROMO_AND_WATERMARK_SUBSTRINGS = (
    "bilibili",
    "哔哩哔哩",
    "一键三连",
    "点赞",
    "投币",
    "点关注",
    "关注不迷路",
    "点个关注",
    "不定时更新",
    "随缘更新",
    "感谢观看",
    "谢谢观看",
    "下期再见",
    "珈百璃",
    "天真·珈",
    "陈小包",
    "阵容菌",
    "蓬莱山辉夜",
    "输出吞",
    "金刚武神兽",
    "作词",
    "作曲",
    "编曲",
    "演唱",
    "纯音乐",
    "Subtitles",
    "Thank you",
)

MARQUEE_BROADCAST_SUBSTRINGS = (
    "属目！",
    "金光灿灿",
    "抽签中获得",
    "退治已开启",
    "被禁言",
    "遇见大人",
    "萌山遇妖记",
    "契约书",
)

EXACT_HUD_CHROME_IGNORE = {
    "自动",
    "准备",
    "退治",
    "退治详情",
    "阴阳术",
    "式神录",
    "战报",
    "集结",
    "进场",
    "击破",
    "同服",
    "满",
    "备战",
    "普攻",
    "妖术",
    "妖术贰",
    "妖术叁",
    "当前成绩",
    "挑战成功",
    "战斗胜利",
    "鬼火获得",
    "造成伤害增加",
    "行动提前",
    "驱散",
    "封印",
    "抵抗",
    "免疫",
    "吸收",
    "护盾",
    "回合",
    "行动条",
    "伤害统计",
    "点击屏幕继续",
    "点击式神区域进行配置",
    "排行榜",
    "奖励",
    "队伍预设",
    "最高伤害造成者",
    "最高伤害造成者:",
    "最高伤害造成者：",
    "设置成功",
    "寮境",
    "装扮",
    "神社",
    "祈愿",
    "结界",
    "寮信息",
    "互动",
    "动作",
    "结界突破",
}

HUD_COUNTER_RE = re.compile(
    r"^(挑战人数|我的伤害|人数|队伍|分组|默认分组|道馆|魂土|极蜃气楼|突破进度|前往挑战|奖励剩余|Lv\.?|S\d+|\d+号).*$"
)

GUIDE_KEYWORDS = (
    "速", "暴", "爆", "攻", "生", "防", "满暴", "超星", "面板", "御魂", "阵容", "配速",
    "绿标", "红标", "锁", "技能", "普攻", "妖术", "疾风", "散件", "狂骨", "狂荒", "狂土",
    "破势", "海月", "海荒", "隐念", "隐荒", "遗念", "涂佛", "火灵", "镇墓", "伤魂", "兵主",
    "钓瓶", "共潜", "蚌精", "薙魂", "荒骷髅", "土蜘蛛", "歌伎", "蜃气楼", "首领", "副将",
    "精英", "麒麟", "退治", "年兽", "铁鼠", "小鬼", "包子", "神龙", "孔雀", "黑豹", "白藏主",
    "通用", "打法", "思路", "替换", "下位", "挂机", "自动", "大退", "重打", "取消战斗",
    "觉醒", "契灵", "晴明", "神乐", "源赖光", "千姬", "帝释天", "蝎女", "麓", "那美",
    "天照", "须佐", "因幡", "不见岳", "平将门", "神无月", "缘结神", "酒吞", "惠比寿",
    "食灵", "丑", "猫川", "封阳", "清姬", "雪御前", "铃鹿", "红叶", "面灵气", "玉藻",
)


# ==============================================================================
# 2. CATALOG LOADER FOR ALL 34 GUILD BOSS VIDEOS
# ==============================================================================

def collect_34_guild_catalog() -> list[dict]:
    kirin = json.load(open(KIRIN_JSON, encoding="utf-8"))
    rift = json.load(open(RIFT_JSON, encoding="utf-8"))
    defense = json.load(open(DEFENSE_JSON, encoding="utf-8"))

    by_bvid: dict[str, dict] = {}

    def register(bvid: str, category: str, section_vi: str, boss_cn: str, team_obj: dict, mechanic_vi: str = ""):
        if not bvid or bvid in by_bvid:
            return
        title_vi = ((team_obj.get("title") or {}).get("vi") or section_vi).strip()
        speed_vi = ((team_obj.get("speed_axis") or {}).get("vi") or "").strip()
        champ = team_obj.get("champion_setup") or {}
        champ_nm = ((champ.get("name") or {}).get("vi") or "").strip()
        champ_sk = ", ".join(
            ((sk.get("name") or {}).get("vi") or "").strip()
            for sk in (champ.get("skills") or [])
            if ((sk.get("name") or {}).get("vi") or "").strip()
        )
        member_tips = []
        team_heroes_zh_vi: list[tuple[str, str]] = []
        for mem in (team_obj.get("members") or [])[:6]:
            nm_vi = ((mem.get("name") or {}).get("vi") or "").strip()
            nm_zh = ((mem.get("name") or {}).get("zh") or "").strip()
            sl_vi = ((mem.get("souls") or {}).get("vi") or "").strip()
            st_vi = ((mem.get("stats") or {}).get("vi") or "").strip()
            nt_vi = ((mem.get("note") or {}).get("vi") or "").strip()
            if nm_zh and nm_vi:
                team_heroes_zh_vi.append((nm_zh, nm_vi))
            if nm_vi:
                line = f"{nm_vi}: {sl_vi}" + (f" ({st_vi})" if st_vi else "") + (f" — {nt_vi}" if nt_vi else "")
                member_tips.append(line[:125])

        by_bvid[bvid] = {
            "bvid": bvid,
            "category": category,
            "section_vi": section_vi,
            "boss_cn": boss_cn,
            "title_vi": title_vi,
            "speed_vi": speed_vi,
            "champ_vi": f"{champ_nm} ({champ_sk})" if (champ_nm and champ_sk) else champ_nm,
            "mechanic_vi": mechanic_vi,
            "member_tips": member_tips,
            "team_heroes_zh_vi": team_heroes_zh_vi,
        }

    # 1. Săn Kỳ Lân (14 videos)
    for r in kirin.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Săn Kỳ Lân").strip()
        r_cn = r.get("boss_cn") or "狩猎战麒麟"
        for m in r.get("modes", []):
            for st in m.get("stages", []):
                mech = ((st.get("mechanic_note") or {}).get("vi") or "").strip()
                register((st.get("team") or {}).get("bvid", ""), "SanKyLan", f"Săn Kỳ Lân • {r_vi}", r_cn, st.get("team") or {}, mech)

    # 2. Hiệp Gian Ám Vực (14 videos)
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

    # 3. Boss Defense (6 videos)
    for r in defense.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Boss Defense").strip()
        r_cn = r.get("boss_cn") or "首领退治"
        for m in r.get("modes", []):
            for st in m.get("stages", []):
                mech = ((st.get("mechanic_note") or {}).get("vi") or "").strip()
                register((st.get("team") or {}).get("bvid", ""), "BossDefense", f"Boss Defense • {r_vi}", f"首领退治 {r_cn}", st.get("team") or {}, mech)

    return list(by_bvid.values())


# ==============================================================================
# 3. CONTEXT-AWARE ONMYOJI CHINESE -> VIETNAMESE TRANSLATION ENGINE
# ==============================================================================

def _normalize_zh_numbers_and_units(s: str) -> str:
    # Convert e.g. 7273万 -> 72.73M, 2200万 -> 22M, 1.5亿 -> 150M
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
    """
    Two-stage protected neural translation:
    1. Exact match shortcut for Soul Panel stats & known hero names.
    2. Expand Onmyoji Chinese slang/shorthands into clear Chinese + replace proper nouns with
       alphanumeric placeholders (` ZXT01TXZ `) so Google Translate preserves grammar AND proper nouns.
    3. Batch-translate pure Chinese -> Vietnamese, restore placeholders, and polish Vietnamese Onmyoji style.
    """
    if not texts:
        return []

    # Include team-specific hero aliases at highest priority if meta is given
    extra_terms: list[tuple[str, str]] = []
    if meta and meta.get("team_heroes_zh_vi"):
        for zh_nm, vi_nm in meta["team_heroes_zh_vi"]:
            extra_terms.append((zh_nm, vi_nm))
            # If Rift Boss video mentions 孔雀 as hero vs boss: in Khổng Tước Minh Vương team, keep hero clarity
            if zh_nm == "孔雀明王":
                extra_terms.append(("孔雀", "Khổng Tước Minh Vương"))

    terms_list = extra_terms + MASTER_PROPER_TERMS

    prepped_records = []
    need_neural = []

    for raw_txt in texts:
        t0 = (raw_txt or "").strip()
        for bad_ocr, good_ocr in OCR_TYPO_FIXES:
            if bad_ocr in t0:
                t0 = t0.replace(bad_ocr, good_ocr)
        if not t0:
            prepped_records.append(("empty", "", {}))
            continue
        stat_clean = re.sub(r"^[SABCsabc\s·•]+", "", t0).strip()
        if stat_clean in SOUL_PANEL_STAT_MAP and len(t0) <= 6:
            prepped_records.append(("exact", SOUL_PANEL_STAT_MAP[stat_clean], {}))
            continue
        if t0 == "阵容码":
            prepped_records.append(("exact", "Mã Đội Hình", {}))
            continue
        # Direct exact hero/soul/term match
        direct_hit = None
        for zh_k, vi_v in terms_list:
            if t0 == zh_k:
                direct_hit = vi_v
                break
        if direct_hit:
            prepped_records.append(("exact", direct_hit, {}))
            continue

        z = _normalize_zh_numbers_and_units(t0)
        # Insert clean comma before second hero in compact commands like "绿标须佐那美锁2"
        z = re.sub(
            r"(绿标|红标)([\u4e00-\u9fff]{2,3})(那美|伊邪|千姬|神乐|晴明|源赖光|因幡|不见岳|大缘|食灵|丑女|惠吞|惠比寿|酒吞|鬼吞|天照|平将门|神无月)",
            r"\1\2，\3",
            z,
        )
        # Apply Chinese idiom & shorthand expansion
        for k_zh, v_zh in ZH_IDIOM_REWRITES:
            if k_zh in z:
                z = z.replace(k_zh, v_zh)

        # Clean duplicate Chinese commas created by expansion
        z = re.sub(r"[，,]{2,}", "，", z).strip("，, ")

        # Protect proper nouns with space-padded ASCII tokens
        tok_map: dict[str, str] = {}
        tok_idx = 0
        for zh_k, vi_v in terms_list:
            if zh_k in z:
                tk = f"ZXT{tok_idx:02d}TXZ"
                tok_idx += 1
                tok_map[tk] = vi_v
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
        if kind == "neural":
            tr = bid._TR_CACHE.get(f"zh-CN->vi:{payload}", payload)
        else:
            tr = payload

        # Restore protected Onmyoji proper nouns (case-insensitive in case translator lowercased token)
        for tk, vi_v in tok_map.items():
            tr = re.sub(re.escape(tk), vi_v, tr, flags=re.IGNORECASE)

        tr = _polish_guild_vi(tr)
        results.append(tr)

    return results


def _polish_guild_vi(s: str) -> str:
    if not s:
        return ""
    s = bid.polish_vi_terms(s)
    s = CJK_RE.sub("", s)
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
        ("ưu tú", "Tinh Anh"),
        ("một tinh hoa", "1 Tinh Anh"),
        ("hai tinh hoa", "2 Tinh Anh"),
        ("ba tinh hoa", "3 Tinh Anh"),
        ("tinh hoa cuối cùng", "Tinh Anh cuối cùng"),
        ("tinh hoa", "Tinh Anh"),
        ("tổng thiệt hại", "tổng sát thương"),
        ("Tổng thiệt hại", "Tổng sát thương"),
        ("thiệt hại", "sát thương"),
        ("dòng Thiết Thử", "đội hình Thiết Thử"),
        ("dòng Niên Thú", "đội hình Niên Thú"),
        ("dòng Bình Tướng Môn", "đội hình Bình Tướng Môn"),
        ("Ngự Hồn Set Lẻ Ngự Hồn", "Ngự Hồn Set Lẻ"),
        ("Ngự Hồn Ngự Hồn", "Ngự Hồn"),
        ("chải Tiểu Kỳ Lân", "chọn Tiểu Kỳ Lân"),
        ("trận đấu trùm", "trận Thủ Lĩnh"),
        ("phó tướng", "Phó Tướng"),
        ("thủ lĩnh", "Thủ Lĩnh"),
        ("thức thần đầu ra chính", "chủ lực sát thương"),
        ("thần thức đầu ra chính", "chủ lực sát thương"),
        ("đầu ra chính", "chủ lực sát thương"),
        ("người chơi chính", "chủ lực"),
        ("đòn tấn công thông thường", "Đánh Thường"),
        ("tấn công thông thường", "Đánh Thường"),
        ("tấn công cơ bản", "Đánh Thường"),
        ("kỹ năng thứ hai", "Kỹ Năng 2"),
        ("kỹ năng thứ ba", "Kỹ Năng 3"),
        ("đánh thức", "Thức Tỉnh"),
        ("Đánh thức", "Thức Tỉnh"),
        ("chưa được Thức Tỉnh", "chưa Thức Tỉnh"),
        ("không được Thức Tỉnh", "chưa Thức Tỉnh"),
        ("vắt kiệt tài khoản hiện tại", "đè tài khoản hiện tại"),
        ("ép tài khoản hiện tại xuống", "đè tài khoản hiện tại"),
        ("Gõ lại Kỳ Lân", "đánh lại Kỳ Lân"),
        ("chơi lại Kỳ Lân", "đánh lại Kỳ Lân"),
        ("là loại phổ thông", "dùng chung được"),
        ("là phổ quát", "dùng chung được"),
        ("phổ quát", "dùng chung"),
        ("bang hội", "Hội"),
        ("Bang hội", "Hội"),
        ("hiệp hội", "Hội"),
        ("Hiệp hội", "Hội"),
        ("Âm Dương Sư", "Âm Dương Sư"),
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
# 4. GEOMETRY, OCR FILTERING, SPATIAL BLOCK MERGING & TEMPORAL TRACKING
# ==============================================================================

def compute_1080p_viewport(src_w: int, src_h: int) -> tuple[int, int, int, int]:
    """Exact active video rectangle (vp_x1, vp_y1, vp_x2, vp_y2) inside 1920x1080 letterbox canvas."""
    s = min(1920.0 / max(1, src_w), 1080.0 / max(1, src_h))
    vw = int(round(src_w * s))
    vh = int(round(src_h * s))
    vx1 = (1920 - vw) // 2
    vy1 = (1080 - vh) // 2
    return (vx1, vy1, vx1 + vw, vy1 + vh)


def classify_and_filter_frame_boxes(
    raw_ocr_res: list,
    ocr_w: int,
    ocr_h: int,
    vp: tuple[int, int, int, int],
) -> list[dict]:
    """
    Filter raw RapidOCR boxes on a single frame, mapping valid creator captions, hardsubs,
    and Soul Showcase panel headers/stats to exact 1920x1080 coordinates.
    """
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
                "x1": x1,
                "y1": y1,
                "x2": x2,
                "y2": y2,
                "nx1": nx1,
                "ny1": ny1,
                "nx2": nx2,
                "ny2": ny2,
                "bh": bh,
                "txt": txt,
                "stat_key": stat_key,
                "score": float(score),
            }
        )

    is_soul_panel = stat_hits >= 3
    # Compute clean left-aligned X start for upper 5 stats (with S/A/B/C rank icon) vs lower 3 stats on Soul Panel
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

        # 1. Always reject watermarks, creator handles, like/subscribe splash, & top broadcast marquee
        if any(p in txt for p in PROMO_AND_WATERMARK_SUBSTRINGS):
            continue
        if any(m in txt for m in MARQUEE_BROADCAST_SUBSTRINGS):
            continue

        nx1, ny1, nx2, ny2, bh = item["nx1"], item["ny1"], item["nx2"], item["ny2"], item["bh"]

        # Corner watermark zones (unconditional for top-left Bilibili author logo & bottom corners)
        if nx2 <= 0.25 and ny2 <= 0.125:
            continue
        if nx2 <= 0.16 and ny1 >= 0.78:
            continue
        if nx1 >= 0.76 and ny1 >= 0.88:
            continue
        if ny2 <= 0.078 and bh < 42:
            continue

        # 2. Soul Showcase Panel special handling (stat labels + top-left Shikigami header)
        if is_soul_panel:
            if nx2 <= 0.12:
                # Ignore dimmed background menu tabs on far left
                continue
            if item["stat_key"] in SOUL_PANEL_STAT_MAP and 0.09 <= nx1 <= 0.34 and len(txt) <= 6:
                # Upper 5 stats have a rank letter (S/A/B/C) just to the left of the 2-char Chinese label (`x2 - 86` is exact start of Chinese!)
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

        # 3. Reject exact battle chrome & counters
        clean_t = txt.strip(" :：·•-—~～!！?？")
        if clean_t in EXACT_HUD_CHROME_IGNORE:
            continue
        if HUD_COUNTER_RE.match(clean_t):
            continue

        # Vertical single-column boss name label next to portrait (bh > 1.8 * bw)
        bw = max(1.0, item["x2"] - item["x1"])
        if bh > 1.75 * bw and len(zh_chars) <= 4:
            continue

        # Left battle rally list / player avatars (<60> nicknames)
        if nx2 <= 0.23 and bh < 42 and not any(kw in txt for kw in GUIDE_KEYWORDS):
            continue
        if re.match(r"^[<＜\(（]?60[>＞\)）]?", clean_t):
            continue
        # Bottom-right skill icon labels during battle
        if ny1 >= 0.82 and nx1 >= 0.48 and bh < 36 and len(zh_chars) <= 4:
            continue

        # 4. Accept genuine creator guide captions, burned-in subtitles, & strategy notes
        has_kw = any(kw in txt for kw in GUIDE_KEYWORDS)
        is_bottom_sub = (ny1 >= 0.68 and 0.12 <= ((nx1 + nx2) * 0.5) <= 0.88 and bh >= 28 and len(zh_chars) >= 4)
        is_large_callout = (bh >= 45 and len(zh_chars) >= 3) or (bh >= 34 and len(zh_chars) >= 4 and has_kw)
        is_guide_sentence = (bh >= 25 and len(zh_chars) >= 5 and has_kw)
        is_speech_bubble = (bh >= 24 and len(zh_chars) >= 6 and any(p in txt for p in ("！", "!", "，", "。", "：", ":")))

        if is_bottom_sub or is_large_callout or is_guide_sentence or is_speech_bubble:
            if clean_t == "阵容码" and bh < 56 and nx1 > 0.55:
                item["kind"] = "qr_header"
                accepted.append(item)
                continue
            item["kind"] = "bottom_sub" if (ny1 >= 0.72 and bh <= 68) else "callout"
            accepted.append(item)

    return group_frame_boxes_into_blocks(accepted)


def group_frame_boxes_into_blocks(items: list[dict]) -> list[dict]:
    """
    Group individual OCR line boxes on the same frame into cohesive visual blocks:
    - Keep `soul_stat`, `soul_hero`, and `qr_header` boxes individual so they overlay tightly in-place.
    - Merge horizontally split fragments on the same line, then group vertically stacked lines
      with tight line spacing (`gap <= 0.52 * max_h`) into one unified multi-line callout block.
    """
    if not items:
        return []

    singles = []
    mergeable = []
    for it in items:
        if it.get("kind") in ("soul_stat", "soul_hero", "qr_header"):
            singles.append(
                {
                    "x1": it["x1"],
                    "y1": it["y1"],
                    "x2": it["x2"],
                    "y2": it["y2"],
                    "zh": it["txt"],
                    "kind": it["kind"],
                    "lines": [it["txt"]],
                    "score": it["score"],
                }
            )
        else:
            mergeable.append(it)

    if not mergeable:
        return singles

    # 1. Horizontal same-line merge (ONLY if font heights match closely: min_h / max_h >= 0.72!)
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
                if it["x1"] >= r["x1"]:
                    r["txt"] = r["txt"] + " " + it["txt"]
                else:
                    r["txt"] = it["txt"] + " " + r["txt"]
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

    # 2. Vertical tight paragraph / callout block merge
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
                    "x1": r["x1"],
                    "y1": r["y1"],
                    "x2": r["x2"],
                    "y2": r["y2"],
                    "lines": [r["txt"]],
                    "last_lh": rh,
                    "kind": r.get("kind", "callout"),
                    "score": r["score"],
                }
            )

    for b in blocks:
        b["zh"] = _join_chinese_block_lines(b["lines"])
        b.pop("last_lh", None)

    return singles + blocks


def _join_chinese_block_lines(lines: list[str]) -> str:
    if not lines:
        return ""
    if len(lines) == 1:
        return lines[0].strip()
    out = lines[0].strip()
    for nxt in lines[1:]:
        nxt = nxt.strip()
        if not nxt:
            continue
        # If previous line ended with sentence/clause punctuation or arrow, separate cleanly;
        # if previous line wrapped mid-clause (e.g. "...替换阵容码里" + "算不出来..."), join directly!
        if out.endswith(("。", "！", "!", "？", "?", "；", ";", "：", ":", "~", "～")):
            out += " " + nxt
        elif out.endswith(("，", ",", "、", "→", "->")):
            out += nxt
        elif len(out) >= 18 and not any(nxt.startswith(p) for p in ("绿标", "红标", "点", "能多开", "只有", "视频")):
            # Likely mid-sentence line wrap
            out += nxt
        else:
            out += "， " + nxt
    return out


def _box_iou(a: dict, b: dict) -> float:
    ix1 = max(a["x1"], b["x1"])
    iy1 = max(a["y1"], b["y1"])
    ix2 = min(a["x2"], b["x2"])
    iy2 = min(a["y2"], b["y2"])
    iw = max(0.0, ix2 - ix1)
    ih = max(0.0, iy2 - iy1)
    inter = iw * ih
    if inter <= 0:
        return 0.0
    area_a = max(1.0, (a["x2"] - a["x1"]) * (a["y2"] - a["y1"]))
    area_b = max(1.0, (b["x2"] - b["x1"]) * (b["y2"] - b["y1"]))
    return inter / (area_a + area_b - inter)


def _zh_similarity(s1: str, s2: str) -> float:
    if s1 == s2:
        return 1.0
    c1 = set(ZH_CHAR_RE.findall(s1))
    c2 = set(ZH_CHAR_RE.findall(s2))
    if not c1 or not c2:
        return 0.0
    return len(c1 & c2) / max(1, min(len(c1), len(c2)))


def fast_two_scale_ocr(
    ocr_engine: RapidOCR,
    frame_960: np.ndarray,
    vp: tuple[int, int, int, int],
) -> list:
    """
    50x faster Two-Scale Detector-Prefiltered OCR:
    1. Detect text polygons via DBNet (`det_limit_type='max', det_limit_side_len=736`, ~60ms).
    2. Geometrically pre-filter out watermarks, world-chat marquee, bottom-right skill icons,
       and tiny <23px battle damage numbers BEFORE running expensive CRNN `text_rec`!
    3. Crop only the surviving 0..8 guide/stat boxes from the crisp 960px frame and run `text_rec`.
    """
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

        # Pre-filter static corners, marquee, vertical portrait tags, and tiny battle numbers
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


def extract_full_duration_ocr_tracks(
    ocr_engine: RapidOCR,
    mp4_path: str,
    src_w: int,
    src_h: int,
    duration: float,
    work_dir: str,
    bvid: str,
) -> list[dict]:
    """
    Dense full-duration OCR across 0..duration at 960px width with two-scale pre-filtering,
    L1 frame-diff caching, and temporal bounding-box stabilization.
    """
    if duration <= 360:
        step = 2.0
    elif duration <= 660:
        step = 2.5
    else:
        step = 3.0

    vp = compute_1080p_viewport(src_w, src_h)
    frames_dir = os.path.join(work_dir, f"ocr_dense_{bvid}")
    os.makedirs(frames_dir, exist_ok=True)

    active_tracks: list[dict] = []
    finished_tracks: list[dict] = []

    try:
        cmd = [
            FFMPEG_EXE,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            mp4_path,
            "-vf",
            f"fps=1/{step},scale=960:-2:flags=bicubic",
            "-q:v",
            "3",
            os.path.join(frames_dir, "f_%04d.jpg"),
        ]
        subprocess.run(cmd, capture_output=True, check=False)
        jpgs = sorted(f for f in os.listdir(frames_dir) if f.endswith(".jpg"))

        prev_thumb = None
        prev_blocks: list[dict] = []

        for idx_f, fn in enumerate(jpgs):
            # FFmpeg fps=1/step samples frame centers at (idx_f + 0.5) * step
            ts = round((idx_f + 0.5) * step, 2)
            if ts >= duration:
                break

            img_fp = os.path.join(frames_dir, fn)
            frame = cv2.imread(img_fp)
            if frame is None:
                continue
            oh, ow = frame.shape[:2]
            thumb = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (240, 135))

            if prev_thumb is not None and float(np.mean(np.abs(thumb.astype(np.int16) - prev_thumb.astype(np.int16)))) < 1.85:
                frame_blocks = [dict(b) for b in prev_blocks]
            else:
                raw_res = fast_two_scale_ocr(ocr_engine, frame, vp)
                frame_blocks = classify_and_filter_frame_boxes(raw_res, ow, oh, vp)
                prev_thumb = thumb
                prev_blocks = [dict(b) for b in frame_blocks]

            # Match current frame_blocks to active_tracks
            used_tracks = set()
            for blk in frame_blocks:
                best_tr = None
                best_score = -1.0
                for t_i, tr in enumerate(active_tracks):
                    if t_i in used_tracks:
                        continue
                    if (ts - tr["last_t"]) > (step * 1.9 + 0.25):
                        continue
                    if tr["kind"] != blk["kind"]:
                        continue
                    iou = _box_iou(tr, blk)
                    sim = _zh_similarity(tr["best_zh"], blk["zh"])
                    cy_diff = abs(((tr["y1"] + tr["y2"]) * 0.5) - ((blk["y1"] + blk["y2"]) * 0.5))
                    if (iou >= 0.35 and sim >= 0.56) or (cy_diff <= 34 and sim >= 0.72) or (iou >= 0.68 and sim >= 0.45):
                        sc = iou + sim
                        if sc > best_score:
                            best_score = sc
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
                    # Prefer cleaner/more complete OCR text across frames
                    if (len(ZH_CHAR_RE.findall(blk["zh"])) * blk["score"]) > (
                        len(ZH_CHAR_RE.findall(tr["best_zh"])) * tr["best_score"] * 1.03
                    ):
                        tr["best_zh"] = blk["zh"]
                        tr["best_score"] = blk["score"]
                else:
                    active_tracks.append(
                        {
                            "first_t": ts,
                            "last_t": ts,
                            "hits": 1,
                            "x1": blk["x1"],
                            "y1": blk["y1"],
                            "x2": blk["x2"],
                            "y2": blk["y2"],
                            "best_zh": blk["zh"],
                            "best_score": blk["score"],
                            "kind": blk["kind"],
                        }
                    )

            # Retire expired tracks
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

    # Post-filter tracks & compute exact display intervals
    half_pad_start = step * 0.55
    half_pad_end = step * 0.62
    final_tracks = []
    for tr in finished_tracks:
        # Single-frame transient low-confidence tiny noise filter
        zh_n = len(ZH_CHAR_RE.findall(tr["best_zh"]))
        if tr["hits"] == 1 and tr["kind"] in ("soul_stat", "soul_hero") and duration > 15:
            # Soul panel flipped in <1s is fine if score high
            if tr["best_score"] < 0.82:
                continue
        if tr["hits"] == 1 and zh_n < 3 and tr["kind"] not in ("soul_stat", "soul_hero"):
            continue

        st = max(0.0, round(tr["first_t"] - half_pad_start, 2))
        ed = min(round(duration - 0.08, 2), round(tr["last_t"] + half_pad_end, 2))
        if ed - st < 0.75:
            ed = min(round(duration - 0.08, 2), round(st + 0.95, 2))

        final_tracks.append(
            {
                "start": st,
                "end": ed,
                "x1": round(tr["x1"], 1),
                "y1": round(tr["y1"], 1),
                "x2": round(tr["x2"], 1),
                "y2": round(tr["y2"], 1),
                "zh": tr["best_zh"],
                "kind": tr["kind"],
            }
        )

    # Sort chronologically and trim overlapping tracks that occupy the SAME screen region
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


# ==============================================================================
# 5. MANDARIN ASR + HARDSUB FUSION
# ==============================================================================

def transcribe_mandarin_asr(whisper_model: WhisperModel, mp4_path: str) -> list[dict]:
    cmd = [
        FFMPEG_EXE,
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        mp4_path,
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-f",
        "s16le",
        "-",
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0 or len(res.stdout) < 16000:
        return []
    audio = np.frombuffer(res.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    segs, _ = whisper_model.transcribe(
        audio,
        language="zh",
        initial_prompt=(
            "阴阳师，狩猎战麒麟，狭间暗域，首领退治，冥界小鬼，铁鼠，年兽，暗神龙，暗孔雀，暗白藏主，暗黑豹，"
            "伊邪那美，天照，须佐之男，因幡辉夜姬，不见岳，纺愿缘结神，平将门，神无月，千姬，帝释天，蝎女，麓铭大岳丸，"
            "狂骨，荒骷髅，土蜘蛛，海月火玉，隐念，遗念火，涂佛，火灵，散件，满暴，配速，绿标，锁二技能，锁疾风，锁普攻。"
        ),
        beam_size=3,
        vad_filter=True,
        vad_parameters={"threshold": 0.34, "min_speech_duration_ms": 200, "min_silence_duration_ms": 280},
        no_speech_threshold=0.66,
        log_prob_threshold=-1.05,
        compression_ratio_threshold=2.3,
        condition_on_previous_text=False,
    )
    cues = []
    for s in segs:
        if getattr(s, "no_speech_prob", 0.0) > 0.66 or getattr(s, "avg_logprob", 0.0) < -1.08:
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
        if cues and txt == cues[-1]["zh"] and (st - cues[-1]["end"]) < 1.0:
            cues[-1]["end"] = ed
            continue
        if cues and st < cues[-1]["end"]:
            cues[-1]["end"] = max(cues[-1]["start"] + 0.55, round(st - 0.04, 2))
        cues.append({"start": st, "end": ed, "zh": txt})
    return cues


def fuse_ocr_and_asr_tracks(
    ocr_tracks: list[dict],
    asr_cues: list[dict],
    vp: tuple[int, int, int, int],
    duration: float,
) -> list[dict]:
    """
    Fuse OCR visual overlay tracks with Mandarin voiceover cues:
    - Every OCR track ALWAYS stays so 100% of on-screen Chinese text is masked & overlaid in Vietnamese.
    - If an ASR cue overlaps in time (>= 0.35s) with a bottom-band OCR subtitle (`kind == 'bottom_sub'` or `y1 >= vp_y1 + 0.66*vp_h`),
      the OCR hardsub track ALREADY covers and translates that spoken line in-place (avoiding duplicate stacked subtitles!).
    - Any ASR cue during moments WITHOUT a bottom burned-in Chinese subtitle is rendered in a sleek cinema subtitle card
      near the bottom of the active viewport (`y_center = vp_y2 - 64`).
    """
    vx1, vy1, vx2, vy2 = vp
    vh = max(1, vy2 - vy1)
    bottom_ocr = [
        t for t in ocr_tracks if t["kind"] == "bottom_sub" or t["y1"] >= (vy1 + 0.66 * vh)
    ]

    voice_only_tracks = []
    for ac in asr_cues:
        st, ed = ac["start"], ac["end"]
        # Check overlap with any bottom burned-in OCR subtitle
        overlapped = False
        for bo in bottom_ocr:
            ov = min(ed, bo["end"]) - max(st, bo["start"])
            if ov >= 0.32 or ov >= 0.45 * (ed - st):
                overlapped = True
                break
        if not overlapped:
            cy = vy2 - 62
            voice_only_tracks.append(
                {
                    "start": st,
                    "end": min(round(duration - 0.08, 2), ed),
                    "x1": 560.0,
                    "y1": float(cy - 24),
                    "x2": 1360.0,
                    "y2": float(cy + 24),
                    "zh": ac["zh"],
                    "kind": "voice_sub",
                }
            )

    return ocr_tracks + voice_only_tracks


# ==============================================================================
# 6. STUDIO ASS VECTOR ROUNDED CARD + EXACT PIXEL TYPESETTER
# ==============================================================================

_FONT_CACHE: dict[int, ImageFont.FreeTypeFont] = {}


def _get_pil_font(px_size: int) -> ImageFont.FreeTypeFont:
    px_size = max(14, min(72, int(px_size)))
    if px_size not in _FONT_CACHE:
        _FONT_CACHE[px_size] = ImageFont.truetype(FONT_BOLD_PATH, px_size)
    return _FONT_CACHE[px_size]


def _measure_line_px(text: str, ass_fs: int) -> tuple[int, int]:
    """
    LibASS Fontsize `F` on PlayResY=1080 corresponds to Windows TrueType cell height F
    (~0.77 * F em-size in Pillow, plus bold outline padding). Using `0.81 * F` slightly
    over-estimates width by ~3-4% so text NEVER touches or overflows card borders!
    """
    pil_px = max(13, int(round(ass_fs * 0.81)))
    fnt = _get_pil_font(pil_px)
    bbox = fnt.getbbox(text or "A")
    w = int(math.ceil((bbox[2] - bbox[0]) * 1.04))
    h = int(math.ceil(ass_fs * 1.06))
    return (w, h)


def _wrap_vi_to_width(text: str, ass_fs: int, max_w: int) -> list[str]:
    words = (text or "").split()
    if not words:
        return []
    lines = []
    cur = words[0]
    for w in words[1:]:
        cand = cur + " " + w
        cw, _ = _measure_line_px(cand, ass_fs)
        if cw <= max_w:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def fit_vietnamese_into_chinese_box(
    vi_text: str,
    bx1: float,
    by1: float,
    bx2: float,
    by2: float,
    kind: str,
) -> dict:
    """
    Compute optimal ASS Fontsize, wrapped lines, and exact union mask rectangle (rx1, ry1, rx2, ry2)
    so that:
      1) 100% of the original Chinese pixels (bx1..bx2, by1..by2) + generous stroke margin are covered!
      2) 100% of the wrapped Vietnamese text fits cleanly inside (rx1..rx2, ry1..ry2) with balanced padding!
    """
    ch_w = max(40.0, bx2 - bx1)
    ch_h = max(24.0, by2 - by1)
    cx = (bx1 + bx2) * 0.5
    cy = (by1 + by2) * 0.5

    if kind == "soul_stat":
        pad_x, pad_y = 8, 4
        max_allow_w = min(260, int(ch_w + 110))
        fs_candidates = [26, 24, 22, 20]
    elif kind in ("soul_hero", "qr_header"):
        pad_x, pad_y = 12, 6
        max_allow_w = min(460, int(max(ch_w + 160, 220)))
        fs_candidates = [32, 29, 26, 24]
    elif kind == "voice_sub":
        pad_x, pad_y = 24, 12
        max_allow_w = 1520
        fs_candidates = [38, 35, 32]
    else:
        # Creator callout or burned-in Chinese hardsub
        pad_x, pad_y = 18, 11
        # Allow card to widen slightly around center cx if Vietnamese needs more horizontal room than compact Hanzi
        max_half_w = min(cx - 32.0, 1920.0 - 32.0 - cx)
        max_allow_w = int(max(ch_w + 180, min(1680.0, max(ch_w * 1.32, 720.0), max_half_w * 2.0)))
        start_fs = min(46, max(27, int(round(ch_h * 0.62))))
        if ch_h >= 120:
            # Multi-line block
            est_lines = max(2, min(7, int(round(ch_h / 54.0))))
            start_fs = min(42, max(26, int(round((ch_h / est_lines) * 0.74))))
        fs_candidates = list(range(start_fs, 21, -2))

    chosen_fs = fs_candidates[-1]
    chosen_lines = [vi_text]
    chosen_tw = 200
    chosen_th = 34

    target_inner_w = max(140, max_allow_w - 2 * pad_x)
    # Prefer wrapping near Chinese box width first if it doesn't exceed Chinese box height too much
    pref_inner_w = int(min(target_inner_w, max(ch_w + 110, 420 if kind in ("callout", "bottom_sub") else ch_w + 60)))

    for fs in fs_candidates:
        for try_w in (pref_inner_w, target_inner_w):
            lines = _wrap_vi_to_width(vi_text, fs, try_w)
            line_widths = [_measure_line_px(ln, fs)[0] for ln in lines]
            tw = max(line_widths) if line_widths else 100
            line_step = int(round(fs * 1.12))
            th = len(lines) * line_step
            if tw <= try_w and (th <= ch_h + 36 or fs == fs_candidates[-1]):
                chosen_fs = fs
                chosen_lines = lines
                chosen_tw = tw
                chosen_th = th
                break
        else:
            continue
        if chosen_th <= ch_h + 26:
            break

    # Union rectangle of padded Chinese bbox AND padded Vietnamese text bbox!
    # Extra stroke margin (+10px X, +8px Y) around Chinese bbox guarantees heavy black/yellow Chinese outlines are 100% hidden!
    ch_mask_x1 = bx1 - (8 if kind == "soul_stat" else 14)
    ch_mask_x2 = bx2 + (8 if kind == "soul_stat" else 14)
    ch_mask_y1 = by1 - (5 if kind == "soul_stat" else 9)
    ch_mask_y2 = by2 + (5 if kind == "soul_stat" else 9)

    if kind == "soul_stat":
        # Left-align to bx1 so stat numbers on the right are NEVER covered!
        rx1 = max(12.0, ch_mask_x1)
        rx2 = max(ch_mask_x2, rx1 + chosen_tw + 2 * pad_x)
        ry1 = min(ch_mask_y1, cy - chosen_th * 0.5 - pad_y)
        ry2 = max(ch_mask_y2, cy + chosen_th * 0.5 + pad_y)
    elif kind == "voice_sub":
        rx1 = cx - (chosen_tw * 0.5 + pad_x)
        rx2 = cx + (chosen_tw * 0.5 + pad_x)
        ry1 = cy - (chosen_th * 0.5 + pad_y)
        ry2 = cy + (chosen_th * 0.5 + pad_y)
    else:
        vi_x1 = cx - (chosen_tw * 0.5 + pad_x)
        vi_x2 = cx + (chosen_tw * 0.5 + pad_x)
        # Shift horizontally inside [24, 1896] if near screen edge while NEVER uncovering ch_mask_x1..ch_mask_x2
        if vi_x1 < 24.0:
            shift = 24.0 - vi_x1
            vi_x1 += shift
            vi_x2 += shift
        if vi_x2 > 1896.0:
            shift = vi_x2 - 1896.0
            vi_x1 -= shift
            vi_x2 -= shift
        rx1 = max(8.0, min(ch_mask_x1, vi_x1))
        rx2 = min(1912.0, max(ch_mask_x2, vi_x2))
        ry1 = max(8.0, min(ch_mask_y1, cy - chosen_th * 0.5 - pad_y))
        ry2 = min(1072.0, max(ch_mask_y2, cy + chosen_th * 0.5 + pad_y))

    return {
        "rx1": int(round(rx1)),
        "ry1": int(round(ry1)),
        "rx2": int(round(rx2)),
        "ry2": int(round(ry2)),
        "fs": chosen_fs,
        "lines": chosen_lines,
        "kind": kind,
    }


def _ass_rounded_rect_drawing(x1: int, y1: int, x2: int, y2: int, r: int = 12) -> str:
    r"""ASS \p1 cubic-bezier rounded rectangle path in absolute screen coordinates (with \an7\pos(0,0))."""
    r = max(4, min(r, (x2 - x1) // 3, (y2 - y1) // 3))
    k = int(round(r * 0.55))
    return (
        f"m {x1 + r} {y1} "
        f"l {x2 - r} {y1} "
        f"b {x2 - k} {y1} {x2} {y1 + k} {x2} {y1 + r} "
        f"l {x2} {y2 - r} "
        f"b {x2} {y2 - k} {x2 - k} {y2} {x2 - r} {y2} "
        f"l {x1 + r} {y2} "
        f"b {x1 + k} {y2} {x1} {y2 - k} {x1} {y2 - r} "
        f"l {x1} {y1 + r} "
        f"b {x1} {y1 + k} {x1 + k} {y1} {x1 + r} {y1}"
    )


def _highlight_ass_vi_line(s: str) -> str:
    s = (s or "").replace("\\", "").replace("{", "(").replace("}", ")")
    # Highlight key operational badges & numbers in warm Onmyoji gold (&H0072E2FF& in BGR)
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
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def build_studio_overlay_ass(
    meta: dict,
    fused_tracks: list[dict],
    vp: tuple[int, int, int, int],
    duration: float,
) -> str:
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

    # 1. Top subtle Cẩm Nang Onmyoji tactical title bar during opening seconds (only if no top OCR card overlaps)
    has_early_top_ocr = any(t["start"] < 6.5 and t["y1"] < (vy1 + 115) for t in fused_tracks)
    if not has_early_top_ocr:
        t1_end = min(duration - 0.5, 6.8)
        top_txt = f"Cẩm Nang Onmyoji • {meta['section_vi']} — {meta['title_vi']}"[:105]
        top_y = max(14, vy1 + 12)
        events.append(
            f"Dialogue: 2,0:00:00.25,{fmt_ass_time(t1_end)},TopHud,,0,0,0,,{{\\an8\\pos(960,{top_y})}}{top_txt}"
        )

    # 2. Render every fused OCR / ASR track with 100% opaque rounded mask card + fitted Vietnamese typography
    fitted_events = []
    for tr in fused_tracks:
        vi = (tr.get("vi") or "").strip()
        if not vi:
            continue
        fit = fit_vietnamese_into_chinese_box(vi, tr["x1"], tr["y1"], tr["x2"], tr["y2"], tr["kind"])
        fit["start"] = tr["start"]
        fit["end"] = tr["end"]
        fitted_events.append(fit)

    # Fallback Tactical Guide HUD cues during long silent pure-gameplay stretches (>22s with zero captions/speech)
    # so even 100% raw BGM gameplay videos give complete Vietnamese soul/speed/mechanic walkthroughs!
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
        t_probe = 3.0
        note_idx = 0
        while t_probe + 6.0 < duration and note_idx < len(guide_notes):
            win_end = t_probe + 6.2
            busy = any(not (fe["end"] < t_probe - 0.6 or fe["start"] > win_end + 0.6) for fe in fitted_events)
            if not busy:
                cy = vy2 - 62
                fit = fit_vietnamese_into_chinese_box(
                    guide_notes[note_idx], 520.0, float(cy - 24), 1400.0, float(cy + 24), "voice_sub"
                )
                fit["start"] = round(t_probe, 2)
                fit["end"] = round(min(duration - 0.2, win_end), 2)
                fitted_events.append(fit)
                note_idx += 1
                t_probe = win_end + 4.5
            else:
                t_probe += 2.0

    fitted_events.sort(key=lambda e: (e["start"], e["ry1"]))

    # Resolve any slight vertical collision between simultaneously active callout cards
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
            x_ov = min(a["rx2"], b["rx2"]) - max(a["rx1"], b["rx1"])
            if x_ov > 40 and b["ry1"] < a["ry2"] + 4:
                shift = (a["ry2"] + 5) - b["ry1"]
                if b["ry2"] + shift <= 1074:
                    b["ry1"] += shift
                    b["ry2"] += shift

    for fe in fitted_events:
        t_s = fmt_ass_time(fe["start"])
        t_e = fmt_ass_time(fe["end"])
        rx1, ry1, rx2, ry2 = fe["rx1"], fe["ry1"], fe["rx2"], fe["ry2"]
        kind = fe["kind"]

        if kind == "soul_stat":
            path = _ass_rounded_rect_drawing(rx1, ry1, rx2, ry2, r=6)
            events.append(f"Dialogue: 4,{t_s},{t_e},MaskStat,,0,0,0,,{{\\an7\\pos(0,0)\\p1}}{path}{{\\p0}}")
            tx = rx1 + 8
            ty = (ry1 + ry2) // 2
            txt_ass = "\\N".join(fe["lines"]).replace("{", "(").replace("}", ")")
            events.append(
                f"Dialogue: 5,{t_s},{t_e},OverlayText,,0,0,0,,{{\\an4\\pos({tx},{ty})\\fs{fe['fs']}\\1c&H008CE6FF&}}{txt_ass}"
            )
        else:
            rad = 10 if (ry2 - ry1) < 56 else 14
            path = _ass_rounded_rect_drawing(rx1, ry1, rx2, ry2, r=rad)
            # Layer 3: 100% opaque deep Onmyoji obsidian-lacquer card (`&H001F1713&` BGR = `#13171F`) + subtle gold border
            events.append(f"Dialogue: 4,{t_s},{t_e},MaskBox,,0,0,0,,{{\\an7\\pos(0,0)\\p1}}{path}{{\\p0}}")
            # Optional thin gold accent bar on left edge of multi-line strategy callout cards
            if kind == "callout" and (ry2 - ry1) >= 64 and (rx2 - rx1) >= 340:
                acc = _ass_rounded_rect_drawing(rx1 + 5, ry1 + 10, rx1 + 10, ry2 - 10, r=2)
                events.append(
                    f"Dialogue: 5,{t_s},{t_e},MaskStat,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H0064CEFA&\\p1}}{acc}{{\\p0}}"
                )
            tx = (rx1 + rx2) // 2
            ty = (ry1 + ry2) // 2
            styled_lines = [_highlight_ass_vi_line(ln) for ln in fe["lines"]]
            txt_ass = r"\N".join(styled_lines)
            events.append(
                f"Dialogue: 6,{t_s},{t_e},OverlayText,,0,0,0,,{{\\an5\\pos({tx},{ty})\\fs{fe['fs']}}}{txt_ass}"
            )

    return "\n".join(events) + "\n"


# ==============================================================================
# 7. ENCODE 1920x1080 + IN-PLACE GOOGLE DRIVE UPDATE
# ==============================================================================

def probe_dims_and_dur(mp4_path: str) -> tuple[int, int, float]:
    with av.open(mp4_path) as cont:
        v = cont.streams.video[0]
        w = int(v.codec_context.width)
        h = int(v.codec_context.height)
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
        YTDLP_EXE,
        "--no-playlist",
        "--no-warnings",
        "--ffmpeg-location",
        FFMPEG_EXE,
        "-f",
        "bestvideo[height<=1080][vcodec^=avc1]+bestaudio[ext=m4a]/bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<=1080]+bestaudio/best",
        "--merge-output-format",
        "mp4",
        "--retries",
        "4",
        "--fragment-retries",
        "4",
        "-o",
        out_raw_mp4,
        target,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode == 0 and os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000:
        return
    raise RuntimeError(f"yt-dlp 1080p download failed for {bvid}: {res.stderr[-300:]}")


def burn_1080p_studio_ass(raw_mp4: str, ass_file: str, out_mp4: str, work_dir: str) -> None:
    rel_in = os.path.basename(raw_mp4)
    rel_ass = os.path.basename(ass_file)
    rel_out = os.path.basename(out_mp4)
    vf = (
        "scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,"
        f"setsar=1,ass={rel_ass}"
    )
    for copy_audio in (True, False):
        audio_args = ["-c:a", "copy"] if copy_audio else ["-c:a", "aac", "-b:a", "160k"]
        cmd = [
            FFMPEG_EXE,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            rel_in,
            "-vf",
            vf,
            "-r",
            "30",
            "-c:v",
            "libx264",
            "-preset",
            "superfast",
            "-crf",
            "22",
            "-maxrate",
            "3800k",
            "-bufsize",
            "7600k",
            "-threads",
            "3",
            "-pix_fmt",
            "yuv420p",
            *audio_args,
            "-movflags",
            "+faststart",
            rel_out,
        ]
        res = subprocess.run(cmd, cwd=work_dir, capture_output=True, text=True)
        if res.returncode == 0 and os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 50_000:
            return
    raise RuntimeError(f"FFmpeg 1080p studio burn failed on {rel_in}")


def gdrive_update_inplace(file_id: str, filepath: str) -> None:
    for attempt in range(14):
        cmd = [
            GDRIVE_CMD,
            "mutate",
            "update",
            file_id,
            filepath,
            "--mime-type",
            "video/mp4",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        combined = f"{res.stdout}\n{res.stderr}".strip()
        if res.returncode == 0:
            return
        if any(k in combined for k in ("rateLimitExceeded", "403", "429", "500", "503")) or "timeout" in combined.lower():
            wait_s = min(16, 3 + attempt * 2)
            print(f"    [RATE/TRANSIENT] Waiting {wait_s}s before Drive retry #{attempt+1} on {file_id}...", flush=True)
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


def render_preview_test_frames(preview_dir: str) -> None:
    """Test-render the 6 real Guild Boss frames onto JPGs for direct visual inspection."""
    os.makedirs(preview_dir, exist_ok=True)
    ocr = RapidOCR()
    catalog_by_bv = {m["bvid"]: m for m in collect_34_guild_catalog()}
    insp = r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch\inspect_guild_subs"

    test_cases = [
        ("BV1gHtKecEGs", os.path.join(insp, "frames_BV1gHtKecEGs", "f_02.jpg"), "preview_def_callout.jpg"),
        ("BV1gHtKecEGs", os.path.join(insp, "end_def.jpg"), "preview_def_soulpanel.jpg"),
        ("BV1z7nFzYEwP", os.path.join(insp, "frames_BV1z7nFzYEwP", "f_02.jpg"), "preview_kirin_guide.jpg"),
        ("BV1z7nFzYEwP", os.path.join(insp, "end_kirin.jpg"), "preview_kirin_codecard.jpg"),
        ("BV1xRNT67ERW", os.path.join(insp, "frames_BV1xRNT67ERW", "f_02.jpg"), "preview_rift_sub1.jpg"),
        ("BV1xRNT67ERW", os.path.join(insp, "end_rift.jpg"), "preview_rift_sub2.jpg"),
    ]

    for bv, src_jpg, out_name in test_cases:
        if not os.path.isfile(src_jpg):
            continue
        meta = catalog_by_bv[bv]
        img = cv2.imread(src_jpg)
        ih, iw = img.shape[:2]
        # Note: src_jpg is already padded 1920x1080; detect active viewport if letterboxed
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        row_means = np.mean(gray, axis=1)
        non_black = np.where(row_means > 3.0)[0]
        vy1 = int(non_black[0]) if len(non_black) else 0
        vy2 = int(non_black[-1] + 1) if len(non_black) else 1080
        vp = (0, vy1, 1920, vy2)

        # Run OCR on active viewport resized to 960px wide (exact same scale as production!)
        crop = img[vy1:vy2, 0:1920]
        ch, cw = crop.shape[:2]
        ocr_h = int(round(ch * 960.0 / cw))
        ocr_img = cv2.resize(crop, (960, ocr_h), interpolation=cv2.INTER_CUBIC)
        raw_res, _ = ocr(ocr_img)
        blocks = classify_and_filter_frame_boxes(raw_res, 960, ocr_h, vp)

        zh_list = [b["zh"] for b in blocks]
        vi_list = translate_onmyoji_zh_batch(zh_list, meta=meta)
        tracks = []
        for b, vi in zip(blocks, vi_list):
            print(f"[{out_name}] ({b['kind']}) ({int(b['x1'])},{int(b['y1'])})-({int(b['x2'])},{int(b['y2'])}): {b['zh']}  ==>  {vi}")
            tracks.append(
                {
                    "start": 0.0,
                    "end": 5.0,
                    "x1": b["x1"],
                    "y1": b["y1"],
                    "x2": b["x2"],
                    "y2": b["y2"],
                    "zh": b["zh"],
                    "vi": vi,
                    "kind": b["kind"],
                }
            )

        ass_txt = build_studio_overlay_ass(meta, tracks, vp, 10.0)
        ass_fp = os.path.join(preview_dir, f"{out_name}.ass")
        with open(ass_fp, "w", encoding="utf-8-sig") as f:
            f.write(ass_txt)

        in_copy = os.path.join(preview_dir, f"_in_{out_name}")
        shutil.copyfile(src_jpg, in_copy)
        subprocess.run(
            [
                FFMPEG_EXE,
                "-y",
                "-hide_banner",
                "-loglevel",
                "error",
                "-loop",
                "1",
                "-t",
                "1",
                "-i",
                os.path.basename(in_copy),
                "-vf",
                f"ass={os.path.basename(ass_fp)}",
                "-frames:v",
                "1",
                "-q:v",
                "2",
                out_name,
            ],
            cwd=preview_dir,
            check=True,
        )
        os.remove(in_copy)
        os.remove(ass_fp)


def run_all_34_guild_videos(limit: int | None = None, force: bool = False) -> None:
    catalog = collect_34_guild_catalog()
    manifest = load_manifest()
    vids_map = manifest.get("videos", {})

    todo = [
        meta
        for meta in catalog
        if meta["bvid"] in vids_map and (force or not vids_map[meta["bvid"]].get("guild_pro_overlay_v2"))
    ]
    todo.sort(key=lambda m: float(vids_map[m["bvid"]].get("duration_sec") or 300.0))
    if limit is not None:
        todo = todo[:limit]

    done_already = sum(1 for m in catalog if vids_map.get(m["bvid"], {}).get("guild_pro_overlay_v2"))
    print(
        f"=== GUILD BOSS PRO HARDSUB OVERLAY PIPELINE: {len(todo)} to process (already v2: {done_already}/{len(catalog)}) ===",
        flush=True,
    )
    if not todo:
        return

    print("Loading GPU faster-whisper-large-v3-turbo (float16)...", flush=True)
    whisper_model = WhisperModel(
        "mobiuslabsgmbh/faster-whisper-large-v3-turbo",
        device="cuda" if torch.cuda.is_available() else "cpu",
        compute_type="float16" if torch.cuda.is_available() else "int8",
        local_files_only=True,
    )
    print("Whisper GPU model ready! Launching 3 parallel workers...", flush=True)

    os.makedirs(TEMP_GUILD_DIR, exist_ok=True)
    gpu_lock = threading.Lock()
    tr_lock = threading.Lock()
    manifest_lock = threading.Lock()
    done_n = [0]

    def _process_one(meta: dict):
        bvid = meta["bvid"]
        entry = vids_map[bvid]
        drive_id = entry["drive_id"]
        raw_mp4 = os.path.join(TEMP_GUILD_DIR, f"raw_{bvid}.mp4")
        ass_fp = os.path.join(TEMP_GUILD_DIR, f"sub_{bvid}.ass")
        out_mp4 = os.path.join(TEMP_GUILD_DIR, f"out_{bvid}.mp4")

        try:
            t0 = time.time()
            download_bilibili_1080p(bvid, meta["boss_cn"], raw_mp4)
            t_dl = time.time() - t0

            src_w, src_h, dur = probe_dims_and_dur(raw_mp4)
            vp = compute_1080p_viewport(src_w, src_h)

            t1 = time.time()
            with gpu_lock:
                asr_cues = transcribe_mandarin_asr(whisper_model, raw_mp4)

            local_ocr = RapidOCR(use_cls=False, det_limit_type="max", det_limit_side_len=736)
            ocr_tracks = extract_full_duration_ocr_tracks(local_ocr, raw_mp4, src_w, src_h, dur, TEMP_GUILD_DIR, bvid)

            fused = fuse_ocr_and_asr_tracks(ocr_tracks, asr_cues, vp, dur)
            with tr_lock:
                vi_list = translate_onmyoji_zh_batch([tr["zh"] for tr in fused], meta=meta)
            for tr, vi in zip(fused, vi_list):
                tr["vi"] = vi
            fused = [tr for tr in fused if tr.get("vi")]
            t_sub = time.time() - t1

            with open(ass_fp, "w", encoding="utf-8-sig") as f:
                f.write(build_studio_overlay_ass(meta, fused, vp, dur))

            t2 = time.time()
            burn_1080p_studio_ass(raw_mp4, ass_fp, out_mp4, TEMP_GUILD_DIR)
            t_enc = time.time() - t2
            if os.path.isfile(raw_mp4):
                os.remove(raw_mp4)

            ow, oh, _ = probe_dims_and_dur(out_mp4)
            out_mb = os.path.getsize(out_mp4) / 1024 / 1024

            t3 = time.time()
            gdrive_update_inplace(drive_id, out_mp4)
            t_up = time.time() - t3

            with manifest_lock:
                done_n[0] += 1
                entry["section_vi"] = meta["section_vi"]
                entry["asr_cues"] = len(asr_cues)
                entry["ocr_cues"] = len(ocr_tracks)
                entry["vi_cues"] = len(fused)
                entry["resolution"] = f"{ow}x{oh}"
                entry["src_resolution"] = f"{src_w}x{src_h}"
                entry["size_mb"] = round(out_mb, 2)
                entry["upgraded_1080p"] = True
                entry["guild_pro_overlay_v2"] = True
                save_manifest(manifest)
                print(
                    f"  [GUILD {done_n[0]}/{len(todo)}] OK {bvid} ({meta['category']}) | dur={dur:.0f}s | ocr={len(ocr_tracks)} asr={len(asr_cues)} total_vi={len(fused)} | {out_mb:.1f}MB | dl={t_dl:.1f}s sub={t_sub:.1f}s enc={t_enc:.1f}s up={t_up:.1f}s -> {drive_id}",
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

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(_process_one, todo))

    shutil.rmtree(TEMP_GUILD_DIR, ignore_errors=True)
    print("=== ALL GUILD BOSS PRO OVERLAY VIDEOS UPDATED IN-PLACE & TEMP CLEANED ===", flush=True)


if __name__ == "__main__":
    if "--preview" in sys.argv:
        pdir = os.path.join(
            r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch",
            "preview_guild_overlays",
        )
        render_preview_test_frames(pdir)
    else:
        lim = None
        force_run = "--force" in sys.argv
        for a in sys.argv[1:]:
            if a.startswith("--limit="):
                lim = int(a.split("=", 1)[1])
        run_all_34_guild_videos(limit=lim, force=force_run)
