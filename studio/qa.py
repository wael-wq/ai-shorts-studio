"""Technical QA of a take + the images (and optional transcript) the qa-reviewer agent judges.

Per take, in qa/:
  NN_<take>_sheet.jpg        8 evenly spaced frames
  NN_<take>_line<i>.jpg      a frame mid-way through each dialogue line (speaker's mouth should be open)
  NN_<take>.transcript.txt   what is actually said (when [qa] whisper_python is available)
"""
import subprocess
import sys
from pathlib import Path

from . import media
from .core import ROOT, config, rel, write_json

WHISPER = r'''
import sys
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
segs, _ = m.transcribe(sys.argv[1])
print(" ".join(f"[{s.start:.1f}-{s.end:.1f}] {s.text.strip()}" for s in segs))
'''


def transcribe(clip):
    py = config()["qa"].get("whisper_python")
    if not py or not Path(py).exists():
        return None
    r = subprocess.run([py, "-c", WHISPER, str(clip)], capture_output=True, text=True, encoding="utf-8")
    return r.stdout.strip() if r.returncode == 0 else f"(transcription failed: {r.stderr.strip()[-200:]})"


def check(short, only=None, tid=None, listen=True):
    qa_dir = short.dir / "qa"
    qa_dir.mkdir(exist_ok=True)
    W, H = config()["render"]["output_size"]
    summary = {}
    for shot in short.shots():
        n = shot["n"]
        if only and n not in only:
            continue
        takes = shot.get("render", {}).get("takes", [])
        if not takes:
            print(f"{n}: no takes")
            continue
        take = next(t for t in takes if t["id"] == tid) if tid else takes[-1]
        clip = ROOT / take["file"]
        issues = []
        d = media.duration(clip)
        if abs(d - shot["duration"]) > 0.4:
            issues.append(f"duration {d:.2f}s, planned {shot['duration']}s")
        w, h = media.video_size(clip)
        if abs(w / h - W / H) > 0.02:
            issues.append(f"aspect {w}x{h}, expected {W}x{H} ratio")
        vol = media.mean_volume(clip)
        if shot.get("dialogue") and (vol is None or vol < -50):
            issues.append("dialogue planned but the clip is silent")
        sheet = qa_dir / f"{n}_{take['id']}_sheet.jpg"
        media.contact_sheet(clip, sheet)
        frames = []
        lines = shot.get("dialogue", [])
        for i, line in enumerate(lines):
            nxt = lines[i + 1]["t"] if i + 1 < len(lines) else d
            f = qa_dir / f"{n}_{take['id']}_line{i + 1}.jpg"
            media.frame_grab(clip, min(line["t"] + 0.6, (line["t"] + nxt) / 2), f)
            frames.append(rel(f))
        transcript = None
        if listen and lines:
            transcript = transcribe(clip)
            if transcript is not None:
                (qa_dir / f"{n}_{take['id']}.transcript.txt").write_text(transcript, encoding="utf-8")
        summary[n] = {"take": take["id"], "tech_issues": issues, "sheet": rel(sheet), "line_frames": frames,
                      "mean_volume_db": vol, "transcript": transcript,
                      "script": [f"{x['t']:.1f}s {x['speaker']}: {x['line']}" for x in lines]}
        print(f"{n} {take['id']}: {'OK' if not issues else '; '.join(issues)}  sheet {rel(sheet)}"
              + (f"\n   heard: {transcript}" if transcript else ""))
    write_json(qa_dir / "tech.json", summary)
    return summary
