---
name: library
description: The studio's reusable canon — cast (incl. the user from selfies), locations, props, style recipes, lessons — with the exact JSON schemas and how shots reference them. Load whenever reading, creating or referencing library assets.
---
# The library (`library/`)

| Path | What | Approved image field |
|---|---|---|
| `library/cast/<id>/character.json` | people, animals, creatures | `image` (the 4-panel sheet), optional `face` |
| `library/cast/<id>/selfies/` | the user's own photos (private, git-ignored) | — |
| `library/locations/<id>/location.json` | rooms and places | `image` (the empty plate) |
| `library/props/<id>/prop.json` | hero objects | `image` (the prop sheet) |
| `library/styles/<id>.json` | style recipes (look, medium, motion, palette, not, negatives) | — |
| `library/lessons.md` | what failed and the correction that fixed it | — |
| `library/higgsfield_media.json` | upload cache (managed by the CLI) | — |

`python -m studio library` lists everything, showing whether its image exists.

## Schemas
```json
// library/cast/<id>/character.json
{"id": "kai", "name": "Kai", "kind": "person",           // person | animal | creature | object
 "source": "selfies",                                     // selfies | text
 "selfie_roles": {"front.jpg": "likeness (wins every conflict)", "profile.jpg": "profile geometry only"},
 "role": "the deadpan lead", "personality": ["dry", "unflappable"],
 "look": {"body": "31, 178 cm, lean, relaxed posture",
          "face_lock": "feature by feature: face shape, brows, eyes, nose, mouth, ears, skin marks, expression at rest",
          "face_bans": "no beautifying, keep the asymmetry (left brow higher), no age drift",
          "wardrobe": ["OLIVE CHORE JACKET, worn at the cuffs", "WHITE TEE", "BLACK JEANS"],
          "palette": ["olive", "white", "black"]},
 "size": "for animals and creatures: cm and a relative anchor (head at her knee)",
 "voice": {"brief": "early-30s, low, dry, unhurried, slight smile in it", "not": "a narrator, assistant or TTS voice"},
 "image": "library/cast/kai/sheet.png", "face": "library/cast/kai/face.png",
 "status": "candidate"}                                    // candidate | approved

// library/locations/<id>/location.json
{"id": "night-diner", "name": "Night diner",
 "map": "camera wall → booths left, counter right, window street behind; foreground/mid/background",
 "counts": "exactly 4 booths, 1 jukebox", "light": "pendant tungsten over each booth, cold street neon through the window",
 "image": "library/locations/night-diner/plate.png", "status": "candidate"}

// library/props/<id>/prop.json
{"id": "brass-lantern", "name": "Brass lantern", "what": "materials and design", "size": "as tall as her forearm",
 "rules": "only ever in her left hand", "image": "library/props/brass-lantern/sheet.png", "status": "candidate"}
```

## Referencing from shots
In `shots/NN.json → references`, use `{"ref": "<kind>:<id>", "role": "<role>"}`.
- **Kinds:**
  - `cast:<id>`, `location:<id>`, `prop:<id>`
  - `still:NN`: this short's `stills/NN.png`
  - `file:<repo path>`
- **Roles:** `start_frame`, `end_frame`, `identity`, `face`, `location`, `prop`, `composition`, `style`, `silhouette`, `motion` (motion is a video reference).

The prompt builder writes the matching "take ONLY …" text for each role.

## Rules
- Only `approved` assets go into renders. Candidates wait for the user.
- Reuse first: a short that uses only approved assets skips the design stage.
- Never put real people other than the user (or cast who have consented) into the library. No celebrities. No characters belonging to other creators.
