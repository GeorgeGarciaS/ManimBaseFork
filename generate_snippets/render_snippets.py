#!/usr/bin/env python3
"""
Simplified render_snippets.py
- CWD = repo root
- Reads images from <root>/images
- Writes to <root>/videos
- Moves output (mp4/png) into the snippet folder after each render
- Streams manimgl output live
"""

import argparse
import os
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import List, Optional

# -------------------- utilities --------------------

def repo_root() -> Path:
    override = os.environ.get("MANIMBASE_ROOT")
    return Path(override).expanduser().resolve() if override else Path(__file__).resolve().parents[1]

def find_snippets(out_dir: Path) -> List[Path]:
    return [p for p in out_dir.rglob("snippet.py") if p.is_file()]

def sanitize_extra_args(args: List[str]) -> List[str]:
    """Remove --video_dir and --file_name duplicates."""
    cleaned, skip = [], False
    for a in args:
        if skip:
            skip = False
            continue
        if a in {"--video_dir", "--file_name"}:
            skip = True
            continue
        if a.startswith("--video_dir=") or a.startswith("--file_name="):
            continue
        cleaned.append(a)
    return cleaned

def clear_scene_outputs(videos_dir: Path, scene: str):
    for pat in (f"{scene}*.mp4", f"{scene}*.png"):
        for f in videos_dir.glob(pat):
            try: f.unlink()
            except Exception: pass

def newest(paths: List[Path]) -> Optional[Path]:
    return max(paths, key=lambda p: p.stat().st_mtime) if paths else None

def newest_outputs(videos_dir: Path, scene: str) -> List[Path]:
    latest = []
    latest_png = newest(list(videos_dir.glob(f"{scene}*.png")))
    latest_mp4 = newest(list(videos_dir.glob(f"{scene}*.mp4")))
    if latest_png: latest.append(latest_png)
    if latest_mp4: latest.append(latest_mp4)
    return latest

def is_single_frame_video(video_path: Path, threshold: float = 0.5) -> bool:
    """Check if video is basically a still frame."""
    try:
        r = subprocess.run(
            ["ffprobe","-v","error","-show_entries","format=duration",
             "-of","default=noprint_wrappers=1:nokey=1",str(video_path)],
            capture_output=True, text=True, timeout=5
        )
        if r.returncode != 0: return True
        s = (r.stdout or "").strip()
        if not s or s == "N/A": return True
        return float(s) <= threshold
    except Exception:
        try: return video_path.stat().st_size < 50_000
        except: return True

def safe_move(src: Path, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    base, ext = dest.stem, dest.suffix
    i = 1
    while dest.exists():
        dest = dest.with_name(f"{base}_{i}{ext}")
        i += 1
    shutil.move(str(src), str(dest))
    return dest

# -------------------- live logging runner --------------------

def run_manimgl_live(cmd: List[str], cwd: Path, timeout: int, scene: str) -> bool:
    print(f"\n[run] {scene}\n     {' '.join(cmd)}\n")
    sys.stdout.flush()
    try:
        proc = subprocess.Popen(
            cmd, cwd=str(cwd),
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, bufsize=1, universal_newlines=True
        )
        t0 = time.time()
        for line in iter(proc.stdout.readline, ''):
            print(line, end='')  # live output
            sys.stdout.flush()
            if time.time() - t0 > timeout:
                proc.kill()
                print(f"[timeout] {scene} > {timeout}s")
                return False
        proc.wait()
        if proc.returncode != 0:
            print(f"[error] manimgl failed for {scene} (exit {proc.returncode})")
            return False
        return True
    except subprocess.TimeoutExpired:
        print(f"[timeout] {scene} > {timeout}s")
        return False
    except Exception as e:
        print(f"[error] Unexpected for {scene}: {e}")
        return False

# -------------------- main render logic --------------------

def render_snippet(manimgl_bin: str, root: Path, snippet: Path, extra_args: List[str], timeout: int):
    scene = snippet.parent.name
    videos_dir = root / "videos"
    videos_dir.mkdir(parents=True, exist_ok=True)

    clear_scene_outputs(videos_dir, scene)

    cmd = [manimgl_bin, str(snippet.resolve()), scene] + sanitize_extra_args(extra_args) + [
        "--video_dir", str(videos_dir),
        "--file_name", scene,
    ]
    if not run_manimgl_live(cmd, root, timeout, scene):
        return []

    # get latest mp4/png
    time.sleep(0.5)
    picks = newest_outputs(videos_dir, scene)
    mp4 = newest([p for p in picks if p.suffix == ".mp4"])
    png = newest([p for p in picks if p.suffix == ".png"])

    # re-render if single-frame
    if mp4 and not png and is_single_frame_video(mp4):
        print(f"[info] {scene}.mp4 seems single-frame; re-rendering as PNG (-s)")
        mod = extra_args.copy()
        if "-s" not in mod:
            if "-w" in mod: mod.insert(mod.index("-w"), "-s")
            else: mod.insert(0, "-s")
        cmd_png = [manimgl_bin, str(snippet.resolve()), scene] + sanitize_extra_args(mod) + [
            "--video_dir", str(videos_dir),
            "--file_name", scene,
        ]
        run_manimgl_live(cmd_png, root, timeout, scene)
        time.sleep(0.5)
        picks = newest_outputs(videos_dir, scene)

    # move media
    moved = []
    for f in picks:
        dest = snippet.parent / f"{scene}{f.suffix}"
        moved.append(safe_move(f, dest))
        print(f"[ok] moved → {dest}")
    if not moved:
        print(f"[warn] No output for {scene}")
    return moved

# -------------------- CLI --------------------

def main():
    ap = argparse.ArgumentParser(description="Render snippets with live output, move videos/images to snippet folders.")
    ap.add_argument("--input", required=True, help="Input folder containing snippet.py files")
    ap.add_argument("--manimgl", default="manimgl", help="ManimGL binary")
    ap.add_argument("--args", default="-w --fps 5 -l -r 854x480", help="Extra args for manimgl")
    ap.add_argument("--timeout", type=int, default=300, help="Timeout per snippet (s)")
    args = ap.parse_args()

    root = repo_root()
    out_dir = Path(args.input).resolve()
    extra_args = shlex.split(args.args)
    snippets = find_snippets(out_dir)
    if not snippets:
        print(f"No snippet.py found under: {out_dir}")
        sys.exit(0)

    print(f"Found {len(snippets)} snippets.\nRoot: {root}\nVideos: {root/'videos'}\nArgs: {extra_args}\n")

    ok = fail = 0
    for snip in snippets:
        moved = render_snippet(args.manimgl, root, snip, extra_args, args.timeout)
        if moved: ok += 1
        else: fail += 1

    print("\n=== SUMMARY ===")
    print(f"✓ Successes: {ok}")
    print(f"✗ Failures:  {fail}")

if __name__ == "__main__":
    main()
