---
name: trailer-edit
description: Editing playbook that turns a few AI clips into a cinematic trailer-feel short — structure, letterbox, speed ramps, silence-then-drop, aligning a music drop with a loudness map, sub booms, title cards, salvage cuts from failed takes, reverse playback and ffmpeg recipes. Load for the edit stage of any short meant to feel "big".
---
# Trailer edit playbook

Most of the drama is made in the edit, not the render. Before re-rendering anything, ask what editing, framing and sound can do for free.

## Structure: close → wide → commit
- **Open on black** for about 0.7 s with only sub rumble and texture (sand, wind), then smash-cut to picture.
- **Close first** (eyes, a hand, a breath): tension and identification.
- **Then wide** for scale: one small figure against something huge. Put a sub BOOM on this cut.
- **Then the decision** (the step, the turn). The music drop lands on it.
- **Cut to black on a hit** while the silhouette is still readable, then the **title card** (white, wide-tracked, about 1.5 s) as the sound rings out.
- Keep 15 s pieces to 3 shots. Hard cuts. No dissolves.

## Picture
- **Letterbox to 2.39:1** inside 16:9: the biggest single "cinema" signal.
- **Speed ramps:** about 50% (0.4-0.5x) slow motion on the 1-2 key actions only (a cloth snap, the boot crossing a line). Use `minterpolate=mi_mode=mci` and check cloth for warping; fall back to frame blending if it warps. A smooth ease-in reads better than a two-stage jump.
- **Grade to match:** deeper blacks, more contrast, one dominant hue, a subtle vignette, grain, a gentle halation on the sun. Warm any stray teal or green so all shots sit in one world.
- **Subtle push-in** (≤1.05x digital zoom) on a held wide adds tension without new renders.

## Sound
- **Silence before the hit:** drop the music to near zero for about 0.5 s right before the key action, leaving only breath and footfall, then the DROP. The contrast is the drama.
- **Duck** the music 4-6 dB under the hero sounds (snap, breath, step) so they read.
- **Sub booms** on the scale cut and the final cut to black.
- **Carry a sound across a cut** (a footfall landing just before it and ringing 0.3 s into the next shot) to join two shots into one action. If the source audio ends at the cut, copy a clean footfall from another clip's native audio.
- Loudness: about -14 LUFS integrated, true peak ≤ -1 dBTP (ebur128 to verify).

## Placing a music drop precisely
1. Decode the region around the user's timestamp to mono 8 kHz and print RMS per 0.1 s (a numpy loop). A dip followed by a jump of 10 dB or more = the drop.
2. Find the exact transient within ±0.2 s, then set the music offset so it lands on the target film time (`offset = drop_time - film_time`).
3. Print and report the offset used. The user may move the drop (e.g. "start on the drop"); keep each version (`_v1`, `_v2`…).
4. Commercial tracks: fine for practice, but platforms will flag them when posted. Say so once, and offer a licensed or original score.

## Salvaging failed takes
- **Salvage cut:** keep only the clean moments (e.g. hands flat → flash → sun) and slow the clean part slightly. A 2 s salvage beats a 13,500-credit retake.
- **Trim before the model breaks** (a subject dissolving, hands fumbling).
- **Reverse playback:** to land exactly on a known frame (e.g. a print), render the OPPOSITE motion starting from that frame and play it backwards.
- **Camera-move reveal on a still:** a keyframed crop or pan over an exact still (with float, a focus breath, grain, flicker) replaces an AI hand action that keeps failing.

## Verify every cut
Duration, resolution, an audio track, a contact sheet of every cut (`fps=1, tile`), the drop time against the action, loudness. Open the file for the user; they watch it before anything is published.
