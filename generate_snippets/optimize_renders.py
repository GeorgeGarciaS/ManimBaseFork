#!/usr/bin/env python3
import argparse, os, shutil, subprocess, sys, tempfile, json

FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")

def get_video_info(path):
    """Get video stream info using ffprobe."""
    if not FFPROBE:
        return None
    
    cmd = [
        FFPROBE, "-v", "error",
        "-show_entries", "stream=codec_type,codec_name,duration",
        "-of", "json",
        path
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        streams = data.get("streams", [])
        
        has_video = any(s.get("codec_type") == "video" for s in streams)
        has_audio = any(s.get("codec_type") == "audio" for s in streams)
        
        return {
            "has_video": has_video,
            "has_audio": has_audio,
            "streams": streams
        }
    except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
        print(f"⚠️  Cannot probe {path}: {e}", file=sys.stderr)
        return None

def process_png(src_path, dest_path):
    """Simply copy PNG file to destination."""
    try:
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        shutil.copy2(src_path, dest_path)
        print(f"✅ Copied: {dest_path}")
        return True
    except Exception as e:
        print(f"❌ Failed to copy {src_path}: {e}", file=sys.stderr)
        return False

def speed_up_video_in_place(path):
    # Check if video is valid first
    info = get_video_info(path)
    if info is None:
        print(f"⏭️  Skipping {path} (cannot read file)", file=sys.stderr)
        return False
    
    if not info["has_video"]:
        print(f"⏭️  Skipping {path} (no video stream)", file=sys.stderr)
        return False
    
    # temp file next to original to avoid cross-device rename issues
    dir_, base = os.path.dirname(path), os.path.basename(path)
    fd, tmp = tempfile.mkstemp(prefix=".tmp_", suffix=".mp4", dir=dir_)
    os.close(fd)  # we'll let ffmpeg write to it

    has_audio = info["has_audio"]
    
    # Base command
    cmd = [
        FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
        "-i", path,
        "-vf", "setpts=0.5*PTS",
    ]
    
    # Add audio processing only if audio exists
    if has_audio:
        cmd.extend(["-filter:a", "atempo=2", "-c:a", "aac", "-b:a", "192k"])
    else:
        cmd.extend(["-an"])  # explicitly no audio
    
    # Video encoding settings
    cmd.extend(["-c:v", "libx264", "-preset", "fast", "-crf", "23", tmp])
    
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        os.replace(tmp, path)  # atomic replace on same filesystem
        audio_status = "with audio" if has_audio else "video only"
        print(f"✅ Replaced: {path} ({audio_status})")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed: {path}", file=sys.stderr)
        if e.stderr:
            print(f"   Error: {e.stderr.decode()}", file=sys.stderr)
        try:
            os.remove(tmp)
        except OSError:
            pass
        return False

def process_tree(root):
    if not FFMPEG:
        print("ffmpeg not found. On macOS: brew install ffmpeg", file=sys.stderr)
        sys.exit(1)
    
    if not FFPROBE:
        print("Error: ffprobe not found. Please install ffmpeg with ffprobe.", file=sys.stderr)
        sys.exit(1)

    success_count = 0
    skip_count = 0
    fail_count = 0

    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            # Skip temp files
            if name.startswith(".tmp_"):
                continue
            
            path = os.path.join(dirpath, name)
            lower_name = name.lower()
            
            # Handle PNG files
            if lower_name.endswith(".png"):
                # PNGs don't need processing, just count them
                print(f"✅ PNG found (no processing needed): {path}")
                success_count += 1
                continue
            
            # Handle MP4 files
            if lower_name.endswith(".mp4"):
                # Check file size - skip if empty or tiny
                try:
                    size = os.path.getsize(path)
                    if size < 1024:  # Less than 1KB
                        print(f"⏭️  Skipping {path} (file too small: {size} bytes)", file=sys.stderr)
                        skip_count += 1
                        continue
                except OSError:
                    skip_count += 1
                    continue
                
                info = get_video_info(path)
                if info and info["has_video"]:
                    if speed_up_video_in_place(path):
                        success_count += 1
                    else:
                        fail_count += 1
                else:
                    skip_count += 1

    print(f"\n📊 Summary: {success_count} succeeded, {skip_count} skipped, {fail_count} failed")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Recursively 2×-speed all .mp4s in a folder (in place). PNGs are left unchanged.")
    p.add_argument("--input", "-i", required=True, help="Root folder")
    args = p.parse_args()
    process_tree(os.path.abspath(args.input))