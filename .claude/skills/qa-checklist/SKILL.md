---
name: qa-checklist
description: Pass/fail rubric for rendered takes — critical vs minor visual defects, native-audio checks against the Whisper transcript, when to request a mouth repair instead of a re-render, how to write corrections, lessons, and the whole-short continuity pass. Load for any QA work.
---
# QA rubric

## Inputs (made by `python -m studio qa <short>`)
- `qa/NN_<take>_sheet.jpg`: 8 evenly spaced frames, read left→right, then top→bottom.
- `qa/NN_<take>_lineK.jpg`: a frame during dialogue line K. The speaker's mouth should be open or shaped; the listeners' mouths at rest.
- `heard:`: the Whisper transcript with timestamps, when `[qa] whisper_python` exists. Compare it with `tech.json → script`.
- `tech.json`: duration, aspect, and whether planned dialogue came out silent.

## Critical: any one fails the take
| Code | Check | Fails when |
|---|---|---|
| V1 | Identity | the face or body drifts from the cast sheet: beautified, aged, a different person |
| V2 | Wardrobe and props | a garment or prop is added, missing or recoloured; a count lock is broken |
| V3 | Blocking | sides swap; a prop changes hands; an extra person appears; someone stands or leaves against the blocking |
| V4 | Anatomy | melting or extra fingers or limbs for more than a frame or two; a broken face |
| V5 | Style | it drifts off-recipe: photoreal pixels in a drawn style, CG gloss in a handmade one, or the style changes mid-shot |
| V6 | Camera | an unrequested cut, zoom or move; a multi-shot with cuts at the wrong times |
| V7 | Physics | floating, sliding, objects passing through each other |
| A1 | Words | missing, extra or changed words against the script, or the wrong language |
| A2 | Speaker | the wrong mouth moves, or a voice comes from a closed mouth. If this is the only failure → `LIPSYNC-REPAIR`. |
| A3 | Music | music when the shot says NO MUSIC; a voice over the top of the Foley |
| T1 | Tech | duration off by more than 0.4 s, or the wrong aspect |

## Minor: note them, don't fail for them
- softness in a 480p draft
- a slightly early or late gesture (< 0.5 s)
- small ambience differences
- weaker acting that still reads as the **right** emotion

## Verdicts
- Pass: `python -m studio verdict <short> NN pass --note "on-model, words exact, payoff lands"`
- Fail: `python -m studio verdict <short> NN fail --note "V3: cup jumps to left hand at ~4s" --correction "Kai holds the cup ONLY in his right hand for the whole take; if it changes hands, the generation is wrong."`
- Mouth only: `python -m studio verdict <short> NN fail --note "LIPSYNC-REPAIR: A2 mouth lags the line by ~0.5s"`

When there are two defects, fail on the more severe one and mention the other in the note.

## Lessons
A failed verdict with a correction appends to `library/lessons.md` automatically. When the same defect hits 2+ shots or 2 shorts, say so: the showrunner proposes promoting the fix into the style recipe or the cast file (with the user's approval).

## Continuity pass (whole short, before the edit)
Read the selected sheets in order. Check:
- screen sides, prop hands, eyelines
- light direction per location
- wardrobe and count stability
- cut points: the last frame of one shot against the first of the next

Report each problem as `NN→NN: issue`.

## Field lessons (2026-11)
- **Contact sheet first:** `ffmpeg -i take.mp4 -vf "fps=2,scale=480:-1,tile=5x2" sheet.jpg`, then judge at phone size as well as full size.
- **The last frame against the end still:** when a shot must land on a known frame (a print, a title), compare them side by side.
- **Close crops for hands, mouths and props:** AI hands manipulating objects are the most common hard fail; flag them before the user sees them.
- **"Looks AI" is a valid fail.** If the user says it looks fake, don't re-roll the same design. Propose a different shot design (camera reveal, salvage cut, reverse playback; see `trailer-edit`).
- **Ending dissolves:** subjects can melt into dust or fog late in a take. Mark the last clean frame as a trim, not a fail.
- **AI-look tells (from `film-craft` §6):** stacked atmospherics (rain, stars, moon and glow together), a dead-straight centred location frame, micro-clutter, and too-perfect surfaces. Each one is a minor fail with a CORRECTION ("one hero element only", "camera offset 20° left").
