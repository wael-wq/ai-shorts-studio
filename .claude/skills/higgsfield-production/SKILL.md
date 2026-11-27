---
name: higgsfield-production
description: Exact Higgsfield MCP recipes for this repo — uploads with media-id cache, estimates and budget checks, Seedance 2.5 drafts (t2v or omni_reference, native audio) in batches, waiting/downloading/registering takes, draft→1080p finalize, video extension, sync_so mouth repair, and image generation for sheets, plates and stills. Load before any Higgsfield call.
---
# Higgsfield production recipes

The model ids are in `config/studio.toml [render]`, checked on 2026-11-18.

| Key | Model | Facts |
|---|---|---|
| `video_model` | `seedance_2_5` | `mode`: `t2v` (no media) or `omni_reference`, plus `video_edit` and `video_extension`. Roles: `start_image`, `end_image`, `image_references` (≤30 incl. start/end), `video_references` (≤10), `audio_references` (≤10). `duration` 4–30 whole s. `generate_audio` true = native dialogue and Foley. `draft: true` = a 480p draft; finalize within 7 days with `draft_job_id`. Aspect `9:16`. |
| `lipsync_model` | `sync_so` | roles `input_video`, `input_audio`; `sync_mode: "cut_off"` |
| `image_model` | `nano_banana_pro` | `image_references` ≤14; `resolution` 1k/2k/4k; aspect 9:16 or 16:9 |
| `image_model_alt` | `flux_3_image` | `image_references` ≤10 |
| `text_image_model` | `gpt_image_2_6` | anything with readable text |

If a call is rejected over a role or parameter, run `models_explore` once (`action: "get"`), fix the mechanical detail, and report it so the config can be updated.

## H. Hand-off mode (`[render] generation = "handoff"`, the current setting)
Higgsfield unlimited generations are refused from Claude Code ("You are using Higgsfield from Claude Code, where unlimited generations are not available. They are available in: Claude chat, Claude Cowork, ChatGPT."). So in this mode **agents never call `generate_*`.** Instead:
1. **Upload the references from here.** Uploading isn't generating, so it works. Use §1, then `python -m studio uploads-save`. Check any file with `python -m studio uploads-check <files>`.
2. **Queue one job per generation:**
   ```
   python -m studio handoff add '{"id": "...", "type": "image|video", "model": "...", "params": {...},
     "prompt": "..." | "prompt_file": "...", "medias": [{"role": "...", "file": "..."}],
     "save": {"dir": "<folder>", "base": "<name>"} | {"short": "<id>", "shot": "NN", "kind": "draft"}, "note": "..."}'
   ```
   `params` are the generate-call params, without `model`, `prompt` or `medias`. For a request file, copy `params` from `prompts/NN.request.json` and use `prompt_file`.
3. **The showrunner writes the batch:** `python -m studio handoff write` → `handoff/PASTE.txt`. The user pastes it into Claude chat, which runs it with `use_unlim: true`.
4. **Intake (showrunner, read-only):**
   1. Call `show_generations` with `size` ≈ the number of jobs + 4 (and `type` if useful).
   2. Match each generation to its job by prompt content (`python -m studio handoff list` shows each job's opening words).
   3. For each match: `python -m studio handoff done <job> --gen <id> --url <rawUrl> [--gen … --url …]`. Images land as `<dir>/<base>_a.png`, `_b.png`; videos are registered as takes.
5. Then the owning agent reviews the results (rubric, picks, verdicts) as usual.

Plan batches so the user pastes as few times as possible: put everything that doesn't depend on another job's output into one batch.

## 0. Unlimited mode (`[budget] use_unlim = true`)
- Every generate call passes `"use_unlim": true`: video, image, batch and finalize alike. The request file's `use_unlim` says so.
- If the allowance doesn't cover a model or setting, Higgsfield **rejects** the request rather than charging. When that happens:
  1. Report the exact rejection.
  2. Try the same request with a covered setting **only** if the change is mechanical, e.g. 720p instead of 1080p, or no draft flag. Record what worked in `library/lessons.md` so the config can be updated.
  3. **Never** resend with `use_unlim: false`. Spending credits needs the user's explicit yes in chat.
- Skip cost estimates in this mode; `max_takes_per_shot` still applies.
- Higgsfield's `models_explore` may show `unlim.available: false` even on plans with unlimited generation. The generate call's answer is what counts.

## 1. Upload (cache first)
1. `python -m studio uploads <short> NN` lists each request file with its cached `media_id`, or `UPLOAD`.
2. For files to upload:
   1. Call `media_upload` with `files: [{filename}]` (≤20). You get an `upload_url` and a `media_id` for each.
   2. PUT each file:
      ```
      curl -sS -X PUT --upload-file "<path>" -H "Content-Type: <image/png|image/jpeg|video/mp4|audio/wav>" -w "%{http_code}" "<upload_url>"
      ```
      Expect `200`.
   3. Call `media_confirm` with `media_ids` and `type`. Confirm images, videos and audio in separate calls.
3. Cache the ids: `python -m studio uploads-save '{"<repo path>": "<media_id>"}'`. The key includes size and modification time, so an edited file is re-uploaded automatically. Library sheets and plates upload once and are reused by every short.

## 2. Estimate (credits mode only; skip when `use_unlim` is true)
- `estimate_video_cost` / `estimate_image_cost` take the same params as the generate call.
- `balance` shows the credits available.
- `python -m studio budget <short>` shows spent vs the short's `budget`, and which shots are at `max_takes_per_shot`.
- Stop and return to the showrunner if the batch would exceed the approved budget. If a call returns `unlim_choice`, return that question; it is the user's choice.

## 3. Draft batch
One request per shot:
```json
{"model": "seedance_2_5", "prompt": "<full text of prompt_file>",
 "mode": "omni_reference", "duration": 8, "aspect_ratio": "9:16", "generate_audio": true, "draft": true,
 "medias": [{"role": "start_image", "value": "<media_id>"}, {"role": "image_references", "value": "<media_id>"}]}
```
- Take `mode`, `duration`, `aspect_ratio`, `generate_audio` and `draft` from `prompts/NN.request.json → params`.
- Keep the media in the request's order; the prompt's IMAGE numbering depends on it.
- Never shorten or rephrase the prompt.
- Send 2–12 shots per `generate_video_batch` call; use `generate_video` for one. Add `folder_id` only if `[render] higgsfield_folder_id` is set.
- **On a transport timeout:** never resubmit. Poll the job ids you already have.

## 4. Wait, download, register
1. `jobs_wait` with `jobs: [{index, job_id}]` (≤12, timeout 15). Repeat while `all_terminal` is false.
2. Download:
   ```
   curl -sSL --create-dirs -o "shorts/<short>/renders/_dl/NN_<job_id>.mp4" "<result_url>"
   ```
3. Register:
   ```
   python -m studio take <short> NN shorts/<short>/renders/_dl/NN_<job_id>.mp4 --job <job_id> --credits <c> --model seedance_2_5 --kind draft
   ```
4. Failed, NSFW or IP-flagged jobs: register nothing; report the error text.

## 5. Finalize the keepers
1. `generate_video` with `{"model": "seedance_2_5", "draft_job_id": "<draft job>", "resolution": "1080p"}`.
2. Register with `--kind final`.
3. `python -m studio select <short> NN <take>`.

## 6. Extend
`generate_video` with `{"model": "seedance_2_5", "mode": "video_extension", "extension_mode": "forward", "duration": N, "prompt": "<what happens next>", "medias": [{"role": "video_references", "value": "<take job_id>"}]}`. Register with `--kind extend`.

## 7. Mouth repair (QA note `LIPSYNC-REPAIR`)
1. Extract the take's audio: `ffmpeg -v error -y -i <take.mp4> -vn -ac 1 -ar 44100 shorts/<short>/renders/_dl/NN_audio.wav`.
2. Upload it.
3. `generate_video` with `{"model": "sync_so", "sync_mode": "cut_off", "medias": [{"role": "input_video", "value": "<take job_id>"}, {"role": "input_audio", "value": "<audio media_id>"}]}`.
4. Register with `--kind lipsync`.

## 8. Images (art-director)
`generate_image` (`generate_image_batch` for several independent images):
```json
{"model": "nano_banana_pro", "prompt": "…", "aspect_ratio": "9:16", "resolution": "2k",
 "medias": [{"role": "image_references", "value": "<id>"}], "count": 2}
```
Download each result straight to its target path with `curl -sSL --create-dirs -o <path> "<url>"`.

## Field lessons (2026-11)
- **Credits, not unlimited:** quote every call (`estimate_*`) and get the user's explicit "yes, spend N" in chat before generating. A permission denial is final: never route around it through another tool or agent.
- **MAGI-2** (`magi_2`, about 75 credits per 30 s one take) tends to look posed and stock-like for multi-beat scenes. Use it for one continuous action, or test 5 s first.
- **Cinema Studio 4.0** is web-only. See `cinema-studio`.
- **Music:** `elevenlabs_music_v2_5` (15 s, `force_instrumental`, batch of 3, about 6.5 credits). Describe instruments and arc; never name a film or composer.
- **Moderation false positives** ("fingers", "cord", "strap around neck"): reword, don't resubmit unchanged. Failed jobs are refunded.
- The image model reported as `nano_banana_2` is what `nano_banana_pro` returns. That's expected.
