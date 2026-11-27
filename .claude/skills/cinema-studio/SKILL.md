---
name: cinema-studio
description: Rendering shots in Higgsfield Cinema Studio 4.0 through the web UI (Claude in Chrome): start-frame-as-reference, the real picker names (Film setup, Camera body/lens/aperture, colour palettes, lighting, movement), prompt format, costs and the UI pitfalls that waste credits. Load before any Cinema Studio render.
---
# Cinema Studio 4.0 (web UI)

Cinema Studio gives the "Higgsfield showcase" look because every shot is directed with real film controls. Render ONE shot per generation, each from an approved start still (still-first, see `ai-shot-design`).

## Cost and limits (checked 2026-11-27)
- 5 s, 1080p, 16:9, audio on = **80 credits**. Duration is a slider (the underlying model accepts about 4-15 s; cost scales with length). Quote before every Generate.
- Credits only. Check the balance (`balance`) before planning: a 3-shot 15 s piece is about 240 credits plus retakes.
- Generate opens a new Project per run; results show under My generations / the project folder.

## Workflow per shot
1. `https://higgsfield.ai/generate?mode=video`. Call `tabs_context_mcp` first; reuse the session's tab.
2. **Start frame:** click **References** (opens the Assets picker), then `find` the hidden `file-input` in the dialog, then `file_upload` the still. **Never click "Upload media"** (native file dialog = hung browser). Wait about 20 s, click the new thumbnail (toast "Added to prompt box"), close the picker. It appears as **Image 1**.
   - Replacing a reference: hover the Image 1 thumbnail, click its hidden remove button, then add the new one. Always zoom on the thumbnail to confirm the right still is attached.
3. **Prompt:** paste into the contenteditable with a synthetic `ClipboardEvent('paste')` (typing newlines can submit). Clear first with click, ctrl+a, Delete. Check length and the last 40 chars afterwards.
   - First line: the movement word (e.g. `Static shot.`), then `HARD REQUIREMENTS`, which must say **"Image 1 is the EXACT first frame: same man, costume, framing and light."**
   - Then the cinedance blocks (`cinedance-prompting`): FIRST FRAME, ACTION TIMING (per second), PHYSICS, LIGHT, SOUND, NEGATIVE. Keep it ≤ about 2,000 characters.
4. **Pickers** (button labels show the current value; read them back with JS before Generate):
   - **Film setup:** Genre carousel (General, Epic, Drama, Noir, Comedy, Horror, Action), Era (1960s/1980s/1990s/2000s/2020s/Auto), Tempo (Auto). Cycle with the "Next genre" button.
   - **Camera → Setup:** body (DV Camcorder, Modern, 35mm Film…), lens (Vintage Anamorphic, Warm Vintage, Halation Vintage, Anamorphic, Clean Sharp…), aperture (f/1.4 Wide Open … f/11 Deep Focus).
   - **Camera → Movement:** presets ("Static shot", "Truck left", "Slider left", "Dolly in", "Arc right", "Handheld", "Drone orbit", "Rack focus", …), added with **"Put on prompt"**.
   - **Colour palette:** a searchable list of named palettes (e.g. *Amber Wasteland* for desert, *Oil & Ochre*, *Mirage at Noon*, *Industrial Fog*, *Neon Rain at Midnight*, *Bioluminescent Night*).
   - **Lighting:** Auto, Silhouette, Practicals, Window, Overhead fall, **Contre jour** (backlit), Soft cross.
5. Set 1080p, 16:9 (or 9:16) and 5 s; audio On. Read every picker label back, report the setup and cost to the user, and **wait for a yes**. Then click GENERATE.
6. Result: read the `video` src from the page (cloudfront mp4), download it into `renders/NN_tK.mp4`, register it with `python -m studio take … --model cinema_studio_4_0 --credits 80`, then build a 2 fps contact sheet and check it against the shot.

## Pitfalls (each one cost us time)
- **"Put on prompt" REPLACED the whole prompt** with the movement tag (we got "Snorricam" alone). Add movement by typing its name as the first words of the prompt, or re-paste the full prompt after using the picker, and verify the text.
- The Camera wheel picker sometimes closes without saving. Read the button label after closing. If it's still Auto, ask the user to set it, or click the exact option `ref` from `find`.
- Leaving pickers on Auto still works if the prompt carries the look ("35mm anamorphic film look, fine grain, one soft horizontal flare from the sun only").
- Mid-shot body actions (a step, a lean) land roughly, not to the frame. Plan sound and cuts around what the render actually gives you.
- The model can let the subject dissolve into particles (dust, fog) by the end. Trim before it happens rather than re-render.

## Good defaults for an "epic" grounded look
Film setup Epic · 35mm Film · Vintage Anamorphic · f/11 for wides, about f/2.8 for faces · a palette matched to the world · Contre jour for silhouettes against bright weather · a static or slow lateral move.
