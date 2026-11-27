"""Paths, config, JSON I/O, the library and the short's state machine. Standard library only."""
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBRARY = ROOT / "library"
SHORTS = ROOT / "shorts"

# Production stages, in order. Each is owned by one agent (see CLAUDE.md).
STAGES = ["brief", "design", "board", "stills", "prompts", "render", "qa", "edit", "publish"]
STATUSES = ["todo", "in_progress", "needs_review", "approved", "done", "skipped", "blocked"]
HUMAN_GATES = {"brief", "design", "edit"}   # plus the budget gate inside render


def config():
    with open(ROOT / "config" / "studio.toml", "rb") as f:
        return tomllib.load(f)


def read_json(path, default=None):
    path = Path(path)
    if not path.exists():
        if default is not None:
            return default
        raise SystemExit(f"missing file: {rel(path)}")
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def rel(path):
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40] or "short"


# ---------- library ----------
KINDS = {"cast": "character.json", "locations": "location.json", "props": "prop.json"}


def entries(kind):
    return {p.parent.name: read_json(p) for p in sorted((LIBRARY / kind).glob(f"*/{KINDS[kind]}"))}


def entry(kind, eid):
    return read_json(LIBRARY / kind / eid / KINDS[kind])


def styles():
    return {p.stem: read_json(p) for p in sorted((LIBRARY / "styles").glob("*.json"))}


def style(sid):
    return read_json(LIBRARY / "styles" / f"{sid}.json")


def resolve_ref(short, ref):
    """'cast:mia' | 'location:diner' | 'prop:lantern' | 'still:03' | 'file:path' -> (repo-relative path, entry or None)."""
    kind, _, key = ref.partition(":")
    if kind == "still":
        return rel(short.dir / "stills" / f"{key}.png"), None
    if kind == "file":
        return key, None
    folder = {"cast": "cast", "location": "locations", "prop": "props"}.get(kind)
    if not folder:
        raise SystemExit(f"unknown reference {ref!r}; use cast:/location:/prop:/still:/file:")
    data = entry(folder, key)
    return data["image"], data


# ---------- shorts ----------
class Short:
    def __init__(self, sid):
        matches = [p for p in SHORTS.glob("*") if p.is_dir() and (p.name == sid or p.name.startswith(sid + "-"))]
        if len(matches) != 1:
            raise SystemExit(f"no unique short {sid!r}; have: {[p.name for p in SHORTS.glob('*') if p.is_dir()]}")
        self.dir = matches[0]
        self.id = self.dir.name

    def meta(self):
        return read_json(self.dir / "short.json")

    def save_meta(self, meta):
        write_json(self.dir / "short.json", meta)

    def shot_ids(self):
        return sorted(p.stem for p in (self.dir / "shots").glob("*.json"))

    def shot(self, n):
        return read_json(self.dir / "shots" / f"{n}.json")

    def save_shot(self, shot):
        write_json(self.dir / "shots" / f"{shot['n']}.json", shot)

    def shots(self):
        return [self.shot(n) for n in self.shot_ids()]

    def set_stage(self, stage, status, note=None):
        if stage not in STAGES or status not in STATUSES:
            raise SystemExit(f"stage one of {STAGES}; status one of {STATUSES}")
        meta = self.meta()
        meta["stages"][stage] = status
        if note:
            meta.setdefault("log", []).append(f"{stage}: {status} — {note}")
        self.save_meta(meta)

    def next_stage(self):
        stages = self.meta()["stages"]
        for s in STAGES:
            if stages.get(s) not in ("done", "approved", "skipped"):
                return s, stages.get(s, "todo")
        return None, "done"


def all_shorts():
    return sorted(p.parent.name for p in SHORTS.glob("*/short.json"))
