---
name: short-form-story
description: How to conceive and structure original 9:16 AI shorts that perform — formats (single-take moment, multi-shot scene, series template, ad, restyle/multiverse), hook rules, beat timing, dialogue density for native audio, comedy and emotion devices, and the short.json brief schema. Load when pitching or writing a short.
---
# Writing a short

## 1. Pick a format
| Format | Shape | Typical length | Notes |
|---|---|---|---|
| **Moment** | one continuous take | 6–15 s | Strongest when one physical event does everything: the reveal, the fall, the transformation. |
| **Scene** | 3–6 shots | 20–45 s | Shot/reverse dialogue, a chase, a mini-story. One location, maybe two. |
| **Series template** | a fixed structure reused with new cast or setting | 15–40 s | Build one strong template, then vary a single element per episode. Cheap, because the board barely changes. |
| **Ad** | product hero, problem → twist → product payoff | 15–30 s | Only for the user's own brand or product. |
| **Restyle / multiverse** | the same camera path or story in 3–4 styles back to back | 15–30 s | Generate once, then rerun with a different style recipe (and the first clip as a `motion` reference). |
| **Creator-as-star** | the user (from selfies) inside an impossible situation | 10–30 s | A signature format. Needs an approved `cast` entry from the user's selfies. |

## 2. Hook (the first 1.5 s)
- Start **mid-action**: no establishing shot, no slow reveal.
- One of these:
  - an impossible image
  - an unexpected sound
  - a direct line of dialogue
  - a physical gag already in motion
- The hook must be readable with the sound off.

## 3. Beats
- **Twist or payoff first:** decide the last shot before the first.
- Give every shot one action and one change. End on a **reaction**, not an explanation.
- **Comedy devices:**
  - deadpan around one wild reaction
  - the planned dead beat ("…and nothing happens"), then escalation
  - setup and payoff across shots
  - a callback
  - a cut-off line
  - the absurd played completely straight
- **Emotion devices:**
  - one object motif carried across shots
  - restraint ("the restraint is what lands")
  - silence as a beat
  - emotion shown in the body, never stated

## 4. Dialogue for native audio (Seedance speaks it)
- ≤ 3 words per second, a 0.5 s breath between speakers, and ≤ 2 speakers per shot.
- Short, specific lines. CAPS on the one stressed word; an ellipsis only for a deliberate hang.
- Give each speaking cast member a `voice.brief` in the library: age, timbre, pace, attitude, and what it is NOT.
- Rhythm runs on silence. A line that lands is followed by at least 1 s of reaction.

## 5. Brief schema (`shorts/<id>/short.json`)
```json
{"title": "Booth Seven", "logline": "...", "hook": "a coffee machine dies with a human sigh",
 "style": "cinematic-photoreal", "target_seconds": 24, "budget": 600,
 "cast": ["kai"], "locations": ["night-diner"], "props": [],
 "design_notes": {"night-diner": "if new: what it must look like"},
 "beats": [{"shot": "01", "seconds": 7, "what": "...",
            "dialogue": [{"speaker": "kai", "line": "Best date I've had ALL year.", "delivery": "deadpan"}]}]}
```

## 6. Self-check
- [ ] The hook reads with the sound off within 1.5 s.
- [ ] Every shot has one action and one change; the last shot pays off.
- [ ] The dialogue fits its windows (lint warns above 3 words per second).
- [ ] Everything is original, and the style recipe exists in the library.
