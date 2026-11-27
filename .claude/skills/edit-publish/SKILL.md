---
name: edit-publish
description: Final assembly and publish packaging — what studio edit does (native clip audio, trims, optional drawtext captions and end card, -14 LUFS), verifying the cut, pacing, and the caption / hashtags / breakdown-post templates. Load for the edit and publish stages.
---
# Edit and publish

## `python -m studio edit <short>`
For each shot in order:
1. Takes `clips/NN.mp4` (the selected take).
2. Applies the optional `"trim": [in, out]`.
3. Scales to 1080×1920 at `[render] fps`.
4. Keeps the clip's **own native audio**. A silent clip gets silence.

Then it:
- concatenates the shots and normalises loudness to `[edit] loudness_lufs` (−14 for social)
- writes `final/<id>_clean.mp4` and `final/<id>.srt` (when there is dialogue)
- if `[edit] captions` or `end_card` is set, burns them with ffmpeg drawtext into `final/<id>.mp4`; otherwise `final/<id>.mp4` is a copy of the clean cut. Set `caption_rtl = true` for Arabic or Hebrew. Don't use the libass `subtitles` filter: it mis-orders RTL text in this ffmpeg build.

## Pacing
- **The hook:** trim the first shot so the action is already moving by frame 1. Usually trim 0.2–0.6 s.
- **Payoffs:** keep at least 1 s of reaction after the punchline. End on the reaction or the frozen pose, never on an explanation.
- **Dead air:** trim it at every cut, but never cut into a spoken word. Check the `.srt` times.
- **Runtime:** stay within `[studio] short_seconds`. Shorter is usually better.

## Verify
- `ffprobe`: 1080×1920, there is audio, and the duration is right.
- Look at 3 frames: the hook (0.5 s), one cut, and the end.

## Publish templates
`publish/caption.md`:
```
<hook line — 1 sentence, curiosity, no spoiler>
<one-line tease of the story or the style>
<comment prompt — a question people want to answer>

#aianimation #aifilm #higgsfield #seedance <+ 2–4 specific to the story or style>

ALT: <one-sentence visual description>
AI label: turn on the platform's AI-generated content toggle.
```
`publish/breakdown.md`, the "how I made it" post:
- **Workflow:** brief → design (sheets and plates) → scene stills → shot prompts → draft → QA → final.
- **The style recipe** and why it fits.
- **One shot's prompt blocks,** quoted from **our own** `prompts/NN.vK.txt` (shortened).
- **What failed** and the correction that fixed it, plus the total credits.

**Posting is done by the user, or with their explicit yes in chat. Never by an agent on its own.**
