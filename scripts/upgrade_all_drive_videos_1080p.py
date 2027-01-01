# -*- coding: utf-8 -*-
"""
In-Place 1080p (1920x1080) Upgrader for all Google Drive Vietsub Videos:
- Stage 1: Upgrades the 27 NetEase CGs whose source height < 1080 to true 1920x1080 (Lanczos + letterbox pad)
           with native 1080p burned-in Vietsub, updating existing Drive File IDs in-place (`gdrive mutate update`).
           (The 22 NetEase CGs already at 1920x1080 are marked `upgraded_1080p: True` without redundant re-upload.)
- Stage 2: Downloads native 1080p (`height<=1080`, 1920px) streams for all 67 Bilibili Guide Videos,
           pads mobile widescreen (e.g. 1920x886) to exact 1920x1080 so Google Drive unlocks the `1080p` tier,
           burns native 1080p Vietsub, updates existing Drive File IDs in-place, and deletes local files immediately.
"""

import concurrent.futures
import json
import os
import shutil
import subprocess
import sys
import threading
import time

import av
import imageio_ffmpeg
import torch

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

import vietsub_upload_49_cgs_drive as cg_mod  # noqa: E402
import vietsub_upload_61_bilibili_drive as bili_mod  # noqa: E402

HUB_JSON = os.path.join(WEB_ROOT, "public", "data", "hub_i18n.json")
CG_MANIFEST_PATH = os.path.join(DATA_DIR, "drive_vietsub_manifest.json")
BILI_MANIFEST_PATH = os.path.join(DATA_DIR, "drive_bilibili_vietsub_manifest.json")

TEMP_1080_DIR = os.path.join(
    r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch",
    "tmp_1080p_upgrader",
)

FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
YTDLP_EXE = shutil.which("yt-dlp") or r"C:\Users\Admin\AppData\Local\Programs\Python\Python312\Scripts\yt-dlp.EXE"
GDRIVE_CMD = shutil.which("gdrive") or "gdrive"


def probe_dims(url_or_path: str) -> tuple[int, int]:
    try:
        opts = {"timeout": "8000000"} if url_or_path.startswith("http") else {}
        with av.open(url_or_path, options=opts) as cont:
            cc = cont.streams.video[0].codec_context
            return (int(cc.width), int(cc.height))
    except Exception:
        return (-1, -1)


def burn_1080p_ass(raw_mp4: str, ass_file: str, out_mp4: str, work_dir: str, maxrate: str = "3800k", crf: str = "23") -> None:
    rel_in = os.path.basename(raw_mp4)
    rel_ass = os.path.basename(ass_file)
    rel_out = os.path.basename(out_mp4)
    bufsize = f"{int(maxrate.rstrip('k')) * 2}k"
    # Force exact 1920x1080 output frame (aspect-preserved Lanczos scale + black cinema letterbox pad) BEFORE burning ASS!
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
            crf,
            "-maxrate",
            maxrate,
            "-bufsize",
            bufsize,
            "-threads",
            "4",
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
    raise RuntimeError(f"FFmpeg 1080p encode failed on {rel_in}")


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
            wait_s = min(15, 3 + attempt * 2)
            print(f"    [RATE/TRANSIENT] Waiting {wait_s}s before update retry #{attempt+1} on {file_id}...", flush=True)
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"gdrive mutate update failed for {file_id}: {combined}")
    raise RuntimeError(f"gdrive mutate update exceeded retries for {file_id}")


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
        "3",
        "--fragment-retries",
        "3",
        "-o",
        out_raw_mp4,
        target,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode == 0 and os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000:
        return

    # Fallback search if original BVID offline
    cmd_fb = [
        YTDLP_EXE,
        "--no-playlist",
        "--no-warnings",
        "--max-downloads",
        "1",
        "--ffmpeg-location",
        FFMPEG_EXE,
        "-f",
        "bestvideo[height<=1080]+bestaudio/best",
        "--merge-output-format",
        "mp4",
        "-o",
        out_raw_mp4,
        f"bilisearch3:阴阳师 {boss_cn} 阵容",
    ]
    subprocess.run(cmd_fb, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if not (os.path.isfile(out_raw_mp4) and os.path.getsize(out_raw_mp4) > 80_000):
        raise RuntimeError(f"yt-dlp 1080p download failed for {bvid}")


def run_cgs_1080p(limit: int | None = None):
    hub = json.load(open(HUB_JSON, encoding="utf-8"))
    cg_manifest = json.load(open(CG_MANIFEST_PATH, encoding="utf-8"))
    cgs_map = cg_manifest.get("cgs", {})
    cgs_by_id = {c["id"]: c for c in hub["cg_videos"] if not c.get("youtube_id")}

    # First mark any CG already >= 1080 height so we skip redundant re-encodes
    todo_cgs = []
    for cid, cg in cgs_by_id.items():
        entry = cgs_map.get(cid)
        if not entry or not entry.get("drive_id"):
            continue
        if entry.get("upgraded_1080p"):
            continue
        w, h = probe_dims(cg["mp4_url"])
        if h >= 1080:
            entry["upgraded_1080p"] = True
            entry["resolution"] = f"{w}x{h}"
        else:
            todo_cgs.append((cid, cg, entry, w, h))

    cg_mod.save_manifest(cg_manifest)
    if limit is not None:
        todo_cgs = todo_cgs[:limit]

    already_cnt = sum(1 for v in cgs_map.values() if v.get("upgraded_1080p"))
    print(f"=== STAGE 1 (CGs -> 1920x1080): {len(todo_cgs)} to upgrade (already 1080p: {already_cnt}/49) ===", flush=True)
    if not todo_cgs:
        return

    os.makedirs(TEMP_1080_DIR, exist_ok=True)
    manifest_lock = threading.Lock()
    done_n = [0]

    def _upgrade_one_cg(item):
        cid, cg, entry, src_w, src_h = item
        drive_id = entry["drive_id"]
        title_vi = (cg.get("title") or {}).get("vi") or cid
        subs = cg.get("subtitles") or []
        raw_mp4 = os.path.join(TEMP_1080_DIR, f"raw_{cid}.mp4")
        ass_fp = os.path.join(TEMP_1080_DIR, f"sub_{cid}.ass")
        out_mp4 = os.path.join(TEMP_1080_DIR, f"out1080_{cid}.mp4")
        try:
            t0 = time.time()
            cg_mod.download_file_stream(cg["mp4_url"], raw_mp4)
            t_dl = time.time() - t0

            with open(ass_fp, "w", encoding="utf-8-sig") as f:
                f.write(cg_mod.build_ass_content(title_vi, subs))

            t1 = time.time()
            burn_1080p_ass(raw_mp4, ass_fp, out_mp4, TEMP_1080_DIR, maxrate="4500k", crf="22")
            t_enc = time.time() - t1
            if os.path.isfile(raw_mp4):
                os.remove(raw_mp4)

            ow, oh = probe_dims(out_mp4)
            out_mb = os.path.getsize(out_mp4) / 1024 / 1024
            t2 = time.time()
            gdrive_update_inplace(drive_id, out_mp4)
            t_up = time.time() - t2

            with manifest_lock:
                done_n[0] += 1
                entry["upgraded_1080p"] = True
                entry["resolution"] = f"{ow}x{oh}"
                entry["size_mb"] = round(out_mb, 2)
                cg_mod.save_manifest(cg_manifest)
                print(
                    f"  [CG {done_n[0]}/{len(todo_cgs)}] OK {cid} ({src_w}x{src_h} -> {ow}x{oh}) | {out_mb:.1f}MB | dl={t_dl:.1f}s enc={t_enc:.1f}s up={t_up:.1f}s -> updated {drive_id}",
                    flush=True,
                )
        finally:
            for fp in (raw_mp4, ass_fp, out_mp4):
                try:
                    if os.path.isfile(fp):
                        os.remove(fp)
                except Exception:
                    pass

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(_upgrade_one_cg, todo_cgs))


def run_bilibili_1080p(limit: int | None = None):
    catalog = bili_mod.collect_61_bilibili_catalog()
    bili_manifest = bili_mod.load_manifest()
    vids_map = bili_manifest.get("videos", {})

    todo_bili = [
        meta
        for meta in catalog
        if meta["bvid"] in vids_map and not vids_map[meta["bvid"]].get("upgraded_1080p")
    ]
    if limit is not None:
        todo_bili = todo_bili[:limit]

    already_cnt = sum(1 for v in vids_map.values() if v.get("upgraded_1080p"))
    print(
        f"=== STAGE 2 (Bilibili -> 1920x1080): {len(todo_bili)} to upgrade (already 1080p: {already_cnt}/{len(catalog)}) ===",
        flush=True,
    )
    if not todo_bili:
        return

    print("Loading GPU faster-whisper-large-v3-turbo (float16)...", flush=True)
    whisper_model = WhisperModel(
        "mobiuslabsgmbh/faster-whisper-large-v3-turbo",
        device="cuda" if torch.cuda.is_available() else "cpu",
        compute_type="float16" if torch.cuda.is_available() else "int8",
        local_files_only=True,
    )

    os.makedirs(TEMP_1080_DIR, exist_ok=True)
    gpu_lock = threading.Lock()
    tr_lock = threading.Lock()
    manifest_lock = threading.Lock()
    done_n = [0]

    def _upgrade_one_bili(meta: dict):
        bvid = meta["bvid"]
        prev_entry = vids_map[bvid]
        drive_id = prev_entry["drive_id"]
        had_ocr = int(prev_entry.get("ocr_cues", 0)) > 0
        had_asr = int(prev_entry.get("asr_cues", 0)) > 0

        raw_mp4 = os.path.join(TEMP_1080_DIR, f"raw_{bvid}.mp4")
        ass_fp = os.path.join(TEMP_1080_DIR, f"sub_{bvid}.ass")
        out_mp4 = os.path.join(TEMP_1080_DIR, f"out1080_{bvid}.mp4")

        try:
            t0 = time.time()
            download_bilibili_1080p(bvid, meta["boss_cn"], raw_mp4)
            t_dl = time.time() - t0
            src_w, src_h = probe_dims(raw_mp4)
            dur = bili_mod.get_video_duration(raw_mp4)

            t1 = time.time()
            asr_cues = []
            if had_asr:
                with gpu_lock:
                    asr_cues = bili_mod.transcribe_mandarin_audio(whisper_model, raw_mp4)
            ocr_cues = []
            if had_ocr:
                local_ocr = RapidOCR()
                ocr_cues = bili_mod.extract_ocr_chinese_captions(local_ocr, raw_mp4, dur, asr_cues, TEMP_1080_DIR, bvid)
            with tr_lock:
                vi_cues = bili_mod.translate_zh_cues_to_vi(asr_cues + ocr_cues)
            t_sub = time.time() - t1

            with open(ass_fp, "w", encoding="utf-8-sig") as f:
                f.write(bili_mod.build_gameplay_ass(meta, vi_cues, dur))

            t2 = time.time()
            burn_1080p_ass(raw_mp4, ass_fp, out_mp4, TEMP_1080_DIR, maxrate="3600k", crf="23")
            t_enc = time.time() - t2
            if os.path.isfile(raw_mp4):
                os.remove(raw_mp4)

            ow, oh = probe_dims(out_mp4)
            out_mb = os.path.getsize(out_mp4) / 1024 / 1024
            t3 = time.time()
            gdrive_update_inplace(drive_id, out_mp4)
            t_up = time.time() - t3

            with manifest_lock:
                done_n[0] += 1
                prev_entry["upgraded_1080p"] = True
                prev_entry["resolution"] = f"{ow}x{oh}"
                prev_entry["src_resolution"] = f"{src_w}x{src_h}"
                prev_entry["size_mb"] = round(out_mb, 2)
                bili_mod.save_manifest(bili_manifest)
                print(
                    f"  [BILI {done_n[0]}/{len(todo_bili)}] OK {bvid} ({src_w}x{src_h} -> {ow}x{oh}) | {dur:.0f}s {out_mb:.1f}MB | dl={t_dl:.1f}s sub={t_sub:.1f}s enc={t_enc:.1f}s up={t_up:.1f}s -> updated {drive_id}",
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

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(_upgrade_one_bili, todo_bili))


def main():
    stage = "all"
    limit = None
    for arg in sys.argv[1:]:
        if arg.startswith("--stage="):
            stage = arg.split("=", 1)[1]
        elif arg.startswith("--limit="):
            limit = int(arg.split("=", 1)[1])

    os.makedirs(TEMP_1080_DIR, exist_ok=True)
    try:
        if stage in ("all", "cg"):
            run_cgs_1080p(limit=limit)
        if stage in ("all", "bili"):
            run_bilibili_1080p(limit=limit)
    finally:
        bili_mod.clean_temp_dir(TEMP_1080_DIR)
        try:
            os.rmdir(TEMP_1080_DIR)
        except Exception:
            pass
    print("=== ALL REQUESTED 1080P UPGRADES COMPLETED & TEMP CLEANED ===", flush=True)


if __name__ == "__main__":
    main()
