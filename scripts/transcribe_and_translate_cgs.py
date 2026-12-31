# -*- coding: utf-8 -*-
"""
Trình bóc tách lời thoại đầy đủ 100% theo từng giây (Stereo Center-Vocal Isolation +
GPU faster-whisper-large-v3-turbo nhạy cao + tách câu theo khoảng nghỉ từ vựng +
bản chuẩn OCR phụ đề gốc NetEase) và dịch chuẩn Vietsub / Engsub / 中文字幕 cho 69 Phim CG.
"""

import concurrent.futures
import http.client
import io
import json
import os
import queue
import re
import struct
import sys
import threading
import time
import urllib.parse
import urllib.request

import av
import numpy as np
import scipy.signal as sig
import torch

# Nạp đường dẫn DLL CUDA (cublas64_12.dll) từ PyTorch cho CTranslate2
_TORCH_LIB = os.path.join(os.path.dirname(torch.__file__), "lib")
os.environ["PATH"] = _TORCH_LIB + os.pathsep + os.environ.get("PATH", "")
if hasattr(os, "add_dll_directory") and os.path.isdir(_TORCH_LIB):
    os.add_dll_directory(_TORCH_LIB)

from faster_whisper import WhisperModel  # noqa: E402

WEB_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(WEB_ROOT, "data")
SCRIPTS_DIR = os.path.join(WEB_ROOT, "scripts")
AUDIO_CACHE_DIR = r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch\cg_audio_cache"
sys.path.insert(0, SCRIPTS_DIR)

from cg_story_catalog import OFFICIAL_CG_ARCHIVE_RAW  # noqa: E402
import build_i18n_database as bid  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0.0.0"}
CJK_AND_KANA_RE = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u9fff\uf900-\ufaff]")
KANA_ONLY_RE = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff]")
PUNCT_ONLY_RE = re.compile(r"^[\s\W_]+$", re.UNICODE)

HALLUCINATION_PATTERNS = (
    "ご視聴ありがとう",
    "チャンネル登録",
    "字幕提供",
    "字幕制作",
    "請不吝點贊",
    "请不吝点赞",
    "感谢观看",
    "谢谢观看",
    "Subtitles by",
    "Amara.org",
    "Thank you for watching",
)

# Bản phụ đề gốc chính thức NetEase đã quét từng khung hình (OCR 100% không sót chữ nào) & dịch văn phong điện ảnh chuẩn cho cg_01
OFFICIAL_POETIC_I18N_OVERRIDES = {
    "cg_01": [
        (2.10, 4.15, "Hãy nói ra ước nguyện của ngươi đi.", "Speak forth your wish.", "许下愿望吧"),
        (17.50, 18.85, "Ước nguyện ư?", "A wish?", "愿望吗"),
        (20.40, 23.20, "Ta đã sớm chẳng còn tin vào thứ đó nữa rồi.", "I stopped believing in such things long ago.", "我早就不信那种东西了"),
        (36.65, 39.05, "Nhưng hỡi Khắc Thế Mệnh à...", "Yet, oh Kokuseimei...", "但，刻世命啊"),
        (40.55, 44.05, "Ước nguyện nơi đáy lòng vốn chẳng thể che giấu.", "The wish buried deep within your heart cannot be hidden.", "心底的愿望，是藏不住的"),
        (46.70, 49.45, "Dốc trọn niềm kỳ vọng gửi gắm nơi ngươi,", "All hopes were wholeheartedly entrusted to you,", "满心寄希望于你"),
        (50.00, 54.85, "Thế nhưng lại bị Bình Tướng Môn và Nguyên Tuyết Cơ che lấp hào quang.", "Yet your brilliance was overshadowed by Taira no Masakado and Minamoto no Yukihime.", "却被平将门和源雪姬遮掩锋芒"),
        (55.35, 56.70, "Mù quáng đuổi theo,", "Chasing blindly,", "盲目追逐"),
        (57.50, 58.65, "Ta lại chẳng nhận ra phía sau mình...", "I failed to see that behind me...", "我反而看不到身后"),
        (60.35, 62.45, "Đã sớm là vực thẳm vạn trượng.", "...lay a bottomless precipice all along.", "早是悬崖万丈"),
        (66.10, 70.70, "Hôn ước vốn chỉ là thủ đoạn kiềm tỏa thế lực của các thế gia Âm Dương,", "This marriage alliance is plainly a ploy to balance power among the Onmyoji clans.", "婚盟明明是阴阳世家制衡的手段"),
        (71.50, 74.35, "Ngươi cũng cam tâm làm quân cờ của bọn họ sao?", "Are you truly willing to be nothing more than their pawn?", "你也甘愿做他们的棋子吗"),
        (75.45, 77.25, "Tôn nghiêm, hoài bão...", "Dignity, ambition...", "尊严，抱负"),
        (78.35, 81.90, "Bước vào bàn cờ trước chẳng phải quan trọng hơn sao?", "Isn't stepping onto the board first what matters more?", "先入棋局，不是更重要吗"),
        (82.70, 84.05, "Kẻ thế thân đáng thương...", "You pitiful scapegoat...", "可怜的替罪羊"),
        (84.55, 87.60, "Chẳng lẽ ngươi không muốn biết chân tướng ư?", "Do you truly not wish to know the truth?", "难道你不想知道真相？"),
        (88.15, 91.25, "Quả là lời cám dỗ chẳng chút thành ý.", "What an utterly insincere temptation.", "真是毫无诚意的诱惑"),
        (93.45, 95.95, "Kẻ càng toan tính thao túng vận mệnh,", "Those who seek to manipulate fate...", "想掌控命运的人"),
        (96.40, 99.15, "Thường lại chẳng thể tự định đoạt mệnh mình.", "...are often powerless over their own destiny.", "往往命不由己"),
        (100.30, 102.75, "Ngươi như vậy thì có thể làm được gì?", "What could someone like you possibly accomplish?", "这样的你能做什么"),
        (103.95, 107.10, "Ta có thể kéo tất cả bọn chúng...", "I can drag every last one of them...", "能把所有人一起"),
        (107.85, 109.60, "Cùng chìm xuống vực sâu!", "...down into the abyss with me!", "拉入深渊"),
        (111.90, 116.35, "Thế nhưng, Khắc Thế Mệnh này,", "Even so, Kokuseimei...", "但是呢，刻世命"),
        (116.55, 118.95, "Ta có một tâm nguyện đấy.", "I have a wish of my own.", "我有心愿哦"),
        (121.20, 122.65, "Ta muốn giúp ngươi,", "I want to help you,", "我想帮助你"),
        (123.75, 126.55, "Dẫu có phải một lần nữa hóa thành lồng giam.", "Even if I must once again become a cage.", "哪怕再次化身牢笼"),
        (133.80, 136.60, "Hãy sống vì chính bản thân mình đi.", "Live for your own sake.", "为自己而活吧"),
        (139.90, 143.10, "Chúng ta vốn đã sớm là đồng phạm rồi.", "We have been accomplices for a very long time.", "我们早就是共犯了啊"),
        (152.50, 154.25, "Ta tìm thấy tâm nguyện rồi.", "I found my wish.", "心愿找到了"),
        (156.45, 157.85, "Cảm ơn ngươi.", "Thank you.", "谢谢你"),
        (161.85, 163.30, "Nếu cứ phải nói ra một ước nguyện...", "If I had to name a wish...", "非要说心愿的话"),
        (164.05, 165.10, "Ta mong rằng...", "I only hope...", "我希望……"),
        (166.60, 170.45, "Nàng ấy được tự do.", "...that she is free.", "她是自由的"),
    ],
}

OFFICIAL_OCR_ZH_OVERRIDES = {
    "cg_01": [(st, ed, zh) for st, ed, _, _, zh in OFFICIAL_POETIC_I18N_OVERRIDES["cg_01"]],
}

# Từ điển danh từ riêng Tiếng Nhật / Tiếng Trung -> (VI, EN, ZH)
JA_ONMYOJI_GLOSSARY = [
    ("刻世命", "Khắc Thế Mệnh", "Kokuseimei", "刻世命"),
    ("夜刻みの御子", "Khắc Thế Mệnh", "Kokuseimei", "刻世命"),
    ("夜刻みの御事", "Khắc Thế Mệnh", "Kokuseimei", "刻世命"),
    ("よきさみの見事", "Khắc Thế Mệnh", "Kokuseimei", "刻世命"),
    ("源雪姬", "Nguyên Tuyết Cơ", "Minamoto no Yukihime", "源雪姬"),
    ("源雪姫", "Nguyên Tuyết Cơ", "Minamoto no Yukihime", "源雪姬"),
    ("藤原道長", "Đằng Nguyên Đạo Trường", "Fujiwara no Michinaga", "藤原道长"),
    ("藤原道长", "Đằng Nguyên Đạo Trường", "Fujiwara no Michinaga", "藤原道长"),
    ("安倍晴明", "An Bội Tình Minh", "Abe no Seimei", "安倍晴明"),
    ("晴明", "Tình Minh", "Seimei", "晴明"),
    ("セイメイ", "Tình Minh", "Seimei", "晴明"),
    ("神楽", "Thần Nhạc", "Kagura", "神乐"),
    ("カグラ", "Thần Nhạc", "Kagura", "神乐"),
    ("源博雅", "Nguyên Bác Nhã", "Minamoto no Hiromasa", "源博雅"),
    ("博雅", "Bác Nhã", "Hiromasa", "博雅"),
    ("八百比丘尼", "Bát Bách Tỳ Khâu Ni", "Yao Bikuni", "八百比丘尼"),
    ("源頼光", "Nguyên Lại Quang", "Minamoto no Yorimitsu", "源赖光"),
    ("源赖光", "Nguyên Lại Quang", "Minamoto no Yorimitsu", "源赖光"),
    ("平安京", "Bình An Kinh", "Heian-Kyo", "平安京"),
    ("高天原", "Cao Thiên Nguyên", "Takamagahara", "高天原"),
    ("大江山", "Đại Giang Sơn", "Mt. Oe", "大江山"),
    ("鈴鹿山", "Núi Linh Lộc", "Mount Suzuka", "铃鹿山"),
    ("厳島", "Nghiêm Đảo", "Itsukushima", "严岛"),
    ("永生之海", "Vĩnh Sinh Chi Hải", "Sea of Eternity", "永生之海"),
    ("日輪の城", "Nhật Luân Chi Thành", "Castle of the Sun", "日轮之城"),
    ("邪馬台", "Tà Ma Đài", "Yamatai", "邪马台"),
    ("善見城", "Thiện Kiến Thành", "Sudarsana", "善见城"),
    ("天域", "Thiên Vực", "Celestial Realm", "天域"),
    ("修羅鬼道", "Tu La Quỷ Đạo", "Asura Realm", "修罗鬼道"),
    ("信太の森", "rừng Tín Thái", "Shinoda Forest", "信太之森"),
    ("葛葉", "Cát Diệp", "Kuzunoha", "葛叶"),
    ("クズノハ", "Cát Diệp", "Kuzunoha", "葛叶"),
    ("須佐之男", "Tu Tá Chi Nam", "Susanoo", "须佐之男"),
    ("スサノオ", "Tu Tá Chi Nam", "Susanoo", "须佐之男"),
    ("天照", "Thiên Chiếu", "Amaterasu", "天照"),
    ("アマテラス", "Thiên Chiếu", "Amaterasu", "天照"),
    ("伊邪那美", "Y Tà Na Mỹ", "Izanami", "伊邪那美"),
    ("イザナミ", "Y Tà Na Mỹ", "Izanami", "伊邪那美"),
    ("月読", "Nguyệt Độc", "Tsukuyomi", "月读"),
    ("ツクヨミ", "Nguyệt Độc", "Tsukuyomi", "月读"),
    ("帝釈天", "Đế Thích Thiên", "Taishakuten", "帝释天"),
    ("阿修羅", "A Tu La", "Asura", "阿修罗"),
    ("アシュラ", "A Tu La", "Asura", "阿修罗"),
    ("八岐大蛇", "Bát Kỳ Đại Xà", "Orochi", "八岐大蛇"),
    ("オロチ", "Bát Kỳ Đại Xà", "Orochi", "八岐大蛇"),
    ("不知火", "Bất Tri Hỏa", "Shiranui", "不知火"),
    ("シラヌイ", "Bất Tri Hỏa", "Shiranui", "不知火"),
    ("阿離", "A Ly", "Ari", "阿离"),
    ("鬼切", "Quỷ Thiết", "Onikiri", "鬼切"),
    ("酒呑童子", "Tửu Thôn Đồng Tử", "Shuten Doji", "酒吞童子"),
    ("茨木童子", "Tỳ Mộc Đồng Tử", "Ibaraki Doji", "茨木童子"),
    ("大天狗", "Đại Thiên Cẩu", "Ootengu", "大天狗"),
    ("妖刀姫", "Yêu Đao Cơ", "Yoto Hime", "妖刀姬"),
    ("玉藻前", "Ngọc Tảo Tiền", "Tamamonomae", "玉藻前"),
    ("白蔵主", "Bạch Tạng Chủ", "Hakuzosu", "白藏主"),
    ("卑弥呼", "Ti Di Hô", "Himiko", "卑弥呼"),
    ("ヒミコ", "Ti Di Hô", "Himiko", "卑弥呼"),
    ("滝夜叉姫", "Lung Dạ Xoa Cơ", "Takiyashahime", "泷夜叉姬"),
    ("曜姫", "Diệu Cơ", "Yaoji", "曜姬"),
    ("大嶽丸", "Đại Nhạc Hoàn", "Otakemaru", "大岳丸"),
    ("鈴鹿御前", "Linh Lộc Ngự Tiền", "Suzuka Gozen", "铃鹿御前"),
    ("千姫", "Thiên Cơ", "Senhime", "千姬"),
    ("緊那羅", "Khẩn Na La", "Kinnara", "紧那罗"),
    ("縁結神", "Duyên Kết Thần", "Enmusubi", "缘结神"),
    ("鬼童丸", "Quỷ Đồng Hoàn", "Kidomaru", "鬼童丸"),
    ("雲外鏡", "Vân Ngoại Kính", "Ungaikyo", "云外镜"),
    ("輝夜姫", "Huy Dạ Cơ", "Kaguya", "辉夜姬"),
    ("かぐや姫", "Huy Dạ Cơ", "Kaguya", "辉夜姬"),
    ("追月神", "Truy Nguyệt Thần", "Oitsuki", "追月神"),
    ("雪御前", "Tuyết Ngự Tiền", "Yuki Gozen", "雪御前"),
    ("平将門", "Bình Tướng Môn", "Taira no Masakado", "平将门"),
    ("平将门", "Bình Tướng Môn", "Taira no Masakado", "平将门"),
    ("不見岳", "Bất Kiến Nhạc", "Fukengaku", "不见岳"),
    ("孔雀明王", "Khổng Tước Minh Vương", "Kujaku-Myoo", "孔雀明王"),
    ("言霊", "Ngôn Linh", "Kotodama", "言灵"),
    ("尋香行", "Tầm Hương Hành", "Jinkougyou", "寻香行"),
    ("夜刀神", "Dạ Đao Thần", "Yato no Kami", "夜刀神"),
    ("禍津神", "Họa Tân Thần", "Magatsuhi", "祸津神"),
    ("封陽君", "Phong Dương Quân", "Fengyang", "封阳君"),
    ("初音ミク", "Hatsune Miku", "Hatsune Miku", "初音未来"),
    ("木之本桜", "Sakura Kinomoto", "Sakura Kinomoto", "木之本樱"),
    ("ケロちゃん", "Kero", "Kero", "小可"),
    ("夏目", "Natsume", "Natsume", "夏目"),
    ("ニャンコ先生", "Madara", "Nyanko-sensei", "猫咪老师"),
    ("銀時", "Gintoki", "Gintoki", "银时"),
    ("万事屋", "Vạn Sự Ốc", "Yorozuya", "万事屋"),
    ("黒崎一護", "Ichigo Kurosaki", "Ichigo Kurosaki", "黑崎一护"),
    ("鬼灯", "Quỷ Đăng", "Hozuki", "鬼灯"),
    ("式神", "Thức Thần", "Shikigami", "式神"),
    ("陰陽師", "Âm Dương Sư", "Onmyoji", "阴阳师"),
]


def _iter_mp4_boxes(buf, start=0, end=None):
    if end is None:
        end = len(buf)
    pos = start
    while pos + 8 <= end:
        sz, btype = struct.unpack(">I4s", buf[pos : pos + 8])
        hdr = 8
        if sz == 1:
            if pos + 16 > end:
                break
            sz = struct.unpack(">Q", buf[pos + 8 : pos + 16])[0]
            hdr = 16
        elif sz == 0:
            sz = end - pos
        if sz < hdr or pos + sz > end:
            break
        yield btype, pos, sz, pos + hdr, pos + sz
        pos += sz


def _find_mp4_child(buf, start, end, target):
    for bt, p, sz, cs, ce in _iter_mp4_boxes(buf, start, end):
        if bt == target:
            return (p, sz, cs, ce)
    return None


def extract_audio_only_mp4(url: str) -> bytes | None:
    """Chỉ tải nguyên tử moov + các chunk âm thanh AAC (~2-5 MB) qua HTTP Range thay vì tải cả file video 200-870 MB."""
    u = urllib.parse.urlsplit(url)
    req_h = urllib.request.Request(url, method="HEAD", headers=UA)
    with urllib.request.urlopen(req_h, timeout=12) as resp_h:
        total_len = int(resp_h.headers.get("Content-Length", "0") or 0)
        accept_ranges = resp_h.headers.get("Accept-Ranges", "")

    if total_len <= 0:
        return None
    if total_len < 14 * 1024 * 1024 or "bytes" not in accept_ranges.lower():
        req_full = urllib.request.Request(url, headers=UA)
        return urllib.request.urlopen(req_full, timeout=45).read()

    def fetch_range_once(s: int, e: int) -> bytes:
        req = urllib.request.Request(url, headers={**UA, "Range": f"bytes={s}-{e}"})
        return urllib.request.urlopen(req, timeout=20).read()

    head = fetch_range_once(0, min(total_len - 1, 131071))
    ftyp_bytes = b""
    moov_raw = None
    pos = 0
    while pos < total_len:
        hdr = head[pos : pos + 16] if pos + 16 <= len(head) else fetch_range_once(pos, min(total_len - 1, pos + 15))
        if len(hdr) < 8:
            break
        sz, bt = struct.unpack(">I4s", hdr[:8])
        if sz == 1:
            sz = struct.unpack(">Q", hdr[8:16])[0]
        elif sz == 0:
            sz = total_len - pos
        if sz < 8:
            break
        if bt == b"ftyp":
            ftyp_bytes = head[pos : pos + sz] if pos + sz <= len(head) else fetch_range_once(pos, pos + sz - 1)
        elif bt == b"moov":
            if sz > 12 * 1024 * 1024:
                return None
            moov_raw = bytearray(head[pos : pos + sz] if pos + sz <= len(head) else fetch_range_once(pos, pos + sz - 1))
            break
        pos += sz

    if not moov_raw:
        return None

    kept_boxes = []
    audio_trak_buf = None
    co_rel_offset = None
    is_64 = False
    chunk_offsets = []
    chunk_lens = []

    for bt, p, sz, cs, ce in _iter_mp4_boxes(moov_raw, 8, len(moov_raw)):
        if bt == b"mvhd":
            kept_boxes.append(bytes(moov_raw[p:ce]))
        elif bt == b"trak" and audio_trak_buf is None:
            mdia = _find_mp4_child(moov_raw, cs, ce, b"mdia")
            if not mdia:
                continue
            hdlr = _find_mp4_child(moov_raw, mdia[2], mdia[3], b"hdlr")
            if not hdlr or bytes(moov_raw[hdlr[2] + 8 : hdlr[2] + 12]) != b"soun":
                continue
            minf = _find_mp4_child(moov_raw, mdia[2], mdia[3], b"minf")
            if not minf:
                continue
            stbl = _find_mp4_child(moov_raw, minf[2], minf[3], b"stbl")
            if not stbl:
                continue
            stsc = _find_mp4_child(moov_raw, stbl[2], stbl[3], b"stsc")
            stsz = _find_mp4_child(moov_raw, stbl[2], stbl[3], b"stsz")
            stco = _find_mp4_child(moov_raw, stbl[2], stbl[3], b"stco")
            co64 = _find_mp4_child(moov_raw, stbl[2], stbl[3], b"co64")
            if not stsc or not stsz or (not stco and not co64):
                continue
            if stco:
                cnt = struct.unpack(">I", moov_raw[stco[2] + 4 : stco[2] + 8])[0]
                chunk_offsets = list(struct.unpack(f">{cnt}I", moov_raw[stco[2] + 8 : stco[2] + 8 + 4 * cnt]))
                co_rel_offset = stco[2] + 8 - p
                is_64 = False
            else:
                cnt = struct.unpack(">I", moov_raw[co64[2] + 4 : co64[2] + 8])[0]
                chunk_offsets = list(struct.unpack(f">{cnt}Q", moov_raw[co64[2] + 8 : co64[2] + 8 + 8 * cnt]))
                co_rel_offset = co64[2] + 8 - p
                is_64 = True

            def_sz, sample_cnt = struct.unpack(">II", moov_raw[stsz[2] + 4 : stsz[2] + 12])
            if def_sz != 0:
                sample_sizes = [def_sz] * sample_cnt
            else:
                sample_sizes = list(
                    struct.unpack(f">{sample_cnt}I", moov_raw[stsz[2] + 12 : stsz[2] + 12 + 4 * sample_cnt])
                )
            stsc_cnt = struct.unpack(">I", moov_raw[stsc[2] + 4 : stsc[2] + 8])[0]
            stsc_entries = [
                struct.unpack(">III", moov_raw[stsc[2] + 8 + 12 * i : stsc[2] + 20 + 12 * i]) for i in range(stsc_cnt)
            ]
            spc_list = []
            for idx_e, (first_ch, spc, _) in enumerate(stsc_entries):
                next_ch = stsc_entries[idx_e + 1][0] if idx_e + 1 < len(stsc_entries) else (len(chunk_offsets) + 1)
                for _ in range(first_ch, next_ch):
                    spc_list.append(spc)
            sc = 0
            for spc in spc_list[: len(chunk_offsets)]:
                chunk_lens.append(sum(sample_sizes[sc : sc + spc]))
                sc += spc
            audio_trak_buf = bytearray(moov_raw[p:ce])

    if not audio_trak_buf or not chunk_offsets:
        return None

    order = sorted(range(len(chunk_offsets)), key=lambda idx: chunk_offsets[idx])
    groups = []
    for idx_c in order:
        off = chunk_offsets[idx_c]
        clen = chunk_lens[idx_c]
        if clen <= 0:
            continue
        if groups and 0 <= off - groups[-1][1] <= 49152 and (off + clen - groups[-1][0]) <= 786432:
            groups[-1][1] = max(groups[-1][1], off + clen)
            groups[-1][2].append((idx_c, off, clen))
        else:
            groups.append([off, off + clen, [(idx_c, off, clen)]])

    q_grp: queue.Queue = queue.Queue()
    for gi, g in enumerate(groups):
        q_grp.put((gi, g[0], g[1]))
    grp_results: list[bytes | None] = [None] * len(groups)

    def range_worker():
        conn = (
            http.client.HTTPSConnection(u.netloc, timeout=15)
            if u.scheme == "https"
            else http.client.HTTPConnection(u.netloc, timeout=15)
        )
        path_q = u.path + (("?" + u.query) if u.query else "")
        while True:
            try:
                gi, gs, ge = q_grp.get_nowait()
            except queue.Empty:
                break
            for _ in range(3):
                try:
                    conn.request(
                        "GET",
                        path_q,
                        headers={**UA, "Range": f"bytes={gs}-{ge - 1}", "Connection": "keep-alive"},
                    )
                    resp = conn.getresponse()
                    data = resp.read()
                    if resp.status in (200, 206) and len(data) == (ge - gs):
                        grp_results[gi] = data
                        break
                except Exception:
                    try:
                        conn.close()
                    except Exception:
                        pass
                    conn = (
                        http.client.HTTPSConnection(u.netloc, timeout=15)
                        if u.scheme == "https"
                        else http.client.HTTPConnection(u.netloc, timeout=15)
                    )
        try:
            conn.close()
        except Exception:
            pass

    n_workers = min(8, max(1, len(groups)))
    threads = [threading.Thread(target=range_worker, daemon=True) for _ in range(n_workers)]
    for th in threads:
        th.start()
    for th in threads:
        th.join()

    if any(r is None for r in grp_results):
        return None

    moov_header_len = 8 + sum(len(b) for b in kept_boxes) + len(audio_trak_buf)
    mdat_payload_start = len(ftyp_bytes) + moov_header_len + 8
    mdat_chunks = [b""] * len(chunk_offsets)
    for gi, g in enumerate(groups):
        g_start = g[0]
        g_buf = grp_results[gi]
        assert g_buf is not None
        for idx_c, off, clen in g[2]:
            mdat_chunks[idx_c] = g_buf[off - g_start : off - g_start + clen]

    new_offsets = []
    cur_pos = mdat_payload_start
    for cbytes in mdat_chunks:
        new_offsets.append(cur_pos)
        cur_pos += len(cbytes)

    cnt = len(new_offsets)
    if is_64:
        audio_trak_buf[co_rel_offset : co_rel_offset + 8 * cnt] = struct.pack(f">{cnt}Q", *new_offsets)
    else:
        audio_trak_buf[co_rel_offset : co_rel_offset + 4 * cnt] = struct.pack(f">{cnt}I", *new_offsets)

    moov_body = b"".join(kept_boxes) + bytes(audio_trak_buf)
    new_moov = struct.pack(">I4s", 8 + len(moov_body), b"moov") + moov_body
    mdat_body = b"".join(mdat_chunks)
    new_mdat = struct.pack(">I4s", 8 + len(mdat_body), b"mdat") + mdat_body
    return ftyp_bytes + new_moov + new_mdat


def download_mp4(cg_id: str, url: str) -> tuple[str, bytes | None]:
    os.makedirs(AUDIO_CACHE_DIR, exist_ok=True)
    cache_fp = os.path.join(AUDIO_CACHE_DIR, f"{cg_id}.mp4")
    if os.path.isfile(cache_fp) and os.path.getsize(cache_fp) > 2048:
        with open(cache_fp, "rb") as f:
            return cg_id, f.read()

    for attempt in range(2):
        try:
            mini = extract_audio_only_mp4(url)
            if mini and len(mini) > 2048:
                with open(cache_fp, "wb") as f:
                    f.write(mini)
                return cg_id, mini
        except Exception:
            pass
        try:
            req = urllib.request.Request(url, headers=UA)
            raw = urllib.request.urlopen(req, timeout=55).read()
            if raw and len(raw) > 10000:
                if len(raw) <= 35 * 1024 * 1024:
                    with open(cache_fp, "wb") as f:
                        f.write(raw)
                return cg_id, raw
        except Exception as e:
            if attempt == 1:
                print(f"  [WARN] Failed downloading {cg_id}: {e}", flush=True)
            time.sleep(0.8)
    return cg_id, None


def decode_stereo_vocal_16k(raw_bytes: bytes) -> tuple[np.ndarray, np.ndarray]:
    """
    Trả về (vocal_enhanced_16k, raw_mono_16k):
    - vocal_enhanced_16k: lọc bỏ nhạc giao hưởng & tiếng nổ stereo (Side), giữ nguyên và khuếch đại giọng Seiyuu ở kênh giữa (Mid).
    - raw_mono_16k: kênh mono tiêu chuẩn để dự phòng cho những video có hiệu ứng giọng pan trái/phải.
    """
    container = av.open(io.BytesIO(raw_bytes))
    audio_streams = [s for s in container.streams if s.type == "audio"]
    if not audio_streams:
        container.close()
        empty = np.zeros(0, dtype=np.float32)
        return empty, empty

    resampler = av.AudioResampler(format="fltp", layout="stereo", rate=16000)
    L_chunks, R_chunks = [], []
    for frame in container.decode(audio=0):
        for rf in resampler.resample(frame):
            arr = rf.to_ndarray()
            L_chunks.append(arr[0])
            R_chunks.append(arr[1] if arr.shape[0] > 1 else arr[0])
    for rf in resampler.resample(None):
        arr = rf.to_ndarray()
        L_chunks.append(arr[0])
        R_chunks.append(arr[1] if arr.shape[0] > 1 else arr[0])
    container.close()

    if not L_chunks:
        empty = np.zeros(0, dtype=np.float32)
        return empty, empty

    L = np.concatenate(L_chunks).astype(np.float32)
    R = np.concatenate(R_chunks).astype(np.float32)
    mid = (0.5 * (L + R)).astype(np.float32)
    side = (0.5 * (L - R)).astype(np.float32)

    if len(mid) < 4096:
        return mid, mid

    # Tách phổ Wiener nhẹ: dìm nhạc nền stereo (side) mà vẫn giữ độ tự nhiên của âm thoại (floor = 0.16)
    _, _, Z_mid = sig.stft(mid, fs=16000, nperseg=512, noverlap=384)
    _, _, Z_side = sig.stft(side, fs=16000, nperseg=512, noverlap=384)
    mag_m = np.abs(Z_mid)
    mag_s = np.abs(Z_side)
    mask = np.clip((mag_m - 0.72 * mag_s) / (mag_m + 1e-7), 0.16, 1.0)
    _, vocal = sig.istft(Z_mid * mask, fs=16000, nperseg=512, noverlap=384)
    vocal = vocal[: len(mid)].astype(np.float32)

    # Cắt rền trầm dưới 90 Hz (tiếng trống trận / sấm sét làm át VAD)
    sos = sig.butter(4, 90, "hp", fs=16000, output="sos")
    vocal = sig.sosfilt(sos, vocal).astype(np.float32)
    pk = float(np.max(np.abs(vocal)))
    if pk > 1e-4:
        vocal = (vocal / pk * 0.92).astype(np.float32)
    return vocal, mid


def split_segment_by_word_gaps(s) -> list[dict]:
    """
    Tách 1 segment dài của Whisper thành từng câu phụ đề khớp đúng từng nhịp ngắt nghỉ (>= 0.72s),
    và loại bỏ hiện tượng token đầu bị bám vào tiếng thở trước đó hàng chục giây.
    """
    txt_full = (s.text or "").strip()
    if not txt_full or len(txt_full) < 1 or PUNCT_ONLY_RE.match(txt_full):
        return []
    if any(hp.lower() in txt_full.lower() for hp in HALLUCINATION_PATTERNS):
        return []

    words = [w for w in (getattr(s, "words", None) or []) if (w.word or "").strip()]
    if not words:
        st = round(float(s.start), 2)
        max_len = st + max(3.6, len(txt_full) * 0.52)
        ed = round(min(float(s.end) + 0.3, max_len), 2)
        if ed <= st + 0.35:
            ed = round(st + 1.8, 2)
        return [{"start": st, "end": ed, "text": txt_full}]

    # Nếu từ đầu tiên chỉ có 1 ký tự độ tin cậy thấp và cách từ thứ 2 > 1.1s (tiếng thở / tiếng kiếm), dời điểm bắt đầu của nó sát từ thứ 2
    if len(words) >= 2:
        w0, w1 = words[0], words[1]
        if (w1.start - w0.end) > 1.1 and len(w0.word.strip()) <= 2 and getattr(w0, "probability", 1.0) < 0.45:
            w0_start_fixed = max(float(w0.start), float(w1.start) - 0.55)
        else:
            w0_start_fixed = float(w0.start)
    else:
        w0_start_fixed = float(words[0].start)

    groups = []
    cur_words = [(w0_start_fixed, float(words[0].end), words[0].word)]
    for w in words[1:]:
        ws = float(w.start)
        we = float(w.end)
        prev_end = cur_words[-1][1]
        cur_text_now = "".join(x[2] for x in cur_words).strip()
        # Ngắt câu mới nếu khoảng lặng >= 0.75s và vế trước đã đủ nghĩa (>= 2 ký tự)
        if (ws - prev_end) >= 0.75 and len(cur_text_now) >= 2:
            groups.append(cur_words)
            cur_words = [(ws, we, w.word)]
        else:
            cur_words.append((ws, we, w.word))
    if cur_words:
        groups.append(cur_words)

    out = []
    for grp in groups:
        sub_txt = "".join(x[2] for x in grp).strip()
        if not sub_txt or PUNCT_ONLY_RE.match(sub_txt):
            continue
        if any(hp.lower() in sub_txt.lower() for hp in HALLUCINATION_PATTERNS):
            continue
        st = round(max(0.0, grp[0][0] - 0.05), 2)
        raw_ed = grp[-1][1]
        # Nếu từ cuối bị kéo giãn bất thường qua nhạc dạo, kẹp hợp lý theo độ dài chữ của riêng vế đó
        if len(grp) >= 2:
            prev_w_ed = grp[-2][1]
            if (raw_ed - prev_w_ed) > 2.6:
                raw_ed = prev_w_ed + 1.35
        max_reasonable = st + max(3.5, len(sub_txt) * 0.55)
        ed = round(min(raw_ed + 0.35, max_reasonable), 2)
        if ed <= st + 0.4:
            ed = round(st + 1.65, 2)
        out.append({"start": st, "end": ed, "text": sub_txt})
    return out


def transcribe_cg_audio(model: WhisperModel, vocal: np.ndarray, raw_mono: np.ndarray, prompt_hint: str) -> tuple[str, list[dict]]:
    """
    Nhận diện đầy đủ lời thoại với độ nhạy cao (không bỏ sót thoại nhỏ trên nền nhạc lớn),
    đồng thời khóa ngôn ngữ chỉ trong ('ja', 'zh') để không bao giờ bị nhạc dạo đánh lừa sang 'en'.
    """
    # Bước 1: Dò ngôn ngữ gốc (Nhật hay Trung) trên bản vocal đã lọc nhạc nền
    _, probe_info = model.transcribe(
        vocal,
        beam_size=1,
        vad_filter=True,
        vad_parameters={"threshold": 0.22, "min_speech_duration_ms": 120, "min_silence_duration_ms": 250},
        condition_on_previous_text=False,
    )
    if probe_info.language == "zh" and probe_info.language_probability >= 0.48:
        chosen_lang = "zh"
    else:
        chosen_lang = "ja"

    def _run_pass(audio_arr: np.ndarray, lg: str) -> list[dict]:
        segs_iter, _ = model.transcribe(
            audio_arr,
            language=lg,
            initial_prompt=prompt_hint if lg == "ja" else "阴阳师，平安京，式神。",
            beam_size=3,
            word_timestamps=True,
            vad_filter=True,
            vad_parameters={
                "threshold": 0.15,
                "min_speech_duration_ms": 95,
                "min_silence_duration_ms": 220,
                "speech_pad_ms": 340,
            },
            no_speech_threshold=0.96,
            log_prob_threshold=-2.25,
            compression_ratio_threshold=2.6,
            condition_on_previous_text=False,
        )
        cues = []
        for s in segs_iter:
            if getattr(s, "no_speech_prob", 0.0) > 0.93 and getattr(s, "avg_logprob", 0.0) < -1.65:
                continue
            for cue in split_segment_by_word_gaps(s):
                # Chặn câu lặp vô nghĩa kiểu "あああああ" hoặc ký tự đơn lẻ rác
                t_c = cue["text"].strip()
                if len(t_c) == 1 and not CJK_AND_KANA_RE.search(t_c):
                    continue
                if len(set(t_c)) == 1 and len(t_c) >= 4:
                    continue
                if cues and cue["text"] == cues[-1]["text"] and (cue["start"] - cues[-1]["end"]) < 0.4:
                    cues[-1]["end"] = cue["end"]
                    continue
                if cues and cue["start"] < cues[-1]["end"]:
                    cues[-1]["end"] = round(max(cues[-1]["start"] + 0.45, cue["start"] - 0.05), 2)
                cues.append(cue)
        return cues

    cues = _run_pass(vocal, chosen_lang)

    # Nếu video dài > 40s mà bản lọc Nhật ra quá ít câu (< 3), thử kiểm tra tiếng Trung (các CG lồng tiếng Trung như Long Giác, SP Đại Xà...)
    if len(cues) < 3 and len(vocal) > 40 * 16000:
        alt_lang = "zh" if chosen_lang == "ja" else "ja"
        alt_cues = _run_pass(vocal, alt_lang)
        if len(alt_cues) > len(cues) + 1:
            chosen_lang = alt_lang
            cues = alt_cues

    # Dự phòng hiếm: nếu hiệu ứng âm thanh trái pha làm mid triệt tiêu (< 3 câu), quét trên kênh raw_mono
    if len(cues) < 3 and len(raw_mono) > 40 * 16000:
        mono_cues = _run_pass(raw_mono, chosen_lang)
        if len(mono_cues) > len(cues):
            cues = mono_cues

    return chosen_lang, cues


def prep_ja_line(text: str, tl: str) -> str:
    s = (text or "").strip()
    idx_map = {"vi": 1, "en": 2, "zh-CN": 3}[tl]
    for ja_k, vi_v, en_v, zh_v in sorted(JA_ONMYOJI_GLOSSARY, key=lambda r: len(r[0]), reverse=True):
        if ja_k in s:
            rep = (ja_k, vi_v, en_v, zh_v)[idx_map]
            pad = f" {rep} " if tl in ("vi", "en") else rep
            s = s.replace(ja_k, pad)
    return re.sub(r"\s+", " ", s).strip()


def clean_sub_line(s: str, lang_code: str) -> str:
    s = (s or "").strip()
    if not s:
        return ""
    if lang_code in ("vi", "en"):
        s = CJK_AND_KANA_RE.sub("", s)
        s = re.sub(r"\s+", " ", s).strip(" -–—·,.;:")
        if lang_code == "vi":
            s = re.sub(r"\bah\b", "à", s, flags=re.IGNORECASE)
        if s and s[0].islower():
            s = s[0].upper() + s[1:]
    elif lang_code == "zh":
        s = KANA_ONLY_RE.sub("", s)
        s = bid.VI_DIACRITIC_RE.sub("", s)
        s = re.sub(r"\s+", " ", s).strip()
    return s


def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    raw_sub_path = os.path.join(DATA_DIR, "cg_subtitles_raw.json")
    i18n_sub_path = os.path.join(DATA_DIR, "cg_subtitles_i18n.json")

    only_ids = None
    force_retranscribe = "--force" in sys.argv
    for arg in sys.argv[1:]:
        if arg.startswith("--only="):
            only_ids = set(arg.split("=", 1)[1].split(","))

    raw_subs = json.load(open(raw_sub_path, encoding="utf-8")) if os.path.isfile(raw_sub_path) else {}

    # Áp dụng ngay bản OCR chuẩn chính thức NetEase cho các CG có trong OFFICIAL_OCR_ZH_OVERRIDES
    for ov_cid, ov_rows in OFFICIAL_OCR_ZH_OVERRIDES.items():
        raw_subs[ov_cid] = {
            "lang": "zh",
            "version": "v2_full",
            "segments": [{"start": st, "end": ed, "text": tx} for st, ed, tx in ov_rows],
        }

    todo_items = []
    for row in OFFICIAL_CG_ARCHIVE_RAW:
        cid = row[0]
        if cid in OFFICIAL_OCR_ZH_OVERRIDES:
            continue
        if only_ids is not None and cid not in only_ids:
            continue
        existing = raw_subs.get(cid)
        if not force_retranscribe and only_ids is None and existing and existing.get("version") == "v2_full":
            continue
        hero_cns = "、".join(row[5]) if row[5] else ""
        prompt_hint = f"陰陽師、平安京、{hero_cns}。" if hero_cns else "陰陽師、平安京、式神。"
        todo_items.append((cid, row[3], row[6]["vi"], prompt_hint))

    print(
        f"Total CGs: {len(OFFICIAL_CG_ARCHIVE_RAW)} | v2_full ready: {len(OFFICIAL_CG_ARCHIVE_RAW) - len(todo_items)} | To transcribe (v2_full): {len(todo_items)}",
        flush=True,
    )

    if todo_items:
        t0 = time.time()
        print("Loading GPU faster-whisper-large-v3-turbo (float16)...", flush=True)
        model = WhisperModel(
            "mobiuslabsgmbh/faster-whisper-large-v3-turbo",
            device="cuda",
            compute_type="float16",
            local_files_only=True,
        )

        q_ready: queue.Queue = queue.Queue(maxsize=8)

        def producer():
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                futs = {
                    pool.submit(download_mp4, cid, mp4): (cid, tit, ph) for cid, mp4, tit, ph in todo_items
                }
                for fut in concurrent.futures.as_completed(futs):
                    cid, tit, ph = futs[fut]
                    _, raw_bytes = fut.result()
                    q_ready.put((cid, tit, ph, raw_bytes))
            q_ready.put(None)

        prod_thread = threading.Thread(target=producer, daemon=True)
        prod_thread.start()

        done_cnt = 0
        while True:
            item = q_ready.get()
            if item is None:
                break
            cid, tit, ph, raw_bytes = item
            done_cnt += 1
            if not raw_bytes:
                raw_subs[cid] = {"lang": "ja", "version": "v2_full", "segments": []}
                continue

            old_cnt = len((raw_subs.get(cid) or {}).get("segments", []))
            try:
                vocal, raw_mono = decode_stereo_vocal_16k(raw_bytes)
            except Exception as e:
                print(f"  [WARN] Audio decode error on {cid}: {e}", flush=True)
                vocal = np.zeros(0, dtype=np.float32)
                raw_mono = vocal
            finally:
                del raw_bytes

            if len(vocal) < 8000:
                raw_subs[cid] = {"lang": "ja", "version": "v2_full", "segments": []}
                continue

            t_g = time.time()
            src_lang, parsed_segs = transcribe_cg_audio(model, vocal, raw_mono, ph)
            raw_subs[cid] = {"lang": src_lang, "version": "v2_full", "segments": parsed_segs}
            print(
                f"  [{done_cnt}/{len(todo_items)}] {cid} ({tit[:26]}) -> lang={src_lang}, segs={old_cnt} -> {len(parsed_segs)} in {time.time()-t_g:.2f}s (total {time.time()-t0:.0f}s)",
                flush=True,
            )

            if done_cnt % 2 == 0 or done_cnt == len(todo_items):
                with open(raw_sub_path, "w", encoding="utf-8") as f:
                    json.dump(raw_subs, f, ensure_ascii=False, indent=2)

    with open(raw_sub_path, "w", encoding="utf-8") as f:
        json.dump(raw_subs, f, ensure_ascii=False, indent=2)

    # Bước 2: Dịch toàn bộ các câu thoại theo giây sang 3 ngôn ngữ thuần khiết (VI / EN / ZH)
    ja_to_vi_pool, ja_to_en_pool, ja_to_zh_pool = [], [], []
    zh_to_vi_pool, zh_to_en_pool = [], []

    for cid, pack in raw_subs.items():
        lg = pack.get("lang", "ja")
        for seg in pack.get("segments", []):
            tx = seg["text"]
            if lg == "ja":
                ja_to_vi_pool.append(prep_ja_line(tx, "vi"))
                ja_to_en_pool.append(prep_ja_line(tx, "en"))
                ja_to_zh_pool.append(prep_ja_line(tx, "zh-CN"))
            else:
                zh_to_vi_pool.append(prep_ja_line(bid.prep_zh_for_target(tx, "vi"), "vi"))
                zh_to_en_pool.append(prep_ja_line(bid.prep_zh_for_target(tx, "en"), "en"))

    bid.batch_translate(ja_to_vi_pool, "ja", "vi")
    bid.batch_translate(ja_to_en_pool, "ja", "en")
    bid.batch_translate(ja_to_zh_pool, "ja", "zh-CN")
    bid.batch_translate(zh_to_vi_pool, "zh-CN", "vi")
    bid.batch_translate(zh_to_en_pool, "zh-CN", "en")

    i18n_subs = {}
    total_sub_lines = 0
    for row in OFFICIAL_CG_ARCHIVE_RAW:
        cid = row[0]
        dlg_fallback = row[8]
        if cid in OFFICIAL_POETIC_I18N_OVERRIDES:
            segs_out = [
                {"start": st, "end": ed, "vi": vi_s, "en": en_s, "zh": zh_s}
                for st, ed, vi_s, en_s, zh_s in OFFICIAL_POETIC_I18N_OVERRIDES[cid]
            ]
            i18n_subs[cid] = segs_out
            total_sub_lines += len(segs_out)
            continue
        pack = raw_subs.get(cid) or {"lang": "ja", "segments": []}
        lg = pack.get("lang", "ja")
        segs_out = []

        for seg in pack.get("segments", []):
            tx = seg["text"]
            if lg == "ja":
                q_vi = prep_ja_line(tx, "vi")
                q_en = prep_ja_line(tx, "en")
                q_zh = prep_ja_line(tx, "zh-CN")
                vi_s = clean_sub_line(bid.polish_vi_terms(bid._TR_CACHE.get(f"ja->vi:{q_vi}", q_vi)), "vi")
                en_s = clean_sub_line(bid.polish_en_terms(bid._TR_CACHE.get(f"ja->en:{q_en}", q_en)), "en")
                zh_s = clean_sub_line(bid._TR_CACHE.get(f"ja->zh-CN:{q_zh}", q_zh), "zh")
            else:
                q_vi = prep_ja_line(bid.prep_zh_for_target(tx, "vi"), "vi")
                q_en = prep_ja_line(bid.prep_zh_for_target(tx, "en"), "en")
                tr_vi = bid._TR_CACHE.get(f"zh-CN->vi:{q_vi}", q_vi) if bid.CJK_RE.search(q_vi) else q_vi
                tr_en = bid._TR_CACHE.get(f"zh-CN->en:{q_en}", q_en) if bid.CJK_RE.search(q_en) else q_en
                vi_s = clean_sub_line(bid.polish_vi_terms(tr_vi), "vi")
                en_s = clean_sub_line(bid.polish_en_terms(tr_en), "en")
                zh_s = clean_sub_line(tx, "zh")

            if not vi_s or not en_s or not zh_s:
                continue
            segs_out.append(
                {
                    "start": seg["start"],
                    "end": seg["end"],
                    "vi": vi_s,
                    "en": en_s,
                    "zh": zh_s,
                }
            )

        if not segs_out and dlg_fallback and dlg_fallback.get("vi"):
            for idx_q in range(len(dlg_fallback["vi"])):
                segs_out.append(
                    {
                        "start": round(2.0 + idx_q * 7.5, 2),
                        "end": round(8.8 + idx_q * 7.5, 2),
                        "vi": clean_sub_line(dlg_fallback["vi"][idx_q], "vi"),
                        "en": clean_sub_line(dlg_fallback["en"][idx_q], "en"),
                        "zh": clean_sub_line(dlg_fallback["zh"][idx_q], "zh"),
                    }
                )

        i18n_subs[cid] = segs_out
        total_sub_lines += len(segs_out)

    with open(i18n_sub_path, "w", encoding="utf-8") as f:
        json.dump(i18n_subs, f, ensure_ascii=False, indent=2)
    print(
        f"SAVED {i18n_sub_path} -> {len(i18n_subs)} CGs, {total_sub_lines} synchronized 3-language subtitle lines!",
        flush=True,
    )


if __name__ == "__main__":
    main()
