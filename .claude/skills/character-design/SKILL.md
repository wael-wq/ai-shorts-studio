---
name: character-design
description: Designing library assets and scene stills on Higgsfield — character sheets from the user's selfies or from text (headless 4-panel layout, FACE LOCK, FACE BANS), animals with size locks, empty location plates, prop sheets, still-first scene stills, and the acceptance rubric. Load for the design and stills stages.
---
# Character, location and still design

## 0. Order (each step uses the approved output of the one before)
1. Location plates.
2. Character sheets.
3. Faces (optional; for close-up-heavy cast).
4. Prop sheets (hero props only, derived from the finished character sheet).
5. Per short: scene stills.

Every image is in the short's **style recipe** (`sheet_style` for sheets).

## A. Character sheet → `library/cast/<id>/sheet.png` (16:9)
**References:**
- From selfies: one per photo, each with its role ("frontal photo = likeness, wins every conflict; profile photo = profile geometry only; haircut photo = shape, not colour").
- From text: none. A later sheet in the same short takes the first approved sheet as a style-only reference.

**Prompt skeleton:**
```
Character reference sheet, one wide 16:9 image, EXACTLY FOUR PANELS in one row on one flat plain mid-grey
background, soft even light identical in every panel, in <style.sheet_style>. THE SAME PERSON IN EVERY PANEL.
<reference roles, one line each: "image 1 — likeness: take ONLY the face; not its light, background or framing">
BODY: <height cm, build, proportions, posture>. FACE LOCK: <feature by feature>. FACE BANS: <keep asymmetry …>.
WARDROBE — identical in every panel, nothing added: <one garment per line, colour + material + fit>.
The only colours on them are <palette>.
PANEL 1 — FULL BODY FRONT, framed from the base of the neck to the feet; the head is entirely outside the frame.
PANEL 2 — FULL BODY BACK, same crop; the back of each garment is one plain unbroken surface.
PANEL 3 — FACE CLOSE-UP, head and shoulders, front, neutral expression, mouth closed.
PANEL 4 — STRICT 90° PROFILE, same scale as panel 3.
NEGATIVE: a fifth panel, a head in panels 1–2, different faces between panels, changed clothes, text, labels,
borders, gradient background, props.
```
- **Why headless body panels:** the face then exists in only two panels, so the faces can't blend.
- **Animals:** real anatomy, "not anthropomorphic", their own species' mouth if they talk, and a size lock in cm plus a relative anchor.
- **Expression inset (optional 5th area):** the signature expression, so shots can call it by name.

## B. Location plate → `library/locations/<id>/plate.png` (9:16)
```
Location plate: <name>, <time of day>. EMPTY — no people, figures, mannequins or reflections of anyone.
Camera <height>, <FOV>° diagonal, distortion off. FRAME LEFT/CENTRE/RIGHT and FOREGROUND/MID/BACKGROUND: <map>.
Counts: <counts>. Light state: <sources and colour temperature>. In <style.look>.
Before anything else this frame reads as: <one sentence>.
```
- **Plate edits:** "EDIT image 1 — ONE CHANGE ONLY: … Keep this exact frame." Use them for reverse angles and removals.

## C. Prop sheet → `library/props/<id>/sheet.png`
Four views on grey, the size stated against a body part, materials, no logos, matched to the character sheet's finish.

## D. Scene still → `shorts/<id>/stills/NN.png` (9:16)
- **References,** in order: identity sheets → location plate → props → (optional) a previous still for continuity.
- **Prompt:** the shot's first frame as a single image:
  - `first_frame` + `blocking` + `location_map`
  - optics: "<FOV>° at <distance>"
  - lighting: KEY / SHADOW / RIM
  - "lit only by the place"
  - the recipe's `look` + `medium`
  - "Mouths closed" (unless the frame is mid-word)
- **Two-character stills:** "A sits LEFT facing right, B sits RIGHT facing left; they never swap". State which hand holds what.

## E. Acceptance rubric (every candidate)
| Check | Fails when |
|---|---|
| Identity | features differ from the FACE LOCK; beautified; age drift; asymmetry lost |
| Wardrobe and palette | a garment is added, missing or recoloured |
| Count and blocking | wrong number of people or props; sides swapped; the wrong hand |
| Anatomy | malformed hands or extra fingers visible |
| Light | sources contradict the location; studio light on a scene still |
| Style | off-recipe: photoreal in a drawn style, CG gloss in a handmade style |
| Format | wrong aspect ratio; text or watermark present |

Pick the best candidate. Regenerate once with a one-line correction. Then report.

## Privacy
Selfies stay in `library/cast/<id>/selfies/` (git-ignored). Upload them only as Higgsfield references for that user's own character. Never use photos of anyone who hasn't agreed.

## Field lessons (2026-11)
- **The user as lead:** a trained Higgsfield **Soul** (soul_cinematic + soul_id) gives the best likeness. Photos must be taken at 1.5-2 m with a longer lens, varied angles and light; arm's-length selfies widen the face. Soul accepts ONE image reference and renders one identity, so it puts the lead's face on every person in frame.
- **Soul 4-panel sheets drift** (garments change colour, length and details between panels). Accept a strong front master and lock wardrobe in each still's prompt, rather than paying for many sheet retries.
- **A user-supplied costume or design sheet beats generation:** crop clean panels (no header text) into `ref/front|side|back|face.png`, mark the asset approved, and pass the panels as multi-references to nano_banana_pro for every still.
- Edits on an approved image (remove a blemish, slim a face, fix a hem) go through image-to-image on that image, never a fresh generation.
- Original designs only: take a genre's general silhouette, layering and palette, never a specific film's costume.
