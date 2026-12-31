# -*- coding: utf-8 -*-
"""
Trình bóc tách lời thoại theo từng giây (GPU faster-whisper-large-v3-turbo + word_timestamps)
và dịch phụ đề chuẩn Vietsub / Engsub / 中文字幕 cho toàn bộ 69 Phim CG Cốt Truyện Onmyoji.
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
sys.path.insert(0, SCRIPTS_DIR)

from cg_story_catalog import OFFICIAL_CG_ARCHIVE_RAW  # noqa: E402
import build_i18n_database as bid  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0.0.0"}
CJK_AND_KANA_RE = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u9fff\uf900-\ufaff]")
KANA_ONLY_RE = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff]")

HALLUCINATION_PATTERNS = (
    "ご視聴ありがとう",
    "チャンネル登録",
    "字幕",
    "請不吝點贊",
    "请不吝点赞",
    "感谢观看",
    "谢谢观看",
    "Subtitles by",
    "Amara.org",
)

# Từ điển danh từ riêng Tiếng Nhật -> (VI, EN, ZH) để dịch lời thoại Seiyuu chuẩn xác 100%
JA_ONMYOJI_GLOSSARY = [
    ("安倍晴明", "An Bội Tình Minh", "Abe no Seimei", "安倍晴明"),
    ("晴明", "Tình Minh", "Seimei", "晴明"),
    ("セイメイ", "Tình Minh", "Seimei", "晴明"),
    ("神楽", "Thần Nhạc", "Kagura", "神乐"),
    ("カグラ", "Thần Nhạc", "Kagura", "神乐"),
    ("源博雅", "Nguyên Bác Nhã", "Minamoto no Hiromasa", "源博雅"),
    ("博雅", "Bác Nhã", "Hiromasa", "博雅"),
    ("八百比丘尼", "Bát Bách Tỳ Khâu Ni", "Yao Bikuni", "八百比丘尼"),
    ("源頼光", "Nguyên Lại Quang", "Minamoto no Yorimitsu", "源赖光"),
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


def decode_mp4_bytes_to_16k(raw_bytes: bytes) -> np.ndarray:
    container = av.open(io.BytesIO(raw_bytes))
    audio_streams = [s for s in container.streams if s.type == "audio"]
    if not audio_streams:
        container.close()
        return np.zeros(0, dtype=np.float32)
    resampler = av.AudioResampler(format="s16", layout="mono", rate=16000)
    chunks = []
    for frame in container.decode(audio=0):
        for rf in resampler.resample(frame):
            chunks.append(rf.to_ndarray().reshape(-1))
    for rf in resampler.resample(None):
        chunks.append(rf.to_ndarray().reshape(-1))
    container.close()
    if not chunks:
        return np.zeros(0, dtype=np.float32)
    return np.concatenate(chunks).astype(np.float32) / 32768.0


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
    # Nếu video nhỏ dưới 14 MB hoặc CDN không hỗ trợ Range thì tải thẳng nguyên file cho nhanh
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

    # Gom các chunk âm thanh gần nhau để giảm số request Range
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
    for attempt in range(2):
        try:
            mini = extract_audio_only_mp4(url)
            if mini and len(mini) > 2048:
                return cg_id, mini
        except Exception:
            pass
        try:
            req = urllib.request.Request(url, headers=UA)
            raw = urllib.request.urlopen(req, timeout=55).read()
            if raw and len(raw) > 10000:
                return cg_id, raw
        except Exception as e:
            if attempt == 1:
                print(f"  [WARN] Failed downloading {cg_id}: {e}", flush=True)
            time.sleep(0.8)
    return cg_id, None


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

    raw_subs = json.load(open(raw_sub_path, encoding="utf-8")) if os.path.isfile(raw_sub_path) else {}

    todo_items = [(row[0], row[3], row[6]["vi"]) for row in OFFICIAL_CG_ARCHIVE_RAW if row[0] not in raw_subs]
    print(
        f"Total CGs: {len(OFFICIAL_CG_ARCHIVE_RAW)} | Already transcribed: {len(raw_subs)} | Remaining: {len(todo_items)}",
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

        # Producer-Consumer queue: 4 parallel Range audio extractors (each uses 8 keep-alive sockets) -> RTX 2060 GPU worker
        q_ready: queue.Queue = queue.Queue(maxsize=8)

        def producer():
            with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
                futs = {pool.submit(download_mp4, cid, mp4): (cid, tit) for cid, mp4, tit in todo_items}
                for fut in concurrent.futures.as_completed(futs):
                    cid, tit = futs[fut]
                    _, raw_bytes = fut.result()
                    q_ready.put((cid, tit, raw_bytes))
            q_ready.put(None)

        prod_thread = threading.Thread(target=producer, daemon=True)
        prod_thread.start()

        done_cnt = 0
        while True:
            item = q_ready.get()
            if item is None:
                break
            cid, tit, raw_bytes = item
            done_cnt += 1
            if not raw_bytes:
                raw_subs[cid] = {"lang": "ja", "segments": []}
                continue

            try:
                audio = decode_mp4_bytes_to_16k(raw_bytes)
            except Exception as e:
                print(f"  [WARN] Audio decode error on {cid}: {e}")
                audio = np.zeros(0, dtype=np.float32)
            finally:
                del raw_bytes

            if len(audio) < 8000:
                raw_subs[cid] = {"lang": "ja", "segments": []}
                continue

            t_g = time.time()
            segs_iter, info = model.transcribe(
                audio,
                beam_size=2,
                word_timestamps=True,
                vad_filter=True,
                vad_parameters={"min_silence_duration_ms": 320, "speech_pad_ms": 200},
                condition_on_previous_text=False,
            )
            src_lang = info.language if info.language in ("ja", "zh", "en") else "ja"
            parsed_segs = []
            for s in segs_iter:
                txt = (s.text or "").strip()
                if not txt or len(txt) < 2:
                    continue
                if getattr(s, "no_speech_prob", 0.0) > 0.72:
                    continue
                if any(hp.lower() in txt.lower() for hp in HALLUCINATION_PATTERNS):
                    continue

                words = getattr(s, "words", None) or []
                st = round(float(words[0].start if words else s.start), 2)
                raw_end = float(words[-1].end if words else s.end)
                # Chặn phụ đề kéo dài bất thường qua đoạn nhạc nền không lời
                max_reasonable = st + max(2.8, len(txt) * 0.42)
                ed = round(min(raw_end + 0.35, max_reasonable), 2)
                if ed <= st + 0.3:
                    ed = round(st + 1.8, 2)

                # Tránh đè mốc thời gian với câu trước
                if parsed_segs and st < parsed_segs[-1]["end"]:
                    parsed_segs[-1]["end"] = round(max(parsed_segs[-1]["start"] + 0.5, st - 0.06), 2)

                parsed_segs.append({"start": st, "end": ed, "text": txt})

            raw_subs[cid] = {"lang": src_lang, "segments": parsed_segs}
            print(
                f"  [{done_cnt}/{len(todo_items)}] {cid} ({tit[:28]}) -> lang={src_lang}, segs={len(parsed_segs)} in {time.time()-t_g:.2f}s (total {time.time()-t0:.0f}s)",
                flush=True,
            )

            if done_cnt % 2 == 0 or done_cnt == len(todo_items):
                with open(raw_sub_path, "w", encoding="utf-8") as f:
                    json.dump(raw_subs, f, ensure_ascii=False, indent=2)

    # Bước 2: Dịch toàn bộ các câu thoại theo giây sang 3 ngôn ngữ thuần khiết (VI / EN / ZH)
    ja_to_vi_pool, ja_to_en_pool, ja_to_zh_pool = [], [], []
    zh_to_vi_pool, zh_to_en_pool = [], []
    en_to_vi_pool, en_to_zh_pool = [], []

    for cid, pack in raw_subs.items():
        lg = pack.get("lang", "ja")
        for seg in pack.get("segments", []):
            tx = seg["text"]
            if lg == "ja":
                ja_to_vi_pool.append(prep_ja_line(tx, "vi"))
                ja_to_en_pool.append(prep_ja_line(tx, "en"))
                ja_to_zh_pool.append(prep_ja_line(tx, "zh-CN"))
            elif lg == "zh":
                zh_to_vi_pool.append(bid.prep_zh_for_target(tx, "vi"))
                zh_to_en_pool.append(bid.prep_zh_for_target(tx, "en"))
            else:
                en_to_vi_pool.append(tx)
                en_to_zh_pool.append(tx)

    bid.batch_translate(ja_to_vi_pool, "ja", "vi")
    bid.batch_translate(ja_to_en_pool, "ja", "en")
    bid.batch_translate(ja_to_zh_pool, "ja", "zh-CN")
    bid.batch_translate(zh_to_vi_pool, "zh-CN", "vi")
    bid.batch_translate(zh_to_en_pool, "zh-CN", "en")
    bid.batch_translate(en_to_vi_pool, "en", "vi")
    bid.batch_translate(en_to_zh_pool, "en", "zh-CN")

    i18n_subs = {}
    total_sub_lines = 0
    for row in OFFICIAL_CG_ARCHIVE_RAW:
        cid = row[0]
        dlg_fallback = row[8]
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
            elif lg == "zh":
                vi_s = clean_sub_line(bid.get_tr(tx, "zh-CN", "vi"), "vi")
                en_s = clean_sub_line(bid.get_tr(tx, "zh-CN", "en"), "en")
                zh_s = clean_sub_line(tx, "zh")
            else:
                vi_s = clean_sub_line(bid.polish_vi_terms(bid._TR_CACHE.get(f"en->vi:{tx}", tx)), "vi")
                en_s = clean_sub_line(tx, "en")
                zh_s = clean_sub_line(bid._TR_CACHE.get(f"en->zh-CN:{tx}", tx), "zh")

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

        # Nếu CG là video nhạc nền không có giọng nói (0 câu thoại), dùng dòng thông điệp mở đầu ở giây 2..10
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
    print(f"SAVED {i18n_sub_path} -> {len(i18n_subs)} CGs, {total_sub_lines} synchronized 3-language subtitle lines!")


if __name__ == "__main__":
    main()
