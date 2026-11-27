"""ffmpeg/ffprobe helpers."""
import json
import subprocess
from pathlib import Path


def run(args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def duration(path):
    return float(probe(path)["format"]["duration"])


def has_audio(path):
    return any(s["codec_type"] == "audio" for s in probe(path)["streams"])


def video_size(path):
    v = next(s for s in probe(path)["streams"] if s["codec_type"] == "video")
    return int(v["width"]), int(v["height"])


def mean_volume(path):
    """Mean loudness in dB of the clip's audio (None when silent or no audio)."""
    if not has_audio(path):
        return None
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True)
    for line in r.stderr.splitlines():
        if "mean_volume" in line:
            return float(line.split(":")[1].replace("dB", ""))
    return None


def frame_grab(video, t, dest, width=480):
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    run(["-ss", f"{max(0.0, t):.2f}", "-i", video, "-frames:v", 1, "-vf", f"scale={width}:-2", dest])


def contact_sheet(video, dest, cols=4, rows=2, width=270):
    """Evenly spaced frames from a clip in one image, for visual QA."""
    n = cols * rows
    fps = n / max(duration(video), 0.1)
    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    run(["-i", video, "-vf", f"fps={fps:.4f},scale={width}:-2,tile={cols}x{rows}", "-frames:v", 1, dest])
