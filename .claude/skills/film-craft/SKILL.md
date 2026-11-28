---
name: film-craft
description: Studio rules for making AI shots read as real film, and for building a recognisable series — name the angle, lens, camera body and lighting setup (never "cinematic"), location-realism rules, the reference-sheet rules, tactile "real is messy" inserts, the recurring-cast series identity, the numbered teaching-reel template, cover cards and on-screen text. Load when pitching, boarding, writing prompts, designing stills, or packaging a reel.
---
# Film craft rules

These rules come from studying creators whose AI reels read as **shot on film**. They're written in our own words. Use the techniques, but never copy another creator's characters, props, title cards or scripts.

## 1. Words that do nothing
"Cinematic", "cinematic lighting", "close-up" and "beautiful" give the model nothing to act on. Every shot names an **angle**, a **lens in mm**, a **camera or film stock**, and a **lighting setup**. If a prompt has an adjective where a spec should be, replace it.

## 2. An angle is a meaning (choose by what the beat says)
| Angle | Reads as |
|---|---|
| Eye level | equals, neutral, honest |
| Low angle | power, threat, a hero moment |
| Top shot (straight down) | being watched, fate, smallness |
| Worm's eye (from the ground) | a giant, awe |
| Dutch (tilted horizon) | something is wrong |
| Over the shoulder | a conversation, a relationship |
| Back shot | leaving, a decision, the unknown ahead |
Write the meaning beside the angle in the shot JSON (`camera.why`), so the board can be checked against the story.

## 3. Lens by focal length
| mm | What it does |
|---|---|
| 24 | wide: everything fits, place and scale |
| 50 | what the eye sees: natural, documentary |
| 85 | portrait: background melts, the face isolates |
| 135 | only the face: intimate, compressed |
| 200+ | from across the field: heavy compression, surveillance, huge backgrounds behind a small figure |
"Close-up" alone gets a generic crop. Say the mm, and the distance if it matters.

## 4. Camera body or stock as a look token
Use these as shorthand for a texture, one per shot, and keep it consistent within a scene:
- **ARRI Alexa-type digital cinema:** natural skin, soft highlight roll-off. The default for faces.
- **High-frame-rate digital (RED-type):** slow motion where every drop and grain is visible. Use it for water, dust, cloth.
- **Low-light digital (Venice-type, high ISO):** a candle or a single practical carries the frame.
- **35 mm anamorphic film:** grain, halation glow, horizontal flares. Use it for nostalgia and romance.
- **65 mm or IMAX:** huge clean detail. Use it for moments bigger than the character.
- **VHS or camcorder:** 4:3, chroma bleed, tracking wobble. Use it for memory, absurd vignettes, found footage.
Name a look, never a brand claim in the published caption.

## 5. Lighting: name the setup
Low key (one hard source, deep shadow) · Rembrandt (a triangle of light on the far cheek: portraits, drama) · under light (from below: dread, horror) · golden hour or backlight (a silhouette with a rim: hope, nostalgia) · neon (cyan and magenta practicals: night, city, cool) · volumetric (haze with visible beams: sacred, sci-fi) · contre-jour (into the sun) · a single practical (a lamp or candle as the only source). One key idea per shot. Mixed setups read as fake.

## 6. Location realism (why places look AI)
- **One hero element.** One moon, OR rain, OR neon; never every atmospheric effect at once. Stacking rain, wet asphalt, stars, a moon and glow is the biggest tell.
- **Don't shoot dead straight.** A perfectly centred, frontal, symmetrical frame of a location looks generated. Offset the camera, angle the walls, let the horizon sit off-centre. (Deliberate symmetry is a style choice for a character on a set, not for a landscape.)
- **No micro-clutter.** Random crumbs, specks and floating debris read as noise. Each object in frame is placed on purpose.
- **Real places are imperfect:** wear, stains, uneven paint, one broken thing. Add one or two, not twenty.
- **Surreal but grounded:** a believable, ordinary place (a parking lot, a gas station, a pool, a field) plus ONE impossible element (a giant planet in the sky, a wall of cloud, a castle on the horizon). The impossible thing is the hook; everything else stays boring and real.

## 7. References and stills
- **One sheet per character:** face plus full body, on a plain grey background, flat light. Many posed sheets confuse identity. (It extends `character-design`.)
- **Fix the image, not the sentence.** When a shot is wrong, regenerate or edit the start still until it's right, rather than adding more words to the video prompt.
- **Say the lens in the still's prompt too,** so the still and the video share optics.

## 8. Real is messy: tactile inserts
- Ask for physical evidence: a cake that's been cut, wax dripping, condensation, a water pour into cut glass, fingerprints, a scuffed shoe.
- Cut to a **2-3 s macro insert** of one tactile detail between wider shots (candles, a glove on a glass, a photo on a table). Inserts sell realism cheaply, and models render them well.

## 9. Series identity (the recurring cast)
- **The same characters in every reel** turn single videos into a show. Give them fixed silhouettes that survive any style or lens (a mask, a costume head, one signature garment) and one or two **signature props** that reappear (a particular chair, a small table, a carafe).
- Faceless or masked leads dodge lip-sync and identity drift entirely, and acting moves into gesture and head tilt.
- Alternate **story reels** (wordless, emotional, about 30 s, 10-12 shots of about 2.5 s, golden hour, a small time card like a year in thin handwriting) with **teaching reels** (below).
- **Cover cards:** one look for the whole grid. A flat saturated background, a 2-3 word title in heavy caps, and the cast as clean studio cutouts. The grid itself becomes the brand.

## 10. The teaching-reel template (40-80 s)
1. **Hook (0-3 s):** the viewer's own frustration as a question in on-screen text ("why do my AI videos still look AI?") over a wide of the cast.
2. **A skit:** one character asks, the other answers bluntly ("because close-up means nothing").
3. **A numbered list:** each item re-shoots the SAME scene and character with only the variable changed (angle, lens, camera, light). It's a controlled comparison, so the lesson is visible.
   - Layout: the technique name top-left in white caps, a big counter bottom-right (`01/09`), and a 2-4 word meaning bottom-left ("POWER.", "SOMEONE'S WATCHING.").
4. **A punchline gag** (the character takes the advice too literally).
5. **CTA:** "comment KEYWORD" for the cheat sheet. A keyword CTA can be used, but the deliverable must be our own material.

## 11. On-screen text
- Two voices, never mixed: **red typewriter-style text** for the character's thoughts or the viewer's question, and **white heavy caps** for the lesson.
- Put text in the frame's negative space, never over a face. Keep it to 6 words or fewer per card, on screen for at least 1.5 s.

## 12. Formats and aspect
- A 4:3 (1440×1080) frame inside the feed reads as film or a memory. 16:9 letterboxed reads as a trailer. 9:16 reads as native and social. Choose at intake.
- Absurd-vignette montages (each shot an impossible everyday action, in a VHS look) work as a music-led format: 10-12 shots, one action each, no dialogue.

## Guardrails
- Never reuse another creator's recurring characters, signature props, title-card design, captions or scripts. Build our own cast and look with these principles.
- No characters, logos or covers from games, films or brands unless the user owns them.
