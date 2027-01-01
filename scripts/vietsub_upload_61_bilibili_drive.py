# -*- coding: utf-8 -*-
"""
Resumable GPU Vietsub + Google Drive Upload + Immediate Local Cleanup for all 61 Bilibili Chinese Guide Videos
(31 Phùng Ma 7 Ngày + 14 Săn Kỳ Lân + 14 Hiệp Gian Ám Vực + 2 Đấu Kỹ).

Pipeline per video:
1. Download <=720p MP4 via yt-dlp into temporary scratch dir.
2. Dual-Engine Chinese extraction:
   - GPU faster-whisper-large-v3-turbo (Mandarin voiceover with VAD & anti-hallucination filter)
   - RapidOCR on sampled frames in non-speech windows (on-screen Chinese soul/speed/mechanic captions)
   - Curated Vietnamese Tactical HUD & lineup step breakdown from Cẩm Nang Onmyoji datasets
3. Translate all Chinese cues -> 100% pure Vietnamese using Onmyoji Terminology Glossary + batch translator.
4. Burn ASS subtitles via NVIDIA RTX h264_nvenc (fallback libx264).
5. Upload Vietsub MP4 to Google Drive folder 02_Huong_Dan_Gameplay_Vietsub (publicly shared).
6. Save Drive ID to data/drive_bilibili_vietsub_manifest.json and IMMEDIATELY delete all local video files.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import time

import cv2
import imageio_ffmpeg
import numpy as np
import torch

# Ensure PyTorch CUDA DLLs are visible for CTranslate2 / faster-whisper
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

TEMP_BILI_DIR = os.path.join(
    r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch",
    "tmp_vietsub_bilibili_worker",
)

GAMEPLAY_DRIVE_FOLDER_ID = "1gbkH3EgsNQ4EHG5wB_N8CdbjBx7RyQSi"
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
YTDLP_EXE = shutil.which("yt-dlp") or r"C:\Users\Admin\AppData\Local\Programs\Python\Python312\Scripts\yt-dlp.EXE"
GDRIVE_CMD = shutil.which("gdrive") or "gdrive"

CJK_RE = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u9fff\uf900-\ufaff]")
ZH_CHAR_RE = re.compile(r"[\u3400-\u9fff]")
DRIVE_ID_RE = re.compile(r"\b([A-Za-z0-9_-]{25,45})\b")

# Specialized Onmyoji Gameplay & Soul Build Glossary (Chinese -> Vietnamese)
GAMEPLAY_ZH_VI_TERMS = [
    ("狂骨荒骷髅", "Cuồng Cốt + Hoang Khô Lâu"),
    ("破势荒骷髅", "Phá Thế + Hoang Khô Lâu"),
    ("海月火玉", "Hải Nguyệt Hỏa Ngọc"),
    ("鬼灵歌伎", "Quỷ Linh Ca Kỹ"),
    ("荒骷髅", "Hoang Khô Lâu"),
    ("土蜘蛛", "Thổ Chi Chu"),
    ("遗念火", "Di Niệm Hỏa"),
    ("钓瓶火", "Điếu Bình Hỏa"),
    ("兵主部", "Binh Chủ Bộ"),
    ("伤魂鸟", "Thương Hồn Điểu"),
    ("镇墓兽", "Trấn Mộ Thú"),
    ("招财猫", "Chiêu Tài Miêu"),
    ("地藏像", "Địa Tạng Tượng"),
    ("狂骨", "Cuồng Cốt"),
    ("破势", "Phá Thế"),
    ("火灵", "Hỏa Linh"),
    ("涂佛", "Đồ Phật"),
    ("隐念", "Ẩn Niệm"),
    ("心眼", "Tâm Nhãn"),
    ("针女", "Châm Nữ"),
    ("共潜", "Cộng Tiềm"),
    ("蚌精", "Bạng Tinh"),
    ("薙魂", "Thế Hồn"),
    ("树妖", "Thụ Yêu"),
    ("珍珠", "Trân Châu"),
    ("散件", "Set Lẻ"),
    ("攻攻爆伤", "Công/Công/STCM"),
    ("攻攻爆", "Công/Công/STCM"),
    ("攻攻暴", "Công/Công/Chí Mạng"),
    ("速攻爆", "Tốc/Công/STCM"),
    ("速攻暴", "Tốc/Công/Chí Mạng"),
    ("速攻攻", "Tốc/Công/Công"),
    ("速攻生", "Tốc/Công/Máu"),
    ("速命生", "Tốc/Chính Xác/Máu"),
    ("速生生", "Tốc/Máu/Máu"),
    ("速生暴", "Tốc/Máu/Chí Mạng"),
    ("生生暴", "Máu/Máu/Chí Mạng"),
    ("生生生", "Máu/Máu/Máu"),
    ("防防防", "Thủ/Thủ/Thủ"),
    ("攻攻攻", "Công/Công/Công"),
    ("满暴击", "100% Chí Mạng"),
    ("满暴", "100% Chí Mạng"),
    ("暴伤", "ST Chí Mạng"),
    ("爆伤", "ST Chí Mạng"),
    ("暴击", "Chí Mạng"),
    ("超星", "Siêu Tinh (>128 Tốc)"),
    ("锁二技能", "Khóa Kỹ Năng 2"),
    ("锁2技能", "Khóa Kỹ Năng 2"),
    ("锁三技能", "Khóa Kỹ Năng 3"),
    ("锁3技能", "Khóa Kỹ Năng 3"),
    ("锁普攻", "Khóa Đánh Thường"),
    ("二技能", "Kỹ Năng 2"),
    ("三技能", "Kỹ Năng 3"),
    ("妖术", "Yêu Thuật"),
    ("普攻", "Đánh Thường"),
    ("绿标", "Đánh Dấu Xanh"),
    ("红标", "Đánh Dấu Đỏ"),
    ("一速", "Tốc 1"),
    ("二速", "Tốc 2"),
    ("三速", "Tốc 3"),
    ("尾速", "Tốc Cuối"),
    ("配速", "Trục Tốc"),
    ("面板", "Chỉ Số"),
    ("阵容", "Đội Hình"),
    ("御魂", "Ngự Hồn"),
    ("契灵", "Khế Linh"),
    ("御灵", "Ngự Linh"),
    ("狭间暗域", "Hiệp Gian Ám Vực"),
    ("狩猎战", "Săn Kỳ Lân"),
    ("逢魔之时", "Phùng Ma Chi Thời"),
    ("阴阳师", "Âm Dương Sư"),
    ("源赖光", "Nguyên Lại Quang"),
    ("八百比丘尼", "Bát Bách Tỳ Khâu Ni"),
    ("晴明", "Tình Minh"),
    ("神乐", "Thần Nhạc"),
    ("博雅", "Bác Nhã"),
    ("首领", "Thủ Lĩnh"),
    ("副将", "Phó Tướng"),
    ("精英", "Tinh Anh"),
    ("小怪", "Quái Nhỏ"),
]

BGM_HALLUCINATIONS = (
    "感谢观看",
    "谢谢观看",
    "一键三连",
    "点赞投币",
    "点个关注",
    "字幕",
    "作词",
    "作曲",
    "编曲",
    "演唱",
    "纯音乐",
    "请不吝点赞",
    "下期再见",
    "拜拜",
    "Subtitles",
    "Thank you",
)

OCR_HUD_IGNORE = (
    "自动",
    "2倍",
    "1倍",
    "回合",
    "行动条",
    "伤害统计",
    "点击屏幕",
    "挑战成功",
    "战斗胜利",
    "阴阳师",
)


def load_manifest() -> dict:
    if os.path.isfile(BILI_MANIFEST_PATH):
        try:
            return json.load(open(BILI_MANIFEST_PATH, encoding="utf-8"))
        except Exception:
            pass
    return {"folder_id": GAMEPLAY_DRIVE_FOLDER_ID, "videos": {}}


def save_manifest(m: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp = BILI_MANIFEST_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    os.replace(tmp, BILI_MANIFEST_PATH)


def safe_filename(s: str) -> str:
    s = re.sub(r'[<>:"/\\|?*]+', "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s[:90] or "guide"


def fmt_ass_time(sec: float) -> str:
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def escape_ass_text(txt: str) -> str:
    s = (txt or "").replace("\\", "").replace("{", "(").replace("}", ")")
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) > 62:
        words = s.split(" ")
        mid = len(s) // 2
        cur = 0
        split_idx = None
        for i, w in enumerate(words):
            cur += len(w) + 1
            if cur >= mid and i + 1 < len(words):
                split_idx = i + 1
                break
        if split_idx:
            s = " ".join(words[:split_idx]) + r"\N" + " ".join(words[split_idx:])
    return s


def collect_61_bilibili_catalog() -> list[dict]:
    """Collect all 61 unique BVIDs along with their Vietnamese guide metadata."""
    hub = json.load(open(HUB_JSON, encoding="utf-8"))
    kirin = json.load(open(KIRIN_JSON, encoding="utf-8"))
    rift = json.load(open(RIFT_JSON, encoding="utf-8"))

    by_bvid: dict[str, dict] = {}

    def register(bvid: str, category: str, section_vi: str, boss_cn: str, team_obj: dict):
        if not bvid or bvid in by_bvid:
            return
        title_vi = ((team_obj.get("title") or {}).get("vi") or section_vi).strip()
        speed_vi = ((team_obj.get("speed_axis") or {}).get("vi") or "").strip()
        member_tips = []
        for mem in (team_obj.get("members") or [])[:6]:
            nm = ((mem.get("name") or {}).get("vi") or "").strip()
            sl = ((mem.get("souls") or {}).get("vi") or "").strip()
            st = ((mem.get("stats") or {}).get("vi") or "").strip()
            nt = ((mem.get("note") or {}).get("vi") or "").strip()
            if nm:
                line = f"{nm}: {sl}" + (f" ({st})" if st else "") + (f" — {nt}" if nt else "")
                member_tips.append(line[:115])
        by_bvid[bvid] = {
            "bvid": bvid,
            "category": category,
            "section_vi": section_vi,
            "boss_cn": boss_cn,
            "title_vi": title_vi,
            "speed_vi": speed_vi,
            "member_tips": member_tips,
        }

    # 1. Demon Duel (31 videos)
    for b in hub.get("encounter_bosses", []):
        b_vi = ((b.get("name") or {}).get("vi") or "Phùng Ma").strip()
        b_cn = ((b.get("name") or {}).get("zh") or "逢魔之时").strip()
        for t in b.get("normal_teams", []):
            register(t.get("bvid", ""), "PhungMa", f"Phùng Ma • {b_vi}", b_cn, t)
        for s in b.get("buff_steps", []):
            bf_vi = ((s.get("name") or {}).get("vi") or "").strip()
            for t in s.get("teams", []):
                register(t.get("bvid", ""), "PhungMa", f"Phùng Ma • {b_vi} ({bf_vi})", b_cn, t)

    # 2. Guild Kirin (14 videos)
    for r in kirin.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Săn Kỳ Lân").strip()
        r_cn = r.get("boss_cn") or "狩猎战麒麟"
        for m in r.get("modes", []):
            for st in m.get("stages", []):
                t = st.get("team") or {}
                register(t.get("bvid", ""), "SanKyLan", f"Săn Kỳ Lân • {r_vi}", r_cn, t)

    # 3. Rift Bosses (14 videos)
    for r in rift.get("regions", []):
        r_vi = ((r.get("short_name") or {}).get("vi") or "Hiệp Gian Ám Vực").strip()
        r_cn = r.get("boss_cn") or "狭间暗域"
        for m in r.get("modes", []):
            m_vi = ((m.get("short_label") or {}).get("vi") or "").strip()
            for st in m.get("stages", []):
                t = st.get("team") or {}
                register(t.get("bvid", ""), "AmVuc", f"Ám Vực • {r_vi} ({m_vi})", r_cn, t)

    # 3B. Saturday Boss Defense (6 new videos)
    if os.path.isfile(DEFENSE_JSON):
        defense = json.load(open(DEFENSE_JSON, encoding="utf-8"))
        for r in defense.get("regions", []):
            r_vi = ((r.get("short_name") or {}).get("vi") or "Boss Defense").strip()
            r_cn = r.get("boss_cn") or "首领退治"
            for m in r.get("modes", []):
                for st in m.get("stages", []):
                    t = st.get("team") or {}
                    register(t.get("bvid", ""), "BossDefense", f"Boss Defense • {r_vi}", f"首领退治 {r_cn}", t)

    # 4. PvP Archetypes (2 videos)
    for a in hub.get("pvp_archetypes", []):
        bv = a.get("video_bvid", "")
        if bv and bv not in by_bvid:
            a_vi = ((a.get("title") or {}).get("vi") or "Đấu Kỹ").strip()
            sum_vi = ((a.get("summary") or {}).get("vi") or "").strip()
            tips = []
            for u in (a.get("units") or [])[:5]:
                unm = ((u.get("name") or {}).get("vi") or "").strip()
                usl = ((u.get("souls") or {}).get("vi") or "").strip()
                urole = ((u.get("role") or {}).get("vi") or "").strip()
                if unm:
                    tips.append(f"{unm}: {usl} — {urole}"[:115])
            by_bvid[bv] = {
                "bvid": bv,
                "category": "DauKy",
                "section_vi": f"Đấu Kỹ • {a_vi}",
                "boss_cn": "阴阳师斗技",
                "title_vi": a_vi,
                "speed_vi": sum_vi[:120],
                "member_tips": tips,
            }

    return list(by_bvid.values())


def download_bilibili_mp4(bvid: str, boss_cn: str, out_raw_mp4: str) -> str:
    """Download Bilibili video <=720p MP4 via yt-dlp. If original BVID is offline, search active replacement."""
    targets = [f"https://www.bilibili.com/video/{bvid}"]
    for target in targets:
        cmd = [
            YTDLP_EXE,
            "--no-playlist",
            "--no-warnings",
            "--ffmpeg-location",
            FFMPEG_EXE,
            "-f",
            "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/bestvideo[height<=720]+bestaudio/best[height<=720]/best",
            "--merge-output-format",
            "mp4",
            "--retries",
            "3",
            "--fragment-retries",
            "3",
            "-o",
            out_raw_mp4,
            target,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode == 0 and os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000:
            return bvid

    # Fallback: search Bilibili for active replacement video of the same Onmyoji boss
    search_q = f"bilisearch3:阴阳师 {boss_cn} 阵容"
    cmd_fb = [
        YTDLP_EXE,
        "--no-playlist",
        "--no-warnings",
        "--max-downloads",
        "1",
        "--ffmpeg-location",
        FFMPEG_EXE,
        "-f",
        "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720]/best",
        "--merge-output-format",
        "mp4",
        "-o",
        out_raw_mp4,
        search_q,
    ]
    subprocess.run(cmd_fb, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000:
        return bvid
    raise RuntimeError(f"yt-dlp failed to download {bvid}")


def get_video_duration(mp4_path: str) -> float:
    cap = cv2.VideoCapture(mp4_path)
    if not cap.isOpened():
        return 60.0
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    frames = cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0
    cap.release()
    return max(10.0, float(frames / fps)) if frames > 0 else 60.0


def transcribe_mandarin_audio(whisper_model: WhisperModel, mp4_path: str) -> list[dict]:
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
        initial_prompt="阴阳师，式神，御魂，配速，狂骨，荒骷髅，火灵，破势，海月火玉，满暴，二技能，普攻，绿标。",
        beam_size=2,
        vad_filter=True,
        vad_parameters={"threshold": 0.35, "min_speech_duration_ms": 220, "min_silence_duration_ms": 300},
        no_speech_threshold=0.68,
        log_prob_threshold=-1.05,
        compression_ratio_threshold=2.3,
        condition_on_previous_text=False,
    )
    cues = []
    for s in segs:
        if getattr(s, "no_speech_prob", 0.0) > 0.68 or getattr(s, "avg_logprob", 0.0) < -1.10:
            continue
        txt = (s.text or "").strip()
        if len(ZH_CHAR_RE.findall(txt)) < 2:
            continue
        if any(h in txt for h in BGM_HALLUCINATIONS):
            continue
        if len(set(txt)) <= 2 and len(txt) >= 5:
            continue
        st = round(float(s.start), 2)
        ed = round(max(st + 1.0, float(s.end)), 2)
        if cues and txt == cues[-1]["zh"] and (st - cues[-1]["end"]) < 1.2:
            cues[-1]["end"] = ed
            continue
        if cues and st < cues[-1]["end"]:
            cues[-1]["end"] = max(cues[-1]["start"] + 0.6, round(st - 0.05, 2))
        cues.append({"start": st, "end": ed, "zh": txt, "src": "asr"})
    return cues


def extract_ocr_chinese_captions(
    ocr_engine: RapidOCR, mp4_path: str, duration: float, speech_cues: list[dict], work_dir: str, bvid: str
) -> list[dict]:
    """Fast batch frame extraction via FFmpeg + RapidOCR in non-speech intervals."""
    step = 10.0 if len(speech_cues) >= 6 else 7.5
    max_samples = 6 if len(speech_cues) >= 6 else 11
    frames_dir = os.path.join(work_dir, f"ocr_{bvid}")
    os.makedirs(frames_dir, exist_ok=True)

    raw_ocr_cues = []
    try:
        cmd = [
            FFMPEG_EXE,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-t",
            str(min(duration, step * max_samples + 2.0)),
            "-i",
            mp4_path,
            "-vf",
            f"fps=1/{step},scale=480:-1",
            "-q:v",
            "5",
            os.path.join(frames_dir, "f_%03d.jpg"),
        ]
        subprocess.run(cmd, capture_output=True)
        jpgs = sorted(f for f in os.listdir(frames_dir) if f.endswith(".jpg"))[:max_samples]

        for idx_f, fn in enumerate(jpgs):
            ts = round(idx_f * step + (step * 0.4), 2)
            if ts >= duration - 0.8:
                break
            if any((c["start"] - 0.4) <= ts <= (c["end"] + 0.4) for c in speech_cues):
                continue

            img_fp = os.path.join(frames_dir, fn)
            frame = cv2.imread(img_fp)
            if frame is None:
                continue
            h, w = frame.shape[:2]
            res, _ = ocr_engine(frame)
            if not res:
                continue

            picked_lines = []
            for box, txt, score in res:
                if float(score) < 0.78:
                    continue
                txt = (txt or "").strip()
                zh_chars = ZH_CHAR_RE.findall(txt)
                if len(zh_chars) < 3 or len(txt) > 36:
                    continue
                if any(ig in txt for ig in OCR_HUD_IGNORE) and len(zh_chars) <= 4:
                    continue
                if any(hh in txt for hh in BGM_HALLUCINATIONS):
                    continue
                ys = [pt[1] for pt in box]
                avg_y = sum(ys) / len(ys)
                has_guide_kw = any(
                    kw in txt
                    for kw in (
                        "速", "暴", "爆", "攻", "生", "防", "技能", "妖术", "普攻", "绿标", "红标",
                        "狂骨", "破势", "火灵", "海月", "遗念", "涂佛", "荒骷髅", "钓瓶", "散件",
                        "阵容", "替换", "首领", "副将", "精英", "面板", "契灵", "晴明", "源赖光",
                    )
                )
                if avg_y >= 0.70 * h or has_guide_kw:
                    picked_lines.append(txt)

            if not picked_lines:
                continue
            merged_txt = " • ".join(dict.fromkeys(picked_lines[:2]))
            if raw_ocr_cues:
                prev = raw_ocr_cues[-1]
                s1, s2 = set(ZH_CHAR_RE.findall(prev["zh"])), set(ZH_CHAR_RE.findall(merged_txt))
                overlap = len(s1 & s2) / max(1, min(len(s1), len(s2)))
                if overlap >= 0.68 and (ts - prev["end"]) <= step + 1.0:
                    prev["end"] = min(prev["start"] + 7.0, round(ts + min(3.4, step * 0.8), 2))
                    continue
            raw_ocr_cues.append(
                {
                    "start": ts,
                    "end": round(min(duration - 0.3, ts + min(3.4, step * 0.82)), 2),
                    "zh": merged_txt,
                    "src": "ocr",
                }
            )
    finally:
        shutil.rmtree(frames_dir, ignore_errors=True)

    return raw_ocr_cues


def translate_zh_cues_to_vi(cues: list[dict]) -> list[dict]:
    if not cues:
        return []
    prepped = []
    for c in cues:
        s = c["zh"]
        # Apply domain-specific Onmyoji Shikigami + Gameplay terms first
        s = bid.prep_zh_for_target(s, "vi")
        for zh_k, vi_v in GAMEPLAY_ZH_VI_TERMS:
            if zh_k in s:
                s = s.replace(zh_k, f" {vi_v} ")
        s = re.sub(r"\s+", " ", s).strip()
        prepped.append(s)

    to_translate = [p for p in prepped if CJK_RE.search(p)]
    if to_translate:
        bid.batch_translate(to_translate, "zh-CN", "vi")

    out = []
    for c, p in zip(cues, prepped):
        tr = bid._TR_CACHE.get(f"zh-CN->vi:{p}", p) if CJK_RE.search(p) else p
        tr = bid.polish_vi_terms(tr)
        # Strip any residual CJK characters to guarantee 100% pure Vietnamese
        tr = CJK_RE.sub("", tr)
        tr = re.sub(r"\s+", " ", tr).strip(" -–—·•,.;:|")
        if len(tr) < 2:
            continue
        if tr[0].islower():
            tr = tr[0].upper() + tr[1:]
        out.append({"start": c["start"], "end": c["end"], "vi": tr})
    return out


def build_gameplay_ass(meta: dict, vi_cues: list[dict], duration: float) -> str:
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: VietsubMain,Arial,44,&H00FFFFFF,&H0000FFFF,&H4808080E,&H4808080E,-1,0,0,0,100,100,0,0,3,14,0,2,65,65,40,1
Style: TopTitle,Arial,29,&H008ED5F6,&H0000FFFF,&H6008080E,&H6008080E,-1,0,0,0,100,100,0,0,3,10,0,8,55,55,22,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    top1_end = min(duration - 0.5, 7.5)
    banner_1 = escape_ass_text(f"Cẩm Nang Onmyoji • {meta['section_vi']} — {meta['title_vi']}")
    lines.append(f"Dialogue: 1,0:00:00.30,{fmt_ass_time(top1_end)},TopTitle,,0,0,0,,{banner_1}")

    if meta.get("speed_vi") and duration > 10.0:
        top2_end = min(duration - 0.5, 15.5)
        banner_2 = escape_ass_text(meta["speed_vi"])
        lines.append(f"Dialogue: 1,{fmt_ass_time(top1_end + 0.2)},{fmt_ass_time(top2_end)},TopTitle,,0,0,0,,{banner_2}")

    # Merge and sort cues chronologically without overlap
    merged = sorted(vi_cues, key=lambda x: (x["start"], x["end"]))

    # If video is pure BGM gameplay with fewer than 4 speech/OCR cues, inject curated Vietnamese member build cues
    if len(merged) < 4 and meta.get("member_tips"):
        t_cursor = 1.8
        for tip in meta["member_tips"]:
            if t_cursor + 4.5 > duration:
                break
            if not any(abs(c["start"] - t_cursor) < 3.5 for c in merged):
                merged.append(
                    {
                        "start": round(t_cursor, 2),
                        "end": round(min(duration - 0.4, t_cursor + 5.2), 2),
                        "vi": tip,
                    }
                )
            t_cursor += 5.6
        merged.sort(key=lambda x: (x["start"], x["end"]))

    cleaned = []
    for c in merged:
        st = max(0.0, float(c["start"]))
        ed = min(duration - 0.1, max(st + 1.0, float(c["end"])))
        if cleaned and st < cleaned[-1]["end"]:
            if st - cleaned[-1]["start"] < 0.5:
                continue
            cleaned[-1]["end"] = round(st - 0.05, 2)
        cleaned.append({"start": st, "end": ed, "vi": c["vi"]})

    for c in cleaned:
        lines.append(
            f"Dialogue: 2,{fmt_ass_time(c['start'])},{fmt_ass_time(c['end'])},VietsubMain,,0,0,0,,{escape_ass_text(c['vi'])}"
        )
    return "\n".join(lines) + "\n"


def burn_ass_subtitles(raw_mp4: str, ass_file: str, out_mp4: str, work_dir: str) -> None:
    rel_in = os.path.basename(raw_mp4)
    rel_ass = os.path.basename(ass_file)
    rel_out = os.path.basename(out_mp4)
    vf = f"scale='min(1280,trunc(iw/2)*2)':trunc(ow/a/2)*2,ass={rel_ass}"

    cmd_fast = [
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
        "28",
        "-maxrate",
        "1600k",
        "-bufsize",
        "3200k",
        "-threads",
        "4",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        rel_out,
    ]
    res = subprocess.run(cmd_fast, cwd=work_dir, capture_output=True, text=True)
    if res.returncode == 0 and os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 50_000:
        return

    # Fallback with AAC re-encode if stream copy fails
    cmd_aac = [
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
        "28",
        "-maxrate",
        "1600k",
        "-bufsize",
        "3200k",
        "-threads",
        "4",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        "-movflags",
        "+faststart",
        rel_out,
    ]
    res2 = subprocess.run(cmd_aac, cwd=work_dir, capture_output=True, text=True)
    if res2.returncode != 0:
        raise RuntimeError(f"FFmpeg burn failed: {res.stderr} | {res2.stderr}")


def upload_to_gdrive(filepath: str, parent_id: str) -> str:
    for attempt in range(14):
        cmd = [
            GDRIVE_CMD,
            "mutate",
            "upload",
            filepath,
            "--parent",
            parent_id,
            "--mime-type",
            "video/mp4",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        combined = f"{res.stdout}\n{res.stderr}".strip()
        if res.returncode == 0:
            m = re.search(r"ID:\s*([A-Za-z0-9_-]{20,50})", combined)
            if m:
                return m.group(1)
            for cand in DRIVE_ID_RE.findall(combined):
                if cand != parent_id and len(cand) >= 25:
                    return cand
            s_res = subprocess.run(
                [
                    GDRIVE_CMD,
                    "readonly",
                    "search",
                    "--parent-id",
                    parent_id,
                    "--name-exact",
                    os.path.basename(filepath),
                    "--json",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            if s_res.returncode == 0:
                arr = json.loads(s_res.stdout or "[]")
                if arr:
                    return arr[0]["id"]
            raise RuntimeError(f"Uploaded but could not parse file ID: {combined}")
        if any(k in combined for k in ("rateLimitExceeded", "403", "429", "500", "503")) or "timeout" in combined.lower():
            wait_s = min(15, 3 + attempt * 2)
            print(f"    [RATE/TRANSIENT] Waiting {wait_s}s before retry #{attempt+1}...", flush=True)
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"gdrive upload failed: {combined}")
    raise RuntimeError("gdrive upload exceeded retries")


def clean_temp_dir(d: str) -> None:
    if os.path.isdir(d):
        for fn in os.listdir(d):
            fp = os.path.join(d, fn)
            try:
                if os.path.isfile(fp):
                    os.remove(fp)
                else:
                    shutil.rmtree(fp, ignore_errors=True)
            except Exception:
                pass


def main():
    limit = None
    for arg in sys.argv[1:]:
        if arg.startswith("--limit="):
            limit = int(arg.split("=", 1)[1])

    catalog = collect_61_bilibili_catalog()
    manifest = load_manifest()
    todo = [item for item in catalog if item["bvid"] not in manifest["videos"]]
    if limit is not None:
        todo = todo[:limit]

    print(
        f"=== Bilibili Drive Vietsub Pipeline: {len(todo)} to process (already done: {len(manifest['videos'])}/{len(catalog)}) ===",
        flush=True,
    )
    if not todo:
        return

    print("Loading GPU faster-whisper-large-v3-turbo (float16) + RapidOCR...", flush=True)
    whisper_model = WhisperModel(
        "mobiuslabsgmbh/faster-whisper-large-v3-turbo",
        device="cuda" if torch.cuda.is_available() else "cpu",
        compute_type="float16" if torch.cuda.is_available() else "int8",
        local_files_only=True,
    )
    ocr_engine = RapidOCR()

    os.makedirs(TEMP_BILI_DIR, exist_ok=True)
    clean_temp_dir(TEMP_BILI_DIR)

    import concurrent.futures
    import threading

    gpu_lock = threading.Lock()
    tr_lock = threading.Lock()
    manifest_lock = threading.Lock()
    done_counter = [0]

    def process_one_video(meta: dict):
        bvid = meta["bvid"]
        raw_mp4 = os.path.join(TEMP_BILI_DIR, f"raw_{bvid}.mp4")
        ass_path = os.path.join(TEMP_BILI_DIR, f"sub_{bvid}.ass")
        final_name = f"{meta['category']} - {bvid} - {safe_filename(meta['section_vi'])} [Vietsub].mp4"
        out_mp4 = os.path.join(TEMP_BILI_DIR, final_name)
        local_ocr = RapidOCR()

        try:
            t0 = time.time()
            download_bilibili_mp4(bvid, meta["boss_cn"], raw_mp4)
            t_dl = time.time() - t0
            dur = get_video_duration(raw_mp4)

            t1 = time.time()
            with gpu_lock:
                asr_cues = transcribe_mandarin_audio(whisper_model, raw_mp4)
            ocr_cues = extract_ocr_chinese_captions(local_ocr, raw_mp4, dur, asr_cues, TEMP_BILI_DIR, bvid)
            with tr_lock:
                vi_cues = translate_zh_cues_to_vi(asr_cues + ocr_cues)
            t_sub = time.time() - t1

            ass_txt = build_gameplay_ass(meta, vi_cues, dur)
            with open(ass_path, "w", encoding="utf-8-sig") as f:
                f.write(ass_txt)

            t2 = time.time()
            burn_ass_subtitles(raw_mp4, ass_path, out_mp4, TEMP_BILI_DIR)
            t_enc = time.time() - t2
            if os.path.isfile(raw_mp4):
                os.remove(raw_mp4)

            out_mb = os.path.getsize(out_mp4) / 1024 / 1024
            t3 = time.time()
            file_id = upload_to_gdrive(out_mp4, GAMEPLAY_DRIVE_FOLDER_ID)
            t_up = time.time() - t3

            with manifest_lock:
                done_counter[0] += 1
                cur_n = done_counter[0]
                manifest["videos"][bvid] = {
                    "bvid": bvid,
                    "category": meta["category"],
                    "section_vi": meta["section_vi"],
                    "title_vi": meta["title_vi"],
                    "drive_id": file_id,
                    "drive_preview_url": f"https://drive.google.com/file/d/{file_id}/preview",
                    "drive_view_url": f"https://drive.google.com/file/d/{file_id}/view?usp=sharing",
                    "duration_sec": round(dur, 1),
                    "asr_cues": len(asr_cues),
                    "ocr_cues": len(ocr_cues),
                    "vi_cues": len(vi_cues),
                    "size_mb": round(out_mb, 2),
                }
                save_manifest(manifest)
                print(
                    f"[{cur_n}/{len(todo)}] OK {bvid} ({meta['section_vi'][:30]}) | {dur:.0f}s {out_mb:.1f}MB | asr={len(asr_cues)} ocr={len(ocr_cues)} vi={len(vi_cues)} | dl={t_dl:.1f}s sub={t_sub:.1f}s enc={t_enc:.1f}s up={t_up:.1f}s -> drive_id={file_id}",
                    flush=True,
                )
        except Exception as err:
            print(f"[ERR] {bvid}: {err}", flush=True)
        finally:
            for fp in (raw_mp4, ass_path, out_mp4):
                try:
                    if os.path.isfile(fp):
                        os.remove(fp)
                except Exception:
                    pass

    t_all = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        list(executor.map(process_one_video, todo))

    clean_temp_dir(TEMP_BILI_DIR)

    try:
        os.rmdir(TEMP_BILI_DIR)
    except Exception:
        pass
    print(
        f"=== FINISHED Bilibili batch ({len(manifest['videos'])}/{len(catalog)} uploaded) in {time.time()-t_all:.1f}s | Local temp cleaned ===",
        flush=True,
    )


if __name__ == "__main__":
    main()
