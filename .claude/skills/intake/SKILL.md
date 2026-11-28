---
name: intake
description: The director's intake interview that runs BEFORE any brief is written — a short series of questions on the idea and story, format (live action or animation style), length and aspect, camera style, lead character, dialogue, sound and music, render engine and budget — ending with a story recap the user confirms. Load at the start of every new short (/new-short).
---
# Intake: understand before you build

Nothing gets pitched, designed or rendered until the director understands the idea and the user has confirmed a one-paragraph recap. Ask in short rounds; never dump 15 questions at once. Use `AskUserQuestion` for choices (2-4 options each, with a recommended option first), and plain chat for open answers (the idea itself).

## Round 0: the idea (plain chat)
If `/new-short` was called without an idea, ask: *"What's the idea? One or two sentences, or paste your own story or shot list."*
If the user pastes their own story or shot table, treat it as **their writing**: their lines may be used verbatim; confirm it's theirs if it reads like it came from elsewhere.

## Round 1: format (AskUserQuestion, up to 4 questions)
1. **Look:** live-action photoreal · 3D animated · 2D painted or anime · stop-motion or clay · mixed media (offer the matching `library/styles/` recipe names).
2. **Length:** 15 s (3 shots) · 30 s (6 shots) · 60 s · one continuous take.
3. **Aspect:** 9:16 (TikTok, Reels, Shorts) · 16:9 (showcase or YouTube) · 2.39:1 letterboxed inside 16:9.
4. **Camera style:** locked and composed · slow cinematic moves (slides, push-ins) · handheld documentary · big sweeping (drone, orbit, crane). Then translate the answer into named angles, lenses (mm), a camera or film look and lighting setups from `film-craft`, never "cinematic".

## Round 2: story and people
1. **Lead:** a recurring series cast (masked or costumed, `film-craft` §9) · the user (Soul identity from photos) · an invented character · a character from the user's own design sheet · no people (creatures or places).
2. **Dialogue:** none (picture and sound only) · 1-3 short lines · dialogue-led (warn: lip-sync is weak) · narration or VO.
3. **Tone or genre:** epic · thriller or mind-bending · drama · comedy · horror · wonder.
4. **Ending:** twist · triumphant · open or haunting · loop.

## Round 3: production
1. **Sound:** sound design only · original score (generated) · the user supplies a track (warn about platform copyright flags) · native model audio.
2. **Render engine:** Higgsfield Cinema Studio (best look, about 80 credits per 5 s) · Seedance (cheaper per clip) · MAGI-2 one take (up to 30 s, about 75 credits).
3. **Budget:** check `balance` and state what the chosen length costs (shots × about 80 + stills + a retake buffer); ask for a cap.
4. **Platform:** where it will be posted (drives aspect, length and the music advice).

## Story understanding: the recap (plain chat, must be confirmed)
Write back in ≤ 8 lines:
- **Logline** (one sentence) and **the one unforgettable image**.
- **Beats:** hook → escalation → payoff, with timings.
- **What the audience should feel** at the last frame.
- **Constraints heard:** look, aspect, length, camera, lead, dialogue, sound, engine, budget cap.
- **Risks** you foresee (from `ai-shot-design`: hands with objects, text, crowds, lip-sync), and how you'd avoid them.
Ask: *"Is this the film you mean? Change anything before I write the brief."* Only after a yes, brief `creative-director` with the recap plus the answers.

## Rules
- Skip questions the user has already answered; never re-ask.
- If the user says "you decide", choose the recommended option and say so in the recap.
- Original work only: genre conventions are fine, no copying of a specific film's characters, costumes, shots or score.
- Save the answers into `short.json` under `intake` once the short is created.
