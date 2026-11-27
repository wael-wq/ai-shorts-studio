"""studio — the deterministic half of the pipeline. Agents call it; it never calls agents.

  python -m studio status [short]              compact state (start every session here)
  python -m studio library                     cast, locations, props, styles and which have approved images
  python -m studio new "<title>" --style <id>  create shorts/<slug>/
  python -m studio stage <short> <stage> <status> [--note ".."]
  python -m studio lint <short>                brief + shots consistency (exit 1 on errors)
  python -m studio prompt <short> [NN ...]     build prompts/NN.vK.txt + NN.request.json
  python -m studio uploads <short> NN          which request files still need uploading (media-id cache)
  python -m studio uploads-save '{"<file>": "<media_id>", ...}'
  python -m studio take <short> NN <file> [--job ID] [--credits N] [--model M] [--kind draft|final|lipsync|extend]
  python -m studio select <short> NN <take_id>
  python -m studio qa <short> [NN ...] [--take ID] [--no-listen]
  python -m studio verdict <short> NN pass|fail [--note ".."] [--correction ".."] [--take ID]
  python -m studio budget <short>
  python -m studio edit <short>                final/<id>.mp4 (+ _clean, .srt)
  python -m studio publish <short> [--cover NN] [--at SECONDS]
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from . import media
from .core import (HUMAN_GATES, LIBRARY, ROOT, SHORTS, STAGES, Short, all_shorts, config, entries, read_json, rel,
                   slugify, styles, write_json)

MEDIA_CACHE = LIBRARY / "higgsfield_media.json"


def file_key(path):
    p = ROOT / path
    st = p.stat()
    return f"{rel(p)}|{st.st_size}|{int(st.st_mtime)}"


def cmd_status(a):
    ids = [Short(a.short).id] if a.short else all_shorts()
    if not ids:
        print('no shorts yet: /new-short "<idea>"  (or: python -m studio new "<title>" --style <id>)')
    for sid in ids:
        sh = Short(sid)
        m = sh.meta()
        nxt, st = sh.next_stage()
        gate = " (HUMAN GATE)" if nxt in HUMAN_GATES and st == "needs_review" else ""
        print(f"{sh.id} «{m.get('title', '')}» style={m.get('style')} next={nxt or 'DONE'}[{st}]{gate} "
              f"credits={m.get('credits_spent', 0):.0f}/{m.get('budget', config()['budget']['credits_per_short'])}")
        print("   " + " ".join(f"{s}:{m['stages'].get(s, 'todo')[:4]}" for s in STAGES))
        if a.short:
            for shot in sh.shots():
                r = shot.get("render", {})
                tk = r.get("takes", [])
                qa = ((tk[-1].get("qa") or {}).get("result", "-")) if tk else "-"
                print(f"   {shot['n']} {shot.get('duration', '?')}s v{shot.get('version', 1)} lines={len(shot.get('dialogue', []))} "
                      f"takes={len(tk)} last_qa={qa} selected={r.get('selected')}")
            for line in m.get("log", [])[-3:]:
                print("   log:", line)


def cmd_library(a):
    for kind in ("cast", "locations", "props"):
        items = entries(kind)
        print(f"{kind}: " + (", ".join(f"{k}[{'ok' if (ROOT / v['image']).exists() else 'no image'}]" for k, v in items.items()) or "(none)"))
    print("styles: " + ", ".join(styles()))
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            print(f"missing tool: {tool}")


def cmd_new(a):
    if a.style not in styles():
        raise SystemExit(f"unknown style {a.style!r}; one of {list(styles())}")
    slug = slugify(a.title)
    n = len(all_shorts()) + 1
    d = SHORTS / f"{n:03d}-{slug}"
    for sub in ("shots", "stills", "prompts", "renders", "clips", "qa", "final", "publish"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    cfg = config()
    write_json(d / "short.json", {
        "id": d.name, "title": a.title, "logline": "", "hook": "", "style": a.style, "aspect": cfg["studio"]["aspect"],
        "target_seconds": None, "budget": cfg["budget"]["credits_per_short"], "cast": [], "locations": [], "props": [],
        "beats": [], "stages": {s: "todo" for s in STAGES}, "credits_spent": 0, "log": []})
    print(f"created {rel(d)}")


def cmd_stage(a):
    Short(a.short).set_stage(a.stage, a.status, a.note)
    print(f"{a.short} {a.stage} -> {a.status}")


def cmd_lint(a):
    sh = Short(a.short)
    m, cfg = sh.meta(), config()
    errors, warns = [], []
    if m.get("style") not in styles():
        errors.append(f"style {m.get('style')!r} not in library/styles")
    for kind, key in (("cast", "cast"), ("locations", "locations"), ("props", "props")):
        have = entries(kind)
        for x in m.get(key, []):
            if x not in have:
                errors.append(f"{kind[:-1] if kind != 'cast' else 'cast'} {x!r} not in library/{kind} (design stage creates it)")
    lo, hi = cfg["render"]["video_lengths"]
    total = 0
    cast = set(m.get("cast", []))
    for shot in sh.shots():
        n, D = shot["n"], shot.get("duration")
        total += D or 0
        if not isinstance(D, int) or not lo <= D <= hi:
            errors.append(f"{n}: duration must be a whole number {lo}-{hi}")
            continue
        for b in shot.get("action_timing", []):
            if not 0 <= b["t0"] < b["t1"] <= D + 0.01:
                errors.append(f"{n}: beat {b['t0']}-{b['t1']} outside 0-{D}")
        lines = shot.get("dialogue", [])
        for i, d in enumerate(lines):
            if d["speaker"] not in cast:
                errors.append(f"{n}: speaker {d['speaker']!r} is not in the short's cast")
            end = lines[i + 1]["t"] if i + 1 < len(lines) else D
            words = len(re.findall(r"\w+", d["line"]))
            room = end - d["t"] - 0.5
            if room <= 0 or words / room > 3.2:
                warns.append(f"{n}: line at {d['t']}s has {words} words in ~{max(room, 0):.1f}s (> 3 words/s): cramped")
        for r in shot.get("references", []):
            if r["ref"].split(":")[0] not in ("cast", "location", "prop", "still", "file"):
                errors.append(f"{n}: bad reference {r['ref']!r}")
        for k in ("scene_context", "first_frame", "camera"):
            if not shot.get(k):
                warns.append(f"{n}: no {k}")
    lo_s, hi_s = cfg["studio"]["short_seconds"]
    if sh.shot_ids() and not lo_s <= total <= hi_s + 10:
        warns.append(f"total {total}s (target {lo_s}-{hi_s}s before trims)")
    for e in errors:
        print("ERROR ", e)
    for w in warns:
        print("warn  ", w)
    print(f"{sh.id}: {len(sh.shot_ids())} shots, {total}s, {len(errors)} errors, {len(warns)} warnings")
    sys.exit(1 if errors else 0)


def cmd_prompt(a):
    from .prompts import build
    sh = Short(a.short)
    for n in a.shots or sh.shot_ids():
        build(sh, n)


def cmd_uploads(a):
    sh = Short(a.short)
    req = read_json(sh.dir / "prompts" / f"{a.n}.request.json")
    cache = read_json(MEDIA_CACHE, {})
    for m in req["medias"]:
        print(f"{m['role']:17} {m['file']}  ->  {cache.get(file_key(m['file'])) or 'UPLOAD'}")


def cmd_uploads_save(a):
    cache = read_json(MEDIA_CACHE, {})
    for f, mid in json.loads(a.mapping).items():
        cache[file_key(f)] = mid
    write_json(MEDIA_CACHE, cache)
    print(f"cached {len(cache)} media ids")


def cmd_take(a):
    from .takes import add
    add(Short(a.short), a.n, a.file, a.job, a.credits, a.model, a.kind, a.note)


def cmd_select(a):
    from .takes import select
    select(Short(a.short), a.n, a.take)


def cmd_qa(a):
    from .qa import check
    check(Short(a.short), set(a.shots) or None, a.take, not a.no_listen)


def cmd_verdict(a):
    from .takes import verdict
    verdict(Short(a.short), a.n, a.result, a.note or "", a.correction, a.take)


def cmd_budget(a):
    from .takes import budget
    budget(Short(a.short))


def cmd_edit(a):
    from .edit import assemble
    assemble(Short(a.short))


def cmd_publish(a):
    sh = Short(a.short)
    final = sh.dir / "final" / f"{sh.id}.mp4"
    if not final.exists():
        raise SystemExit("no final video; run edit first")
    ids = sh.shot_ids()
    n = a.cover or ids[0]
    clip = sh.dir / "clips" / f"{n}.mp4"
    t = a.at if a.at is not None else media.duration(clip) / 2
    cover = sh.dir / "publish" / "cover.jpg"
    media.frame_grab(clip, t, cover, width=1080)
    m = sh.meta()
    write_json(sh.dir / "publish" / "meta.json", {
        "video": rel(final), "clean_video": rel(sh.dir / "final" / f"{sh.id}_clean.mp4"), "cover": rel(cover),
        "cover_shot": n, "cover_time": round(t, 2), "seconds": round(media.duration(final), 1), "title": m.get("title"),
        "style": m.get("style"), "ai_label": True})
    print(f"cover {rel(cover)} (shot {n} @ {t:.1f}s); publish/meta.json written; the publisher writes publish/caption.md")


def cmd_uploads_check(a):
    cache = read_json(MEDIA_CACHE, {})
    for f in a.files:
        print(f"{f}  ->  {cache.get(file_key(f)) or 'UPLOAD'}")


def cmd_handoff(a):
    from . import handoff
    if a.action == "add":
        handoff.add(a.rest[0])
    elif a.action == "write":
        handoff.write()
    elif a.action == "list":
        handoff.listing()
    elif a.action == "done":
        if not a.url:
            raise SystemExit("handoff done <job> --gen <id> --url <rawUrl> [--url ...]")
        handoff.done(a.rest[0], a.gen, a.url)
    else:
        raise SystemExit("handoff add '<json>' | write | list | done <job> --gen ID --url URL")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="studio", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    def sub(name, fn, *args, **opts):
        s = sp.add_parser(name)
        for arg in args:
            s.add_argument(arg)
        for k, v in opts.items():
            s.add_argument(f"--{k.replace('_', '-')}", dest=k, **v)
        s.set_defaults(fn=fn)
        return s

    sub("status", cmd_status).add_argument("short", nargs="?")
    sub("library", cmd_library)
    sub("new", cmd_new, "title", style={"required": True})
    sub("stage", cmd_stage, "short", "stage", "status", note={})
    sub("lint", cmd_lint, "short")
    sub("prompt", cmd_prompt, "short").add_argument("shots", nargs="*")
    sub("uploads", cmd_uploads, "short", "n")
    sub("uploads-save", cmd_uploads_save, "mapping")
    sub("take", cmd_take, "short", "n", "file", job={}, credits={"type": float, "default": 0.0}, model={},
        kind={"default": "draft", "choices": ["draft", "final", "lipsync", "extend"]}, note={})
    sub("select", cmd_select, "short", "n", "take")
    sub("qa", cmd_qa, "short", take={}, no_listen={"action": "store_true"}).add_argument("shots", nargs="*")
    sub("verdict", cmd_verdict, "short", "n", "result", note={}, correction={}, take={})
    sub("budget", cmd_budget, "short")
    sub("edit", cmd_edit, "short")
    sub("publish", cmd_publish, "short", cover={}, at={"type": float})
    sub("uploads-check", cmd_uploads_check).add_argument("files", nargs="+")
    h = sub("handoff", cmd_handoff, "action")
    h.add_argument("rest", nargs="*")
    h.add_argument("--gen", action="append", default=[])
    h.add_argument("--url", action="append", default=[])
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
