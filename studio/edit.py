"""Assemble a short: selected clips in order with their own (native) audio, optional trims, optional captions
and end card, loudness normalised.

Outputs final/<id>.mp4, final/<id>_clean.mp4 (no captions/end card) and final/<id>.srt (when there is dialogue).
Captions use ffmpeg drawtext (text_shaping) — the libass subtitles filter mis-orders RTL text on Windows builds.
"""
import os

from . import media
from .core import ROOT, config, rel

LINE_CHARS, SIZE, LINE_H, MARGIN = 30, 62, 82, 300


def _ts(sec):
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def wrap(text, width=LINE_CHARS):
    rows = -(-len(text) // width)
    target = len(text) / rows if rows > 1 else width
    lines, cur = [], []
    for word in text.split():
        if cur and len(" ".join(cur + [word])) > target + 3 and len(lines) < rows - 1:
            lines.append(" ".join(cur))
            cur = []
        cur.append(word)
    return lines + ([" ".join(cur)] if cur else [])


def _ff(path):
    return str(path).replace("\\", "/").replace(":", r"\:")


def caption_filters(events, end, out_dir, H, cfg):
    font = _ff(cfg["caption_fontfile"])
    mark = "‏" if cfg.get("caption_rtl") else ""
    out_dir.mkdir(parents=True, exist_ok=True)
    filters = []
    for k, (a, b, text) in enumerate(events):
        rows = wrap(text)
        for r, row in enumerate(rows):
            f = out_dir / f"{k:02d}_{r}.txt"
            f.write_text(mark + row + mark, encoding="utf-8")
            y = H - MARGIN - (len(rows) - r) * LINE_H
            filters.append(f"drawtext=fontfile='{font}':textfile='{_ff(rel(f))}':text_shaping=1:fontsize={SIZE}:"
                           f"fontcolor=white:borderw=5:bordercolor=black@0.85:x=(w-text_w)/2:y={y}:"
                           f"enable='between(t,{a:.3f},{b:.3f})'")
    if end:
        a, b, text = end
        f = out_dir / "end.txt"
        f.write_text(mark + text + mark, encoding="utf-8")
        filters.append(f"drawtext=fontfile='{font}':textfile='{_ff(rel(f))}':text_shaping=1:fontsize=96:"
                       f"fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=24:x=(w-text_w)/2:y=240:"
                       f"enable='between(t,{a:.3f},{b:.3f})'")
    return ",".join(filters)


def assemble(short):
    cfg = config()
    W, H = cfg["render"]["output_size"]
    fps = cfg["render"]["fps"]
    shots = short.shots()
    missing = [s["n"] for s in shots if not (short.dir / "clips" / f"{s['n']}.mp4").exists()]
    if missing:
        raise SystemExit(f"no selected clip for shots {missing}")
    final = short.dir / "final"
    final.mkdir(exist_ok=True)
    inputs, chains, cursor, subs = [], [], 0.0, []
    for i, s in enumerate(shots):
        clip = short.dir / "clips" / f"{s['n']}.mp4"
        d = media.duration(clip)
        a, b = s.get("trim", [0.0, d])
        b = min(b, d)
        D = round(b - a, 3)
        inputs += ["-i", clip]
        chains.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,"
                      f"fps={fps},trim=start={a}:duration={D},setpts=PTS-STARTPTS[v{i}]")
        if media.has_audio(clip):
            chains.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={a}:duration={D},"
                          f"asetpts=PTS-STARTPTS[a{i}]")
        else:
            chains.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={D}[a{i}]")
        lines = s.get("dialogue", [])
        for j, line in enumerate(lines):
            t1 = lines[j + 1]["t"] if j + 1 < len(lines) else d
            if a <= line["t"] < b:
                subs.append((cursor + line["t"] - a, cursor + min(t1, b) - a, line["line"]))
        cursor += D
    ec = cfg["edit"]
    end_len = 1.2 if ec.get("end_card") else 0.0
    n = len(shots)
    graph = (";".join(chains) + f";{''.join(f'[v{i}][a{i}]' for i in range(n))}concat=n={n}:v=1:a=1[vc][ac];"
             f"[vc]tpad=stop_mode=clone:stop_duration={end_len}[vx];"
             f"[ac]apad=pad_dur={end_len},loudnorm=I={ec['loudness_lufs']}:TP=-1.5:LRA=11[ax]")
    clean = final / f"{short.id}_clean.mp4"
    media.run([*inputs, "-filter_complex", graph, "-map", "[vx]", "-map", "[ax]", "-c:v", "libx264", "-crf", 18,
               "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", clean])
    if subs:
        (final / f"{short.id}.srt").write_text(
            "\n".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(subs, 1)), encoding="utf-8")
    out = clean
    events = subs if ec.get("captions") else []
    end = (cursor, cursor + end_len, ec["end_card"]) if ec.get("end_card") else None
    if events or end:
        script = final / "captions" / "filter.txt"
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text(caption_filters(events, end, final / "captions", H, ec), encoding="utf-8")
        out = final / f"{short.id}.mp4"
        cwd = os.getcwd()
        os.chdir(ROOT)
        try:
            media.run(["-i", clean, "-/vf", rel(script), "-c:v", "libx264", "-crf", 18, "-preset", "slow",
                       "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out])
        finally:
            os.chdir(cwd)
    else:
        out = final / f"{short.id}.mp4"
        media.run(["-i", clean, "-c", "copy", out])
    print(f"{rel(out)}  {media.duration(out):.1f}s  ({len(shots)} shots, {len(subs)} lines)")
    return out
