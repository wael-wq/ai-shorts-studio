"""Build a Seedance prompt + request from a shot JSON, in the cinedance block order.

Deterministic: the same shot JSON + library always gives the same prompt. Agents improve the shot JSON
(the inputs), never the generated text, so every fix survives a rebuild.
Method: docs/method/cinedance-method.md §6 (block order), §5 (reference roles), §10 (dialogue).
"""
from .core import ROOT, config, read_json, rel, resolve_ref, style, write_json

MAX_CHARS = 9000  # soft warning; set "compact": true on the shot if the model rejects the length

# What each reference role takes, and what it must not take.
ROLE_TEXT = {
    "start_frame": "the video begins exactly on this frame and animates from it; nothing in it re-renders, re-lights or changes style.",
    "end_frame": "the shot comes to rest exactly on this frame.",
    "identity": "take ONLY this person's face, body and clothes. Take nothing else: not the sheet layout, its backdrop, its studio light, its pose, its scale.",
    "face": "take ONLY the facial features. Nothing else.",
    "location": "take ONLY the place: architecture, furniture, materials, fixed objects. Not its emptiness, not its camera angle, not its light if the shot says otherwise. Shown empty; must not be generated empty.",
    "prop": "take ONLY this object's design, materials and proportions. Not its framing or backdrop.",
    "composition": "take ONLY camera position, lens and framing. Not the people, clothes, light or style.",
    "style": "take ONLY the render style, palette and finish. Not its content.",
    "silhouette": "take ONLY the outline. Discard everything else.",
    "motion": "take ONLY the camera path and the movement timing. Everything you see in it is replaced.",
}
SEEDANCE_ROLE = {"start_frame": "start_image", "end_frame": "end_image", "motion": "video_references"}

DEFAULT_NEGATIVE = {
    "camera": "unrequested cuts, zoom, whip pans, reframing, drone moves",
    "identity": "changed face, generic face, idealised symmetry, age drift, outfit changes, look-alike extras",
    "anatomy": "extra fingers, fused or melting hands, extra limbs, warped faces",
    "physics": "floating, sliding feet, weightless objects, rubbery motion",
    "audio": "music unless the shot asks for it, extra or improvised lines, subtitles",
    "text": "captions, watermarks, logos, unreadable gibberish text",
}


def _sec(title, body):
    body = (body or "").strip()
    return f"{title}\n{body}" if body else ""


def _char_block(data):
    look = data.get("look", {})
    parts = [f"{data['name']}: {look.get('body', '')}"]
    if look.get("face_lock"):
        parts.append(f"FACE: {look['face_lock']}")
    if look.get("face_bans"):
        parts.append(f"FACE BANS: {look['face_bans']}")
    if look.get("wardrobe"):
        parts.append("WARDROBE (nothing added): " + "; ".join(look["wardrobe"]) + ".")
    if data.get("size"):
        parts.append(f"SIZE: {data['size']}")
    return "\n".join(p for p in parts if p.strip())


def media_plan(short, shot):
    plan, used = [], []
    for r in shot.get("references", []):
        path, data = resolve_ref(short, r["ref"])
        role = r["role"]
        if not (ROOT / path).exists():
            raise SystemExit(f"shot {shot['n']}: reference {r['ref']} has no image yet ({path}); run the design/stills stage")
        plan.append({"role": SEEDANCE_ROLE.get(role, "image_references"), "file": path, "ref": r["ref"],
                     "kind": role, "note": r.get("note", "")})
        if data and r["ref"].startswith("cast:"):
            used.append(data)
    return plan, used


def build(short, n):
    meta, shot = short.meta(), short.shot(n)
    st = style(meta["style"])
    cfg = config()
    plan, cast = media_plan(short, shot)
    for cid in shot.get("cast", []):  # cast present but not passed as an image
        data = read_json(ROOT / "library" / "cast" / cid / "character.json")
        if data not in cast:
            cast.append(data)
    D = shot["duration"]
    version = shot.get("version", 1)
    music = shot.get("music", st.get("music", False))

    refs, img_i, vid_i = [], 0, 0
    for p in plan:
        if p["role"] == "video_references":
            vid_i += 1
            label = f"VIDEO {vid_i}"
        else:
            img_i += 1
            label = f"IMAGE {img_i}"
        refs.append(f"{label} ({p['ref']}, {p['kind']}): {ROLE_TEXT[p['kind']]}" + (f" {p['note']}" if p["note"] else ""))
    if plan:
        refs.append("Everything is lit only by the scene's own light. No light, backdrop or layout carries over from any reference.")

    hard = shot.get("corrections", []) + shot.get("hard_requirements", [])
    dlg = shot.get("dialogue", [])
    dialogue = ""
    if dlg:
        names = {c["id"]: c["name"] for c in cast}
        rows = [f"{d['t']:.1f}s — {names.get(d['speaker'], d['speaker']).upper()} ({d.get('delivery', 'natural')}): "
                f"\"{d['line']}\"" for d in dlg]
        voices = {}
        for c in cast:
            if c.get("voice"):
                voices[c["name"]] = c["voice"]
        rows.append(
            f"Only these lines are spoken, exactly as written, each once, by its own speaker, in {cfg['studio']['language']}. "
            "No ad-libs, no extra words. Each speaker starts within half a second of their time. Lips move only while "
            "that person speaks; listeners' lips stay at rest. The mouth forms every syllable; no voice from a closed mouth. "
            "At least half a second of silence around each line; ambience dips under the voices.")
        for name, v in voices.items():
            rows.append(f"VOICE — {name}: {v.get('brief', '').rstrip('.')}." + (f" Not {v['not']}." if v.get("not") else ""))
        dialogue = "\n".join(rows)
    elif shot.get("silent_characters", True):
        dialogue = "Nobody speaks in this shot. Mouths stay closed or at rest."

    beats = "\n".join(f"{b['t0']:.1f}–{b['t1']:.1f}s  {b['do']}" for b in shot.get("action_timing", []))
    ac = shot.get("acting", {})
    acting = "\n".join(f"{k.upper()}: {ac[k]}" for k in ("direction", "motive", "goal", "obstacle", "tactic") if ac.get(k))
    if ac.get("play_not") and ac.get("play"):
        acting += f"\nDo not play {ac['play_not']} — play {ac['play']}."
    if ac.get("notes"):
        acting += f"\n{ac['notes']}"
    if acting:
        acting += "\nGaze engaged, never glassy; natural blink cadence. Emotion is shown physically, never stated."
    op = shot.get("optics", {})
    optics = ""
    if op:
        optics = (f"{op.get('fov', 47)}° diagonal field of view, {op.get('character', 'normal lens, natural proportions')}, "
                  f"{op.get('distance', '')} from the subject. Framing through lens reach, not proximity; no part of "
                  "this shot becomes a different lens.").replace(",  from", " from")
    light = shot.get("lighting", {})
    lighting = "\n".join(f"{k.upper()}: {v}" for k, v in light.items() if k != "rules")
    if light.get("rules"):
        lighting += f"\n{light['rules']}"
    audio = "Exactly this and only this, in order: " + "; ".join(shot.get("audio", [])) + "." if shot.get("audio") else ""
    audio += "" if music else " NO MUSIC — real recorded sound only."
    neg = {**DEFAULT_NEGATIVE, **st.get("negative", {}), **shot.get("negative", {})}
    locks = shot.get("locks", [])

    parts = [
        f"V{version} — {D} SECONDS. {shot.get('format_mode', 'ONE CONTINUOUS SHOT, NO CUTS').upper()}. "
        f"{meta.get('aspect', cfg['studio']['aspect'])} vertical, edge to edge.{'' if music else ' NO MUSIC.'}\n{st['look']}",
        _sec("=== HARD REQUIREMENTS — READ FIRST ===", "\n".join(f"{i}. {h}" for i, h in enumerate(hard, 1))),
        _sec("SCENE CONTEXT", shot.get("scene_context")),
        _sec("ACTIVE REFERENCES", "\n".join(refs)),
        _sec("CHARACTERS", "\n\n".join(_char_block(c) for c in cast)),
        _sec("LOCATION MAP", shot.get("location_map")),
        _sec("FIRST FRAME AND SPATIAL BLOCKING", "\n".join(x for x in (shot.get("first_frame"), shot.get("blocking")) if x)),
        _sec("FORMAT MODE", shot.get("format_detail", "Single continuous take, real-time motion.")),
        _sec("OPTICS", optics),
        _sec("CAMERA", shot.get("camera")),
        _sec("ACTION TIMING", beats),
        _sec("ACTING TASK", acting),
        _sec("DIALOGUE", dialogue),
        _sec("PHYSICS", shot.get("physics")),
        _sec("LIGHTING", lighting),
        _sec("STYLE — MEDIUM AND MOTION", "\n".join(x for x in (st.get("medium"), st.get("motion"), st.get("palette")) if x)),
        _sec("AUDIO", audio),
        _sec("POSITIVE LOCKS", " · ".join([f"{D}s", meta.get("aspect", cfg["studio"]["aspect"])] + locks)),
        _sec("NEGATIVE", " · ".join(f"{k.capitalize()}: {v}" for k, v in neg.items()) + (f" · Style: {st['not']}" if st.get("not") else "")),
    ]
    if shot.get("compact"):
        parts = [p for p in parts if not p.startswith(("FORMAT MODE", "PHYSICS", "STYLE — MEDIUM"))]
    text = "\n\n".join(p for p in parts if p)

    out = short.dir / "prompts"
    out.mkdir(exist_ok=True)
    pf = out / f"{n}.v{version}.txt"
    pf.write_text(text, encoding="utf-8")
    rc = cfg["render"]
    params = {"mode": "omni_reference" if plan else "t2v", "duration": D,
              "aspect_ratio": meta.get("aspect", cfg["studio"]["aspect"]), "generate_audio": rc["generate_audio"]}
    params.update({"draft": True} if rc["draft_first"] else {"resolution": rc["final_resolution"]})
    request = {"shot": n, "version": version, "model": shot.get("model", rc["video_model"]), "params": params,
               "use_unlim": bool(cfg["budget"].get("use_unlim")),
               "medias": [{"role": p["role"], "file": p["file"]} for p in plan], "prompt_file": rel(pf), "chars": len(text)}
    write_json(out / f"{n}.request.json", request)
    warn = f"  WARNING: {len(text)} chars > {MAX_CHARS}" if len(text) > MAX_CHARS else ""
    print(f"{n} v{version}: {len(text)} chars, {D}s, {len(plan)} media, mode {params['mode']} -> {rel(pf)}{warn}")
    return request
