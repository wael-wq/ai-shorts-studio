"""Hand-off mode: Higgsfield unlimited generations are not available from Claude Code, only from Claude chat /
Cowork. So agents queue generation jobs here, the user pastes one message into Claude chat, and the results are
pulled back from the account's generation history (read-only from Claude Code) and filed.

Flow
  1. agent uploads references (media_upload works from Claude Code) and caches ids: studio uploads-save
  2. agent queues each job:        studio handoff add '<json spec>'
  3. showrunner writes the paste:  studio handoff write      -> handoff/PASTE.txt (+ HANDOFF.md)
  4. user pastes PASTE.txt into Claude chat (Higgsfield connector), waits for results, says "done"
  5. showrunner/agent reads history (show_generations) and files each result:
                                   studio handoff done <job> --gen <generation id> --url <rawUrl> [--url ...]
  6. images land as candidates; videos are registered as takes automatically.

Job spec (JSON):
  {"id": "001-cave-plate", "type": "image" | "video", "model": "nano_banana_pro",
   "params": {"aspect_ratio": "9:16", "resolution": "2k", "count": 2},
   "prompt": "..." | "prompt_file": "shorts/.../prompts/01.v1.txt",
   "medias": [{"role": "image_references", "file": "library/cast/x/sheet.png"}],
   "save": {"dir": "library/locations/frost-hoard-cave/candidates", "base": "plate"}      # images
        |  {"short": "001-warm-spot", "shot": "01", "kind": "draft"},                      # videos -> takes
   "note": "what this is, one line"}
"""
import datetime
import json
import urllib.request
from pathlib import Path

from .core import LIBRARY, ROOT, read_json, rel, write_json

DIR = ROOT / "handoff"
QUEUE = DIR / "queue.json"
CACHE = LIBRARY / "higgsfield_media.json"


def _key(path):
    p = ROOT / path
    st = p.stat()
    return f"{rel(p)}|{st.st_size}|{int(st.st_mtime)}"


def _queue():
    return read_json(QUEUE, {"jobs": []})


def _save(q):
    write_json(QUEUE, q)


def add(spec):
    spec = json.loads(spec) if isinstance(spec, str) else spec
    for k in ("id", "type", "model", "save"):
        if k not in spec:
            raise SystemExit(f"job spec needs {k!r}")
    if "prompt_file" in spec:
        spec["prompt"] = (ROOT / spec["prompt_file"]).read_text(encoding="utf-8")
    if not spec.get("prompt"):
        raise SystemExit("job spec needs prompt or prompt_file")
    cache, missing = read_json(CACHE, {}), []
    for m in spec.get("medias", []):
        mid = cache.get(_key(m["file"]))
        if not mid:
            missing.append(m["file"])
        m["value"] = mid
    if missing:
        raise SystemExit("upload these first (media_upload + curl PUT + media_confirm, then studio uploads-save): "
                         + ", ".join(missing))
    q = _queue()
    q["jobs"] = [j for j in q["jobs"] if j["id"] != spec["id"]] + [
        {**spec, "status": "queued", "queued": datetime.datetime.now().isoformat(timespec="seconds")}]
    _save(q)
    print(f"queued {spec['id']} ({spec['type']}, {spec['model']}, {len(spec.get('medias', []))} media)")


def write():
    q = _queue()
    jobs = [j for j in q["jobs"] if j["status"] in ("queued", "handed_off")]
    if not jobs:
        print("nothing queued")
        return
    lines = [
        "Please run these Higgsfield generations for me.",
        "- Use my unlimited generations: pass use_unlim: true on every call. If a job is not covered by unlimited, "
        "skip it and tell me which; do NOT spend credits.",
        "- Use every prompt EXACTLY as written between <<< and >>> (do not rewrite, shorten or translate it).",
        "- Run each job ONCE with the listed params (one call per job; if count is set, pass it, don't repeat the job).",
        "- Reference media are already uploaded to my account: pass each as medias {role, value} exactly as listed. "
        "Do NOT add any other images or references, and do not drop listed ones.",
        "- If the listed model isn't covered by unlimited, use the closest covered model and tell me which you used.",
        "- Use the batch tools for independent jobs, wait for all of them, then show me the results.",
        ""]
    for i, j in enumerate(jobs, 1):
        medias = [{"role": m["role"], "value": m["value"]} for m in j.get("medias", [])]
        lines += [f"JOB {i} — {j['id']}  ({j['type']})", f"model: {j['model']}",
                  f"params: {json.dumps(j.get('params', {}))}"]
        if medias:
            lines.append(f"medias: {json.dumps(medias)}")
        lines += ["prompt:", "<<<", j["prompt"].strip(), ">>>", ""]
        j["status"] = "handed_off"
        j["handed_off"] = datetime.datetime.now().isoformat(timespec="seconds")
    _save(q)
    DIR.mkdir(exist_ok=True)
    (DIR / "PASTE.txt").write_text("\n".join(lines), encoding="utf-8")
    (DIR / "HANDOFF.md").write_text(
        "# Hand-off to Claude chat\n\n"
        "1. Open Claude chat (claude.ai) with the Higgsfield connector on.\n"
        "2. Paste the whole of `handoff/PASTE.txt` as one message. No attachments needed.\n"
        "3. When the results show up, come back to Claude Code and say **done**.\n\n"
        "| # | Job | Type | Model | What |\n|---|---|---|---|---|\n"
        + "".join(f"| {i} | {j['id']} | {j['type']} | {j['model']} | {j.get('note', '')} |\n" for i, j in enumerate(jobs, 1)),
        encoding="utf-8")
    print(f"{len(jobs)} jobs -> {rel(DIR / 'PASTE.txt')} ({len(chr(10).join(lines))} chars). Paste it into Claude chat.")


def listing():
    for j in _queue()["jobs"]:
        if j["status"] != "done":
            sig = " ".join(j["prompt"].split())[:110]
            print(f"{j['id']:28} {j['status']:10} {j['type']:5} {j['model']:16} \"{sig}…\"")


def _download(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "studio/1.0"})
    with urllib.request.urlopen(req, timeout=600) as r:
        dest.write_bytes(r.read())


def done(job_id, gens, urls):
    q = _queue()
    j = next((x for x in q["jobs"] if x["id"] == job_id), None)
    if not j:
        raise SystemExit(f"no job {job_id}")
    s = j["save"]
    files = []
    for i, url in enumerate(urls):
        ext = Path(url.split("?")[0]).suffix or (".mp4" if j["type"] == "video" else ".png")
        if j["type"] == "video":
            dest = ROOT / "shorts" / s["short"] / "renders" / "_dl" / f"{s['shot']}_{(gens + [None] * len(urls))[i] or i}{ext}"
        else:
            dest = ROOT / s["dir"] / f"{s['base']}_{chr(97 + i)}{ext}"
        _download(url, dest)
        files.append(dest)
        print(f"{job_id}: {rel(dest)}")
    if j["type"] == "video":
        from .core import Short
        from .takes import add as add_take
        for i, f in enumerate(files):
            add_take(Short(s["short"]), s["shot"], f, job=(gens[i] if i < len(gens) else None),
                     model=j["model"], kind=s.get("kind", "draft"), note="via Claude chat hand-off (unlimited)")
    j.update(status="done", generations=gens, files=[rel(f) for f in files],
             done=datetime.datetime.now().isoformat(timespec="seconds"))
    _save(q)
