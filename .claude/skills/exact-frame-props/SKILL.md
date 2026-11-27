---
name: exact-frame-props
description: Making a story-critical prop (a photograph, a screen, a poster) pixel-identical to a rendered frame — extract the frame, process it deterministically, and composite it into AI stills by keying a flat-colour placeholder, never regenerating it. Load when a short's payoff depends on two images matching exactly.
---
# Exact-frame props

When the payoff is "this is the same image" (a childhood photo that turns out to be the shot we just watched), the match is the proof. AI regeneration always drifts, so the prop must be built from the actual render frame.

## Order of work
1. Render the source shot FIRST (e.g. the shutter moment). If possible, use an end frame (start and end frame mode) so the clip lands on an approved composition.
2. Extract the exact frame: `ffmpeg -ss <t> -i shot.mp4 -frames:v 1 -update 1 frame.png` (check the last frame against the end still side by side).
3. Process it **deterministically** (PIL), with no AI:
   - upscale (Lanczos); era colour (lifted blacks, a channel fade, lower saturation); grain; a soft vignette;
   - a paper border and light wear;
   - keep the content pixel-for-pixel (same crop, pose and blur).
4. Composite it into the scene that needs it:
   - Generate the holding still (hands, a desk) with the prop's picture area as a **flat solid chroma colour** (blue works with skin and black clothes). Ask for the prop in the right ORIENTATION and SHAPE.
   - Key the colour (b > r+55 and b > g+35), dilate 2-3 px, feather; perspective-warp the processed frame into the quad (solve the 8-coefficient homography with numpy); `Image.composite`; despill leftover blue.
   - Anything in front of the prop (a thumb) survives automatically, because it isn't blue.
5. Animating it: AI animation from that composite will re-render the prop slightly. If exactness matters on screen, animate with a camera move in the edit instead, or use reverse playback (see `trailer-edit`).

## Pitfalls
- AI hand stills come back in the wrong pose (pointing fingers, a square print). Re-ask once with the orientation spelled out, then fall back to a camera-move reveal.
- Moving a hand locally (cut and shift) leaves seams. Avoid it.
- Hold the exact prop on screen for at least 1 s at the end so the audience can recognise it.
