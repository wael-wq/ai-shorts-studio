# The cinedance prompting method: notes

## Source
- A study of public AI-film tutorials and breakdowns that use block-structured ("cinedance") prompts with Claude and Higgsfield, condensed into a working method.
- **No copying:** everything here is paraphrase. No published prompts, characters or titles are reproduced.
- **What tends to travel:** a strong format or story with one clear hook, and the prompts shared as a ready-to-run recipe.

---

## 1. How the workflow runs

### 1.1 Claude writes the prompts
- The creator sends Claude a short brief, and Claude expands it using prompt skills:
  - **The brief** is plot beats, style taste, length, the references attached, and slash-shorthand notes such as "night / wet asphalt / low angle / 50mm / no music / 15s one take".
  - **cinedance-block-library** handles live action.
  - **painted-2d-film**, **stickman-story-shorts** and **paper-collage-film** handle drawn styles.
  - Editing skills cover talking-head reels and voiceover glass reels.
- Claude can also generate the images and video directly through the Higgsfield MCP. Higgsfield presets can also hand a prompt straight to Claude Code.
- **Iteration is part of the method.** Prompts carry version numbers (V2, V3).
  - A rule that fixes an earlier failure is flagged as a correction.
  - One defect gets one targeted block, along the lines of "the one thing to fix from the original".
  - Feedback to Claude is blunt and numeric, e.g. "text 25% larger", "too plastic".

### 1.2 The one formula: LOCATION → CHARACTERS → SCENE
1. **Location plate:** an empty, photoreal still of the set with no people.
2. **Character sheets:** one sheet for every person, animal, creature and costume variant.
3. **Prop sheets:** one for every hero object. Derive these from the finished character sheet, so finish, scale and motifs match.
4. **Scene stills (optional, saves credits):** cheap images of each planned shot. Fix them before spending video credits.
5. **Video:** either
   - one shot per still, used as the start frame, or
   - one multi-shot generation that uses the stills as **camera references only** (angle, lens, framing, but not pose).
6. **Draft then upscale:** run a draft model first and upscale only the keeper.

### 1.3 Chaining clips
- The last frame of clip N becomes the exact first frame of clip N+1.
- A start frame plus an end frame turns one continuous take into an interpolation: "comes to rest exactly on the end frame".
- A finished clip can be reused as the **reference video** for new versions. Take only the camera path and geography from it, then change the character, weather, time of day, medium or aspect ratio. This is her "multiverse" method.

---

## 2. Four prompt dialects (use the right one)

| Dialect | Looks like | Use for |
|---|---|---|
| **A. One paragraph** (Aug) | Comma-run description + trailing negative list | Stills, simple swaps |
| **B. Cinedance blocks** (the standard) | SCENE CONTEXT / ACTIVE REFERENCES / LOCATION MAP / FIRST FRAME AND SPATIAL BLOCKING / FORMAT MODE / OPTICS / CAMERA / ACTION TIMING / ACTING TASK / PHYSICS / LIGHTING / AUDIO / POSITIVE CONSTRAINTS (+ NEGATIVE) | Every narrative shot. **Our default.** |
| **C. Rule-book** | "THE N MOST IMPORTANT RULES": each is a rule in caps, a precise description, then "if any of these failure modes happen, the generation is wrong — hard failure". Then ACTION TIMING / PHYSICS / COUNT / BANS grouped as "<category> inversions" | Shots that keep failing on specific points; commercials |
| **D. Section banners** | `=== THE SHOT ===`, `=== THE TIMING MAP ===`, `=== SOUND, NO MUSIC ===`, `=== NEGATIVE ===`, plus an opening "N HARD REQUIREMENTS — READ BEFORE ANYTHING ELSE" | Long one-take shots, restyles |

All four share these habits:
- the most important facts come first
- every reference gets a role
- every beat gets a time
- the end restates the locks

---

## 3. Character sheets

### 3.1 Layouts
- **3-panel:**
  - full body cropped at the base of the neck, so there is no head at all
  - frontal face close-up
  - strict 90° profile
  This is the most common layout.
- **4-panel (the most refined):**
  - front body, headless
  - back body, headless. The back of each garment is described as one plain, unbroken panel, so front details don't get copied onto it.
  - face close-up wearing the headwear
  - strict profile
  - Then a macro-realism paragraph for the two face panels, and a negative list covering: no extra panel, no head in the body panels, no missing hat, no unreadable badge text, no drift between panels.
- **Why the body panels are headless:** the face exists in only one or two panels, so faces can't blend. An alternative is a flat grey rectangle over the face in the body panel. The video prompt then says the rectangle is a mask and never appears.
- **Extra panels when needed:**
  - insets: profile, the key prop in the hand, an accessory
  - an expression inset of the same face, e.g. frightened or confident, which the video can then call by name
  - a garment shown alone as a later costume asset, with no mannequin inside
  - a **two-step sheet**: generate the portrait first, then the full body with the portrait tagged.

### 3.2 Writing the identity
- **Multiple selfies get split roles:**
  - the frontal photo controls likeness
  - the profile photo controls only the profile geometry
  - a haircut photo controls only the shape, not the colour
  - Any conflict resolves to the frontal photo.
- **FACE LOCK, feature by feature.** Describe:
  - face shape and where its width sits
  - forehead and hairline
  - eyes: aperture, canthal tilt, fold, crease depth, under-eye pad, iris ring, lashes
  - brows: height, shape, how the inner heads lie
  - nose: bridge, tip, profile line
  - mouth: lip fullness ratio, cupid's bow, corners at rest
  - ears and piercings
  - skin: pores, marks, shine zones
  - expression at rest
- **FACE BANS.**
  - No westernising or idol-styling the features, no age drift, no makeup unless specified.
  - **Keep the asymmetry**, e.g. one brow slightly higher. AI symmetry is a failure.
- **Body facts:**
  - height in cm, weight if it matters, proportions (head-to-body ratio, where the knees and elbows fall)
  - an explicit "not elongated, not doll-like"
  - real-age markers for children and the elderly
- **Wardrobe:**
  - each garment on its own line or in CAPS, with colour, material, fit and length
  - layered costumes are described layer by layer with "all layers visible in every view"
  - close the colour list: "the only colours on the figure are …"
  - say what must not be there: no logo, no lettering, no bag
- **Modesty and coverage** are written as physical construction that survives any pose: tucked in, a base layer, buttoned to the neck, a skirt that stays down.

### 3.3 Variants of one character
- **Age stages:** keep one fixed "features:" line in every version and change only the age markers. For a child version, give child proportions, "clearly the same person aged seven", and say it is not an adult face on a small body.
- **Costume or look sheets:** each is derived from the master sheet. Take only the person from it, not the clothes.
- **Wear progression over time** for objects or robots: new → scratched → chipped → dusty and cracked.
- **Material characters** (canvas, cloud, android): carry the identity through the material, not as photographic skin pasted on.

### 3.4 Animals and creatures
- **Real anatomy:**
  - four legs, real proportions, "not anthropomorphic", no human hands
  - costume items sit on top of the animal and its own whiskers stay visible
  - two state sheets for the same animal (e.g. healthy and infected), with identical accessories as anchors
- **Talking or singing animal:**
  - its own species' mouth opens in sync, never human lips
  - species-true body language
  - a voice brief or voice file
- **Size locks:**
  - a real number (cm at the shoulder)
  - a relative anchor (head at her knee, back at mid-shin)
  - a framing consequence: where the reference put a human face, the camera drops to the animal's height
  - "if anything shrinks, it's the animal, never the human or the set"

### 3.5 In the video prompt, guard against sheet leaks
- Never reproduce the sheet layout, its backdrop or its studio light.
- The mask rectangle is not part of her.
- Ignore the size the creature is drawn at.
- Ignore the prop's proportions as shown beside another prop.

---

## 4. Location plates
- **Shoot plan:** camera height, lens or FOV, "distortion off", and the frame contents described left / centre / right and foreground / mid / background.
- **Counts and fixed objects:** count things ("exactly three stanchions") and say which side the door, archway or window is on. Shot blocking will refer back to this.
- **Light state of the plate:** time of day, which sources are on, and a colour-temperature lock (e.g. "cool-neutral, no amber anywhere"). Plus "at least N depth bands must read" for exteriors.
- **Always empty:** no people, mannequins, reflections or silhouettes.
- **Closing line:** one sentence on what the frame reads as, before anything else.
- **Plate edits:** "ONE CHANGE ONLY: …, keep this exact frame". Use these to build reverse angles, remove items or extend corridors.
- **A previous generated frame** can become the location, camera and look source for the next clip.

---

## 5. Reference roles and hygiene
Every `@` input gets a role in the form "take ONLY X, take NOTHING ELSE: not its background, light, pose, framing, emptiness". The role types:

| Role | Example |
|---|---|
| Identity and wardrobe only | Character sheet |
| Location only | Plate, "never its emptiness, never its camera angle" |
| Composition or angle only | A still used only for camera position, lens and framing |
| Silhouette only | "the outline is traced in cloud, then the reference is discarded" |
| Construction example only | "how the swatch cards are built; its colours are NOT used" |
| Hardware or product | 1:1 fidelity, colour described in words as well |
| Position sketch | Colour-coded blobs with a legend; "position only, all looks from the real references" |
| Seating or blocking frame | A previous frame: who sits where; "they never swap places" |
| Light continuity frame | "match this exact darkness, take only its light" |
| Voice | Reference video or `@audio_1`: "use only as the timbre and manner of X's lines" |
| First frame | "Begin exactly on this frame and animate from there; nothing re-renders" |

**Known traps**
- An empty reference room must be generated full: "shown to you empty, must not be generated empty".
- Studio light from the sheets leaks into scenes. Every shot gets "lit only by this place, no light carried over from any reference".

---

## 6. Video prompt anatomy (our default block order)
1. **Header:** length, aspect ratio, number of shots and cuts (where they land), "NO MUSIC", style family.
2. **Hard requirements** (only when needed): a numbered list of the 2–9 things the model usually gets wrong, flagged "read first". The thing most often wrong goes first.
3. **Scene context:** 2–4 plain sentences on the whole shot and its emotional turn.
4. **Active references:** one line per input, role plus exclusions.
5. **Location map:**
   - camera position, distance and height
   - foreground, midground and background
   - where off-screen things are (the person she looks at, the light source)
6. **First frame and spatial blocking:**
   - what is already in frame on frame one: "already mid-action, no empty establishing frame, no delayed reveal"
   - who is where, facing which way
   - what never changes: "stays seated, does not stand"
7. **Format mode:** "single continuous take, real time, no cuts" or "controlled multi-shot, N hard cuts at …".
8. **Optics:**
   - diagonal FOV in degrees plus lens character and distance: 18° telephoto, 29° portrait, 47° normal, 64°, 84° wide, 94°+ ultra-wide
   - "framing through lens reach, not physical proximity"
   - "no part of this shot becomes wide or telephoto"
9. **Camera:**
   - exactly one move, or none
   - how the operator behaves (breath, late corrections)
   - "no pan, tilt, zoom, orbit"
10. **Action timing:** time slices of 0.2–2 s, one beat each.
11. **Acting task:** see section 9.
12. **Dialogue:** see section 10.
13. **Physics:** weight, contact, hair and cloth delay, wind direction relative to the camera.
14. **Lighting:** see section 8.
15. **Audio:** "exactly this and only this", in order, with times.
16. **Positive constraints, locks and count:** the 5–10 rules restated positively, plus counts ("exactly one cat, one phone").
17. **Negative and bans:** grouped by failure type (camera / identity / props / light / sound / text / anatomy / style).
18. **Appendix:** optionally the character, animal and location sheet texts pasted under `---`.

**Repetition rule:** each critical fact appears three times — header or rules, body, and locks.

---

## 7. Camera and optics
- **Lens character:** speak in field-of-view degrees and name the character:
  - telephoto compression, "background dissolves"
  - normal "human-eye, zero distortion"
  - wide "rectilinear, no fisheye"
  - Pick it per emotion: telephoto for grief, wide and close for intimacy, low wide for joy.
- **Moves:**
  - one physical move, described mechanically. A dolly zoom is "the camera travels forward while the lens zooms out at the matching rate; the object stays the same size".
  - "the reveal comes only from the camera physically retreating"
  - "the camera holds and lets her drop out of frame rather than following"
- **The operator as a person:**
  - breathes, sits a degree off level and corrects, frames a beat late, tracks speed imperfectly
  - a surprised whip pan overshoots
  - "alive from operator decisions, not from shake"
- **The camera does not shake:**
  - "only she is shaking"
  - an impact is "felt, not seen": the whole frame pitches
- **Phone as camera:**
  - the phone is never visible
  - rear and selfie flips happen "in one motion"
  - "45° pan on its vertical axis, not a spin"
  - a propped phone shakes only on each table impact
  - auto-exposure and white balance re-adjust on every pan
- **POV:** the camera is her eyes at 1.6 m. Only her hands enter from the bottom. Glances have triggers and snap back.
- **Cuts:**
  - say what kind each cut is: same moment, skip forward, another moment
  - match cut on a head turn: "the cut lands mid-turn and the next shot continues the same motion"
  - match cut on an object: same framing and height, only the object stays identical
  - "no cut ever changes what anyone is looking at"
- **Whip pans:** the smear must be visible. "If the new subject simply appears, it's a cut and it's wrong."
- **Speed:**
  - real-time by default
  - slow motion stated as a frame rate or fraction of real time ("one quarter of real time")
  - "slow because of the water, not slow motion"
  - one ramp, with its direction stated
- **Locked-off for absence:** "the frame does not change — which is what makes the empty chair read as absence".

---

## 8. Light
- **RULE ZERO:** only the light of the place. Nothing lit from the camera side, no beauty fill, no studio key.
- **KEY / SHADOW / RIM paragraphs**, used for lamp or fire scenes:
  - **KEY:** the motivated source: where it is (off frame camera-right, low), its quality and colour, and that "the flame lives" with irregular organic flicker, never a strobe or a loop.
  - **SHADOW:** which half of the face falls into soft shadow and where the terminator runs ("down the ridge of the nose"), plus "no fill".
  - **RIM / AMBIENT:** a weaker secondary that never competes with the key.
  - Exposure is set for the light or for the shadow side, and "contrast comes from falloff, not added fill".
- **Count the sources:** "exactly one source; every bit of light comes from those lanterns".
- **Light as storytelling:**
  - an off-screen TV's cuts show as jumps of light on a face, so "we see the edit before we see the screen"
  - fire blown out means the shot really goes dark
  - a shadow passes over the subject
- **World-space consistency:** across cuts, panels and camera moves, "light direction stays consistent across the whole move".
- **Single saturated accent:** "the X is the only saturated colour in the frame". Two reds must stay distinguishable.

---

## 9. Acting and performance
- **ACTING TASK formula:**
  - SCENE DIRECTION (shared, unspoken)
  - MOTIVE
  - GOAL
  - OBSTACLE
  - TACTIC, written as what the **eyes** do: measure, search, check
  - Then a safety line: gaze engaged, never glassy, natural blink cadence.
- **Redirect the performance:** "Do not play X — play Y". For example, not grief but recognition arriving in stages; not a sad child but a child who hasn't understood yet.
- **Eyes lead:**
  - the eyes move first and the head follows a beat later
  - the face reads it "a beat after the eyes do"
  - a 3-step reaction: flick at the edge of vision → lock and track → the penny drops
- **Show emotion physically, never name it:**
  - lower lid fills → glassy → the tear holds → one tear breaks
  - chin trembles once and she stops it
  - a swallow between phrases
  - a split expression: smile in the lips, worry in the eyes
- **Restraint is the default:**
  - no theatrical sobbing, no mugging, "comic in size but honest in behaviour"
  - "the restraint is what makes it land"
- **Laughs:** written as physiology — involuntary breath in, head drops, shoulders jump, then subsides into a closed-mouth grin with one amused breath through the nose. Plus a "keeps laughing to the end of the shot" negative list.
- **Character types:**
  - **Competence:** "moves like someone who does this often: economical, slightly bored".
  - **Elderly:** "loud and flailing reaction, but the body moves like a woman in her late eighties: stiff and light".
  - **Deadpan:** a flat reply "as if stating the weather"; "a cat landing on his head changes nothing".
- **Extras:**
  - each has one distinct task, never synchronised and never looking at the lens
  - reactions travel in a timed ripple, or "react in a wave, not simultaneously"
  - no look-alikes of named characters
- **Non-human tells:** robot eye glow warms or dims; animal ears and tail carry the thinking. "No human expressions on animals."

---

## 10. Dialogue and voice (most relevant to us)

### 10.1 How a line is written
- **Format:** `NAME (delivery tag): "line"`, or inline in the timeline: "at 6.2s she turns and shouts, scared and furious: {…}".
- **Delivery tags:** dry and drawling, teasing, mock-indignant, "quiet, almost a whisper", "steady but tight, catching on the last two words".
- **Prosody marks inside the line:**
  - CAPS for the stressed word
  - an ellipsis for a hang or pause
  - full stops between words for clipped delivery ("I. Want. It.")
  - stretched vowels spelled out ("maaatcha")
  - a cut-off with an em dash ("you can't walk through—")
- **Pronunciation control:**
  - names spelled by sound ("Mira like MEE-ra")
  - the vowel described ("the open round O, never 'boo'")
  - the wrong versions listed as negatives
- **Pause control:**
  - "Long pause, 1.5 seconds of silence"
  - a THINK BEAT before the line ("a real beat of consideration, weighing it up")
  - or the opposite: "answering instantly, no pause" for rapid-fire exchanges
- **Timing table for one line**, per phrase: mouth opening (0.0–0.3) → phrase 1 → phrase 2 → a breath → the last words → lips close and hold. Plus:
  - "starts speaking in the first half second, no wind-up"
  - "does not speak faster or longer than this timing"
  - "does not stand silent and then rush the line"

### 10.2 The spoken-line clause (paste into AUDIO and LOCKS)
In my own wording:
- Only the quoted lines are spoken, exactly as written, each once, by its own speaker.
- No ad-libs, no extra words, no subtitles.
- At least 1 second of silence before and after each line.
- Ambience ducks under the lines.
- Lips are still when not speaking; listeners' lips stay at rest.
- The mouth forms every syllable in sync; no voice comes from a closed mouth.
- Language lock, e.g. "all dialogue in English", plus "non-English speech" as a negative.

### 10.3 Where the voice comes from (five options)
1. **The model generates it from a voice brief.** Age, timbre, accent, register, musicality, and what it is NOT ("not a narrator, assistant, TTS or audiobook voice"). Negatives: monotone, flat, even pacing, robotic, synthetic.
2. **A voice reference:** a reference video or `@audio_1` used "only as the timbre and manner of X's lines, never as ambience". The character sheet itself can be a video carrying the voice.
3. **Lip-sync to an audio file** (the music-video method, ideal for us):
   - Claude cuts the section of audio needed and strips the music bed so only the voice remains.
   - The prompt opens with a rule zero: the voice, words and timing are exactly those of the file.
   - Lips form every syllable when heard; the mouth is closed wherever the file is silent; nothing is added on top.
   - The face stays visible during sync: no rear view, no extreme wide.
   - Video duration = audio length.
4. **Voiceover, no lip-sync:** "she does not speak, her mouth does not move". A calm off-screen voice at about 3 words per second, with timecoded lines. She even uses this for a talking cat ("voice-over with subtle head movement, no lip-sync required").
5. **Off-screen or device voices:**
   - a voice from a small speaker beside her ear, answering her
   - a loudspeaker behind; a voice on tape
   - "heard but never seen"
   - distance shaping: close vs echoing far away

### 10.4 Other voice tools
- **Mumbled talking:** "she is talking, jaw and mouth working, no audible words, only the mouth moving". Indistinct overlapping group talk "where the energy reads".
- **Non-verbal vocal performance:**
  - one consistent voice; each scream or gasp has its own onset, intensity and end
  - "inhale between bursts"
  - "fear carries across cuts without restarting"
  - single gasps; "a single shared moo"
  - "she does not scream"
- **Mouths on non-humans:**
  - animal mouth only
  - painted figures "keep their brushwork while speaking", with mouth movement broad enough to read at small size
  - a cloud's "face region shifts softly with the words"
- **Multi-speaker shots:**
  - voices locked to positions: "each voice comes only from its own frame, only while that mouth moves"
  - a one-line voice brief per speaker
  - "all voices sounding the same" as a negative
- **Sitcom grammar:**
  - `[LAUGH TRACK: big / medium / long ooh then burst]` after punchlines only
  - "the middle plays dry"
  - a final sting only, freeze-frame ending

---

## 11. Sound design
- **"NO MUSIC — real recorded sound only"** in almost every narrative post.
  - The audio block is an ordered Foley list with times.
  - It includes the camera operator's breath and clothing when the camera is a person.
- **Silence as a beat:**
  - "everything stops at once — absolute silence — one cricket chirps twice"
  - "the silence over these seconds is the point"
  - no sound on the magic moment
- **Physics of sound:**
  - thunder and blasts arrive late, by distance
  - sound passes the mic and the soundfield turns with the camera
  - progressive muffling: inside a hole, inside headphones, under water
  - a phone mic clips on wind and bass
- **Diegetic logic:** "we do not hear what she plays — she's wearing headphones; only a faint leak".

---

## 12. Continuity, counts and blocking
- **Counts:** "exactly N people, each exists exactly once", "exactly one phone in the whole shot", "six hands", "one bag of chips total".
- **Prop budget:** finite resources released only at set moments ("chips leave the bag at exactly three times; between them not one moves").
- **Prop ledger across scenes:**
  - a state per scene: sheathed → drawn → thrown; sheath empty afterwards
  - headphones on in these scenes, off in those
- **Hands:**
  - "she holds it only in her right hand; the left never touches it"
  - "no third hand"
  - the free hand's job is stated
- **Screen geography:**
  - LEFT/RIGHT stated in every shot
  - "never swap sides or hands", the 180° line
  - **geography of the shot is fixed**: where the pit, street and enemy are, which way she faces before and after a turn
- **Clock-position blocking for groups:** the lead is the clock centre with 12 as the walking direction; followers sit at their own o'clock positions, "wider than deep, never single file".
- **Rotational POV maps:** 0° painting → 90° woman → 180° jester → 270° painter; "not visible before its moment".
- **Uniqueness locks:** "the only person in olive green, the only one in a cap". Exclusive props per character, to stop attribute bleed.
- **Shot/reverse-shot:**
  - a shared BLOCKING paragraph pasted into every shot (who sits where, facing which way, which hand, where props sit)
  - singles say "the other person is never visible, soft shoulder at the frame edge"
  - eyelines are locked ("she looks down-left, he looks up-right in both shots")

---

## 13. Physics and realism
- **Weight:**
  - real mass, contact shadows, "feet press into the ground"
  - no floating, no gliding, no rubbery CG motion
  - "nothing moves like an animation rig"
- **Delay:** hair and cloth lag behind and settle late; wind direction is stated relative to the camera.
- **Anti-AI-regularity:**
  - "messy and real, not choreographed": uneven loads, pauses, misses
  - "not a tableau that comes alive — busy from the first frame"
  - "he is never still; the failures ride on the motion"
- **Effort shows:** trembling thighs, a squeak on the floor, "two or three separate pushes, not one smooth slide".
- **Real numbers:** heights, speeds ("80 km/h = 22 m per second"), distances ("impact 40 km away, so no blast arrives within 8 s").
- **Restraint on effects:**
  - "not much paint — an accent in the background"
  - "faintly luminous, illuminates nothing — if in doubt make it fainter"
  - transformations hidden inside a clap or spark ("the change is never seen")
  - an invisible force shown first through the room (objects slide, dust streams)
- **Real-world procedure:** for example, how an F1 driver gets in, or how a kick contacts the ball.

---

## 14. Style recipes

### 14.1 Animation looks (all relevant to a cartoon)
- **Feature-film anime (clean):**
  - realistic proportions with the eyes sized realistically
  - clean, closed, varying-weight lines
  - **3–5 hard-edged tones per surface** (base / mid / deep shadow / light / rim), never flat two-tone, never airbrushed
  - painted backgrounds at the same quality as the figure
- **Full animation, not limited:**
  - every frame drawn, no held drawings, no animating on twos, "no still image with a camera moving over it"
  - "she is never motionless; the world moves continuously"
- **Rough sketch anime:** lines overshoot and stay open, colour patches ignore the lines, a narrow loud palette, few frames with held drawings that wobble.
- **Painted 2D (gouache):** stepped motion, smear frames, paper tooth.
- **Stylised 3D with a painterly overlay:**
  - sculpted volume and real light
  - flat-brush texture, chunky planar shading with hard colour blocks
  - chromatic shadows; visible construction lines; paper grain
  - "high-end animated feature, no photoreal, no smooth CG plastic"
- **Restyle rule:** "only the medium and the person change, nothing else"; proportions, framing, actions and timing are identical to the source. "Every pixel drawn; if any part could pass for a photograph, the conversion failed. Character and world drawn in the same hand."

### 14.2 Live-action looks
- **Film eras:** sharp and hard 1992 American indie vs soft, faded, green-yellow, halation-heavy 1987 Hong Kong. Name each look's blacks, highlights, grain and cast.
- **Formats:**
  - broadcast TV vs cinema
  - VHS camcorder spec, CRT plus tape degradation
  - phone footage at distance
  - "soft, not slick" matte look
  - 90s multi-camera sitcom: high-key warm tungsten, soft fill from every side, flat theatrical staging
- **Named palette:** "bold colour in large clean fields, each area one strong colour, warm, greens pushed toward yellow, lifted warm blacks; not teal-and-orange, not desaturated".

---

## 15. Comedy toolkit
- **Deadpan staging around one wildly reacting character.** The absurd played completely straight: "extraordinary things are ordinary facts of this world".
- **Planned dead beat:**
  - "AND NOTHING HAPPENS — this pause is deliberate and must be there"
  - press → nothing → press harder → chaos
- **Speed contrast:** the stillest beat, then the fastest movement in the shot, then absolute stillness ("did she get it?").
- **Gags:**
  - unison head turn and hold
  - a cut-off line that dies in the mouth
  - a mouthed silent "whoa"
- **Structure:**
  - setup and payoff across shots (a sound now, its source later)
  - escalation chase where each shot adds a follower
  - the order of beats is fixed and stated
  - end on a reaction, not on an explanation
- **Ending:** the frame holds on the empty space or the frozen pose. Sitcom freeze frame plus sting.

---

## 16. Negatives and locks
- **Negatives grouped by failure category,** often 50–150 items. Phrase them as specific wrong outcomes ("the cup simply dropped", "the camera follows her out").
- **Rule-book version:** every rule has its own failure list, then a final BANS section as "<category> inversions".
- **POSITIVE LOCKS / CONSTRAINTS:** restate the essentials positively at the end.
- **"Every do has a never":** close the loophole you expect.

---

## 17. Video edits (v2v, Genjutsu, motion transfer)
- **Face-only swap:**
  - the source wins every conflict
  - outside the face, nothing changes
  - per-shot appearance anchors with source timecodes, including "no face visible — leave unchanged"
- **NO NEW LIGHT / NO NEW COLOUR — absolute:** the new face sits inside the existing grade, noise and blur. "Never sharper than the frame."
- **Coverings:**
  - don't reveal what was hidden
  - glasses, hands and objects stay in front
  - "new skin only where skin was visible"
- **Captions:** either protected as original image content, or removed and rebuilt.
- **Target binding:**
  - identify the target by outfit, position or prop
  - "don't reassign when the camera turns"
  - protect posters, screens and background faces
- **Drawn sources:** "redraw the features as a caricature in the same style; never paste a photo face"; protect the hatching and texture.
- **Character or species swap:**
  - region by region ("where the source shows a hand, that area is a paw")
  - translate the motion into species behaviour
  - identity holds when motion starts: "at the eruption, nobody reverts to the source"
- **Multiverse reuse:** keep only the camera path and geography from your own clip; change the rest.

---

## 18. Models and tools in use
| Job | Tool |
|---|---|
| Video | Seedance 2.0 / 2.5 (Higgsfield, Cinema Studio); draft then upscale |
| Video-to-video (swap, restyle, motion transfer) | Genjutsu |
| Photoreal people | Soul 2.0 + saved Character element |
| Location stills | Soul Cinema |
| Character sheets | Seedream 5.x (most consistent face and outfit), Nano Banana Pro |
| Text in images, posters | GPT Image 2 |
| Prompt writing, editing, games | Claude + skills + Higgsfield MCP; Katana presets |

---

## 19. How this studio applies it

| Method element | Where it lives here |
|---|---|
| LOCATION → CHARACTERS → SCENE | the `design` stage (plates → sheets → props), then `board` |
| Still-first, then image-to-video | the `stills` stage; `still:NN` as `start_frame` |
| Draft, then upscale the keeper | `[render] draft_first`; FINAL mode finalizes only QA passes |
| Cinedance block order | `studio/prompts.py`, built from `shorts/<id>/shots/NN.json` |
| Reference roles ("take ONLY…") | `references[].role` → `ROLE_TEXT` in the builder |
| Style looks (§14) | `library/styles/*.json`, one recipe per short |
| Dialogue and voice briefs (§10) | `shots/NN.json → dialogue` + `library/cast/<id> → voice`; native Seedance audio |
| Corrections and versions | `studio verdict … fail --correction` → V+1, the rule first in the prompt, logged in `library/lessons.md` |
| Tutorial / breakdown posts | `publish/breakdown.md` from the publisher |

Everything made here is original: the method is reused; other creators' prompts, characters and titles are not.
