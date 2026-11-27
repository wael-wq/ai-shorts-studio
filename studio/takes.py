"""Render bookkeeping: register takes, track credits, select keepers, record QA verdicts and corrections."""
import datetime
import shutil
from pathlib import Path

from .core import LIBRARY, ROOT, config, rel


def _today():
    return datetime.date.today().isoformat()


def add(short, n, file, job=None, credits=0.0, model=None, kind="draft", note=None):
    shot = short.shot(n)
    r = shot.setdefault("render", {"takes": [], "selected": None})
    v = shot.get("version", 1)
    tid = f"v{v}t{sum(1 for t in r['takes'] if t['id'].split('t')[0] == f'v{v}') + 1}"
    dest = short.dir / "renders" / f"{n}_{tid}_{kind}.mp4"
    dest.parent.mkdir(exist_ok=True)
    src = Path(file) if Path(file).is_absolute() else ROOT / file
    if src.resolve() != dest.resolve():
        shutil.copy(src, dest)
    r["takes"].append({"id": tid, "file": rel(dest), "kind": kind, "job_id": job, "model": model,
                       "credits": credits, "date": _today(), "qa": None, "note": note})
    short.save_shot(shot)
    meta = short.meta()
    meta["credits_spent"] = round(meta.get("credits_spent", 0) + credits, 2)
    short.save_meta(meta)
    print(f"{n} {tid} -> {rel(dest)}  (short credits {meta['credits_spent']}/{meta.get('budget', config()['budget']['credits_per_short'])})")


def select(short, n, tid):
    shot = short.shot(n)
    take = next((t for t in shot.get("render", {}).get("takes", []) if t["id"] == tid), None)
    if not take:
        raise SystemExit(f"shot {n} has no take {tid}")
    shot["render"]["selected"] = tid
    short.save_shot(shot)
    dest = short.dir / "clips" / f"{n}.mp4"
    dest.parent.mkdir(exist_ok=True)
    shutil.copy(ROOT / take["file"], dest)
    print(f"{n}: selected {tid} -> {rel(dest)}")


def verdict(short, n, result, note="", correction=None, tid=None):
    shot = short.shot(n)
    takes = shot.get("render", {}).get("takes", [])
    if not takes:
        raise SystemExit(f"shot {n} has no takes")
    take = next(t for t in takes if t["id"] == tid) if tid else takes[-1]
    take["qa"] = {"result": result, "note": note, "date": _today()}
    if result == "fail" and correction:
        shot["version"] = shot.get("version", 1) + 1
        shot.setdefault("corrections", []).append(f"THIS IS A CORRECTION (V{shot['version']}): {correction}")
        with open(LIBRARY / "lessons.md", "a", encoding="utf-8") as f:
            f.write(f"- {_today()} · {short.id}/{n} {take['id']} · {note} · {correction}\n")
    short.save_shot(shot)
    print(f"{n} {take['id']}: {result}" + (f"; next build is V{shot['version']}" if result == "fail" and correction else ""))


def budget(short):
    meta, b = short.meta(), config()["budget"]
    for shot in short.shots():
        takes = shot.get("render", {}).get("takes", [])
        flag = "  <-- at max takes" if len(takes) >= b["max_takes_per_shot"] else ""
        print(f"{shot['n']}: {len(takes)} takes, {sum(t.get('credits', 0) for t in takes):.0f} credits, "
              f"selected={shot.get('render', {}).get('selected')}{flag}")
    print(f"short: {meta.get('credits_spent', 0):.0f}/{meta.get('budget', b['credits_per_short'])} credits")
