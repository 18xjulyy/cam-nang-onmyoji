# -*- coding: utf-8 -*-
"""
Resumable GPU Hardsub + Google Drive Upload + Immediate Local Cleanup for the 49 NetEase CG videos.
Downloads 1 CG -> burns Vietnamese ASS subtitles via NVIDIA h264_nvenc -> uploads to Google Drive
folder 01_Phim_CG_Vietsub -> records Drive File ID -> immediately deletes local video files.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request

import imageio_ffmpeg

WEB_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(WEB_ROOT, "data")
HUB_JSON = os.path.join(WEB_ROOT, "public", "data", "hub_i18n.json")
MANIFEST_PATH = os.path.join(DATA_DIR, "drive_vietsub_manifest.json")
TEMP_WORK_DIR = os.path.join(
    r"C:\Users\Admin\.gemini\antigravity\brain\20b375ec-1be5-4a8c-ad19-302ed415486f\scratch",
    "tmp_vietsub_worker",
)

CG_DRIVE_FOLDER_ID = "1Y5QSZi9EGPFxQhQ3XXlCKWJntoztUXzq"
FFMPEG_EXE = imageio_ffmpeg.get_ffmpeg_exe()
GDRIVE_CMD = shutil.which("gdrive") or "gdrive"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0"}
DRIVE_ID_RE = re.compile(r"\b([A-Za-z0-9_-]{25,45})\b")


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
    # Wrap long lines cleanly around ~54 chars for 16:9 readability
    if len(s) > 58:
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


def build_ass_content(title_vi: str, subs: list[dict]) -> str:
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: VietsubMain,Arial,46,&H00FFFFFF,&H0000FFFF,&H5008080E,&H5008080E,-1,0,0,0,100,100,0,0,3,15,0,2,70,70,42,1
Style: TopTitle,Arial,30,&H0096D8F8,&H0000FFFF,&H7008080E,&H7008080E,-1,0,0,0,100,100,0,0,3,10,0,8,60,60,26,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    clean_title = escape_ass_text(f"Cẩm Nang Onmyoji • {title_vi}")
    lines.append(f"Dialogue: 1,0:00:00.40,0:00:07.50,TopTitle,,0,0,0,,{clean_title}")
    for seg in subs:
        vi_txt = (seg.get("vi") or "").strip()
        if not vi_txt:
            continue
        st = float(seg.get("start", 0.0))
        ed = max(st + 0.8, float(seg.get("end", st + 2.0)))
        lines.append(
            f"Dialogue: 2,{fmt_ass_time(st)},{fmt_ass_time(ed)},VietsubMain,,0,0,0,,{escape_ass_text(vi_txt)}"
        )
    return "\n".join(lines) + "\n"


def load_manifest() -> dict:
    if os.path.isfile(MANIFEST_PATH):
        try:
            return json.load(open(MANIFEST_PATH, encoding="utf-8"))
        except Exception:
            pass
    return {"root_folder_id": "1snG8JpCLoUue8Xnnz6FPNsbEyJWfkh0j", "cgs": {}, "bilibili": {}}


def save_manifest(m: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp = MANIFEST_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    os.replace(tmp, MANIFEST_PATH)


def safe_filename(s: str) -> str:
    s = re.sub(r'[<>:"/\\|?*]+', "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s[:95] or "video"


def download_file_stream(url: str, dest: str) -> None:
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=45) as resp, open(dest, "wb") as out:
                shutil.copyfileobj(resp, out, length=1024 * 512)
            if os.path.getsize(dest) > 50_000:
                return
        except Exception as e:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"Download failed for {url}")


def burn_ass_subtitles(raw_mp4: str, ass_file: str, out_mp4: str, work_dir: str) -> None:
    rel_in = os.path.basename(raw_mp4)
    rel_ass = os.path.basename(ass_file)
    rel_out = os.path.basename(out_mp4)
    vf = f"scale=trunc(iw/2)*2:trunc(ih/2)*2,ass={rel_ass}"

    # Try NVIDIA RTX NVENC hardware encoder first
    cmd_nvenc = [
        FFMPEG_EXE,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        rel_in,
        "-vf",
        vf,
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p4",
        "-cq",
        "23",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        rel_out,
    ]
    res = subprocess.run(cmd_nvenc, cwd=work_dir, capture_output=True, text=True)
    if res.returncode == 0 and os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 50_000:
        return

    # Fallback to libx264
    cmd_cpu = [
        FFMPEG_EXE,
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        rel_in,
        "-vf",
        vf,
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "22",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        rel_out,
    ]
    res2 = subprocess.run(cmd_cpu, cwd=work_dir, capture_output=True, text=True)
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
            # Parse file ID from stdout or fallback to exact-name search in parent folder
            m = re.search(r"ID:\s*([A-Za-z0-9_-]{20,50})", combined)
            if m:
                return m.group(1)
            for cand in DRIVE_ID_RE.findall(combined):
                if cand != parent_id and len(cand) >= 25:
                    return cand
            # Fallback search in parent folder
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
            raise RuntimeError(f"Uploaded but could not parse file ID from output: {combined}")
        if "rateLimitExceeded" in combined or "403" in combined or "429" in combined or "500" in combined or "503" in combined or "timeout" in combined.lower():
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

    hub = json.load(open(HUB_JSON, encoding="utf-8"))
    manifest = load_manifest()
    cgs_todo = [
        c
        for c in hub["cg_videos"]
        if not c.get("youtube_id") and c["id"] not in manifest["cgs"]
    ]
    if limit is not None:
        cgs_todo = cgs_todo[:limit]

    print(
        f"=== CG Drive Vietsub Pipeline: {len(cgs_todo)} to process (already done: {len(manifest['cgs'])}) ===",
        flush=True,
    )
    os.makedirs(TEMP_WORK_DIR, exist_ok=True)
    clean_temp_dir(TEMP_WORK_DIR)

    t_all = time.time()
    for idx, cg in enumerate(cgs_todo, 1):
        cid = cg["id"]
        title_vi = (cg.get("title") or {}).get("vi") or cid
        subs = cg.get("subtitles") or []
        t0 = time.time()
        clean_temp_dir(TEMP_WORK_DIR)

        raw_mp4 = os.path.join(TEMP_WORK_DIR, "raw.mp4")
        ass_path = os.path.join(TEMP_WORK_DIR, "sub.ass")
        final_name = f"{cid} - {safe_filename(title_vi)} [Vietsub].mp4"
        out_mp4 = os.path.join(TEMP_WORK_DIR, final_name)

        try:
            download_file_stream(cg["mp4_url"], raw_mp4)
            t_dl = time.time() - t0

            with open(ass_path, "w", encoding="utf-8-sig") as f:
                f.write(build_ass_content(title_vi, subs))

            t1 = time.time()
            burn_ass_subtitles(raw_mp4, ass_path, out_mp4, TEMP_WORK_DIR)
            t_enc = time.time() - t1
            # Delete raw_mp4 immediately after encoding to minimize disk footprint
            if os.path.isfile(raw_mp4):
                os.remove(raw_mp4)

            out_mb = os.path.getsize(out_mp4) / 1024 / 1024
            t2 = time.time()
            file_id = upload_to_gdrive(out_mp4, CG_DRIVE_FOLDER_ID)
            t_up = time.time() - t2

            manifest["cgs"][cid] = {
                "drive_id": file_id,
                "drive_preview_url": f"https://drive.google.com/file/d/{file_id}/preview",
                "drive_view_url": f"https://drive.google.com/file/d/{file_id}/view?usp=sharing",
                "title_vi": title_vi,
                "subs_count": len(subs),
                "size_mb": round(out_mb, 2),
            }
            save_manifest(manifest)
            print(
                f"[{idx}/{len(cgs_todo)}] OK {cid} ({title_vi[:34]}) | {out_mb:.1f}MB | subs={len(subs)} | dl={t_dl:.1f}s enc={t_enc:.1f}s up={t_up:.1f}s -> drive_id={file_id}",
                flush=True,
            )
            time.sleep(0.5)
        finally:
            clean_temp_dir(TEMP_WORK_DIR)

    try:
        os.rmdir(TEMP_WORK_DIR)
    except Exception:
        pass
    print(
        f"=== FINISHED batch ({len(manifest['cgs'])}/49 total CGs uploaded) in {time.time()-t_all:.1f}s | Local temp cleaned ===",
        flush=True,
    )


if __name__ == "__main__":
    main()
