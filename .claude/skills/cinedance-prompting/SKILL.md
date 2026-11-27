---
name: cinedance-prompting
description: The studio's video-prompt method (reverse-engineered from the cinedance block style) — the shot JSON schema, how each block is written, optics and camera language, timed acting, native-audio dialogue rules, light and physics, locks and grouped negatives, the review checklist and CORRECTION writing. Load for boarding, prompting and fixing shots.
---
# Cinedance prompting

Full background: `docs/method/cinedance-method.md`. Its §6 (block anatomy), §7 (camera), §8 (light), §9 (acting), §10 (dialogue), §12 (continuity), §13 (physics) and §16 (negatives) are what this skill condenses.

## 1. Principles
- **Everything is literal and timed.** Every beat gets a time, every object a place, every light a source.
- **Reference hygiene:** each input gets a role: "take ONLY X, nothing else". The builder writes this from `references[].role`.
- **The critical fact three times:** in `hard_requirements`, in the body, and in `locks`.
- **Every "do" has a "never":** close the loophole you expect the model to find.
- **Show, don't name:** physical tells instead of emotion words.

## 2. Shot schema (`shorts/<id>/shots/NN.json`)
```json
{"n": "01", "duration": 8,                                   // whole seconds, 4–30
 "format_mode": "ONE CONTINUOUS SHOT, NO CUTS",              // or "CONTROLLED MULTI-SHOT: 3 SHOTS, HARD CUTS AT 2.8s AND 5.6s"
 "format_detail": "Single continuous take, real-time motion.",
 "cast": ["kai"],                                            // on screen but not passed as images (optional)
 "references": [{"ref": "still:01", "role": "start_frame"},
                {"ref": "cast:kai", "role": "identity"},
                {"ref": "location:night-diner", "role": "location"}],
 "scene_context": "2–4 plain sentences: the whole shot and its turn.",
 "location_map": "camera position + height; foreground / mid / background; where off-screen things are",
 "first_frame": "what is already true on frame one; already mid-action; no establishing beat",
 "blocking": "who is where, facing which way, which hand holds what; what never changes",
 "optics": {"fov": 47, "character": "normal lens, natural proportions", "distance": "2 m"},
 "camera": "exactly one move or none, described mechanically; how the operator behaves",
 "action_timing": [{"t0": 0.0, "t1": 1.2, "do": "…"}],
 "acting": {"direction": "shared, unspoken", "motive": "", "goal": "", "obstacle": "", "tactic": "what the EYES do",
            "play_not": "the obvious wrong reading", "play": "the specific right one", "notes": ""},
 "dialogue": [{"t": 2.4, "speaker": "kai", "delivery": "deadpan", "line": "Best date I've had ALL year."}],
 "silent_characters": true,                                  // with no dialogue: "nobody speaks"
 "physics": "weight, contact, delay of hair/cloth, wind relative to camera, real numbers",
 "lighting": {"key": "source, position, quality, colour", "shadow": "where the terminator runs; no fill",
              "rim": "weaker secondary", "rules": "only the place's own light"},
 "audio": ["ordered foley/ambience with times", "her line at 2.4s"],
 "music": false,
 "locks": ["exactly one cup", "Kai stays frame-left"],
 "hard_requirements": ["the 2–5 things this model gets wrong here, most important first"],
 "negative": {"props": "a second cup"},                      // extra negative groups (optional)
 "trim": [0.3, 7.6],                                         // edit in/out (optional)
 "compact": false}
```
The CLI writes `version`, `corrections` and `render`; leave them alone.

## 3. How to write each block
- **Optics** (diagonal field of view):

  | FOV | Lens | Feel |
  |---|---|---|
  | 18° | telephoto | compression, the background dissolves |
  | 29° | portrait | |
  | 47° | normal | human eye, zero distortion |
  | 64° | wide | |
  | 84° | wide | rectilinear, no fisheye |
  | 94° | ultra-wide | |

  Choose by emotion: tele for grief, wide-and-close for intimacy, low-wide for triumph. Write "framing through lens reach, not proximity".
- **Camera:** one move, described mechanically. A dolly zoom is "travels forward while zooming out at the matching rate; the subject stays the same size". The operator is a person: breathes, corrects late. Locked off for absence. "Only she shakes; the camera doesn't."
- **Action timing:** slices of 0.2–2 s, one beat each. The first 0.3 s settles the start frame; the last 0.5 s is a hold.
- **Acting:** the eyes lead, the head follows, the hands come last. Use the 3-step reaction: flick → lock → the penny drops. Tears: lower lid fills → glassy → the tear holds → one tear breaks. Laughs are physiology: breath in, head drops, shoulders jump, a closed-mouth grin, one breath out through the nose. The elderly react big in a stiff, light body. For competence: "moves like someone who does this daily: economical, slightly bored".
- **Dialogue (native audio):**
  - 3 words per second at most; the speaker starts within 0.5 s of `t`; ≥ 0.5 s between speakers
  - delivery in a few words; CAPS on the stressed word
  - names spelled by sound in `hard_requirements` if they matter
  - The builder adds the spoken-line clause and each speaker's voice brief.
- **Light:** KEY / SHADOW / RIM. Count the sources ("exactly one source"). "The flame lives" (irregular flicker, never a loop). Expose for the shadow side when the mood wants it. One saturated accent.
- **Physics:** mass, contact shadows, delay, effort ("two separate pushes, not one smooth slide"), real speeds and distances, sound delayed by distance. Hide transformations inside a clap or flash. Show invisible forces through what they move.
- **Audio:** an ordered Foley list with times. "NO MUSIC" by default. Silence as a beat: "everything stops; one cricket chirps twice".
- **Locks:** counts ("exactly N"), screen sides, prop hands, uniqueness ("the only one in olive").

## 4. Multi-shot in one generation
- Set `format_mode` to "CONTROLLED MULTI-SHOT: N SHOTS, HARD CUTS AT …".
- Give each sub-shot its own lines in `action_timing`, starting with "SHOT 2 (1.8–4.0s): …".
- State what each cut is (same moment / time skip) and that "no cut changes what anyone is looking at".
- Pass stills as `composition` references for the camera only.

## 5. Review checklist (prompt-engineer)
- [ ] No two blocks contradict each other (hands, sides, light direction, times).
- [ ] Every beat has a time inside 0–duration; the dialogue isn't cramped.
- [ ] Acting is physical; `play_not` / `play` is present on key shots.
- [ ] Every light has a source; every reference has a role.
- [ ] Locks and hard requirements cover the likely failures. Relevant lessons are included.

## 6. CORRECTION rules
Shape: **[what must be true] + [when or where] + [the wrong outcome named as wrong].**
- "Kai holds the cup ONLY in his right hand for the whole take; if it changes hands, the generation is wrong."
- "Only the scripted line is spoken, once; any extra word is a hard failure."

`studio verdict … fail --correction` versions the shot and puts the correction first in the next build. Use one correction per failure, and no generic quality words.
