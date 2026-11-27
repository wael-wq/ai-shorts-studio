---
name: ai-shot-design
description: Designing shots that AI video can actually render well — what models do best and worst, one idea per 5 s shot, still-first with phone-size checks, cheap motion tests before long takes, character consistency strategies (Soul identity, user-supplied costume sheets) and credit planning. Load when pitching, boarding or designing stills.
---
# Designing for what AI video does well

## Play to strengths
- **Strong:** faces in great light, scale (a small figure against something huge), weather and particles (dust, snow, rain, embers), slow motion, silhouettes and backlight, the camera moving through space, calm cameras on impossible images.
- **Weak (design around it):** hands manipulating small objects (buttons, photos, coins in fingers), readable text, crowds or several people interacting, precise lip-sync, long dialogue, two shots of the same identity in one frame.
- If a beat needs a weak element, show it differently: a camera reveal over a still instead of a thumb sliding, a cut instead of a handoff, sound completing an action the picture only starts.

## One idea per shot
- Each 5 s generation does ONE readable thing (a sheet of dust arrives; a gust hits; a step). Multi-shot prompts in one generation make posed, stock-looking results.
- Write the beat so its last frame is a natural cut point.

## Still-first, always
- A designed start still per shot, approved by the user before any video credits.
- **Phone-size check** (downscale to about 360 px): Which way is the subject facing? Is the key element (storm, wall, prop) visible? Does the composition leave something for the move to reveal?
- When a still keeps failing on a pose or action, accept a close one and let the animation do the action (e.g. "lowers the camera and offers it").

## Test cheap, then commit
- For a long or expensive take, render a **5 s test of the hardest element first** (e.g. a camera slide past a shoulder: does the near shoulder move faster than the horizon?). Only then render the full take, or extend from the test's last clean frame.

## Character consistency
- **The user as lead:** train a Higgsfield **Soul** (`show_characters` train, soul_cinematic, 5-20 photos taken at 1.5-2 m, not arm's-length selfies, which widen faces). Soul gives the best likeness, but it renders ONE identity per image and puts that face on everyone else, so use another model for shots with a second person.
- **Soul sheets drift across panels** (clothes change colour and shape). Don't chase a perfect 4-panel sheet. Lock wardrobe per shot, or use a single approved front master.
- **User-supplied costume sheet:** best of all. Crop clean panels (no header text), register them as the character, and pass them as references to a multi-reference image model (nano_banana_pro) for the stills.
- Never copy a film's costume or character design. Take the genre's general shapes, layers and palette, and design the rest original.

## Credit planning
- Quote before every paid step; report the balance with each estimate.
- Typical: Soul image about 0.12, nano_banana_pro image about 2, Cinema Studio 5 s at 1080p about 80, MAGI-2 30 s about 75, music (15 s × 3 variations) about 6.5.
- Failed jobs are usually refunded. Moderation can false-flag innocent prompts (e.g. "fingers", "cord"); reword rather than retry as is.
