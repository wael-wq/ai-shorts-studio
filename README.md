# AI shorts studio

A **Claude Code** studio for making original cinematic AI shorts on **Higgsfield**: 9:16 shorts for social, or 16:9 trailer-style pieces. You talk to a **director**. It interviews you about your film, then runs a team of specialist agents through brief → design → board → stills → render → QA → edit, stopping at every decision that's yours.

- **The director interviews you first:** the idea and story, the look (photoreal, 3D, 2D, anime, stop-motion…), the length and aspect, the camera style, the lead, dialogue, sound and music, the render engine and the budget. It writes the film back to you as a recap before anything is made.
- **Still-first:** every shot starts from an approved still, so you spend video credits only on compositions you've already signed off.
- **Three render paths:** Higgsfield **Cinema Studio 4.0** (driven in Chrome, real camera, lens, palette and lighting controls), **Seedance 2.5** with native audio (via the Higgsfield connector), or **MAGI-2** one takes.
- **The drama is made in the edit:** a trailer playbook (letterbox, speed ramps, silence then the drop, sub booms, title cards, salvage cuts) turns three 5-second clips into something that feels like a film.
- **Gates and budget:** nothing is designed, rendered, spent or posted without your yes.

```
/director ─► intake interview ─[YOU: recap]─► creative-director ─[YOU: brief]─► art-director: design ─[YOU: assets]
          ─► director: board ─► art-director: stills ─[YOU: stills]─► prompt-engineer ─► render ─[YOU: credits]
          ─► qa-reviewer ⟲ ─► editor ─[YOU: cut]─► publisher ─► (you post)
```

## Quick start
```bash
git clone <this repo> && cd <repo>
claude                                   # start Claude Code in this folder
/director                                # the director asks about your film, step by step
/director "a lone traveller steps into a dust storm"   # or give it the idea up front
/produce 001                             # run the short to its next gate
/fix-shot 001 02 "the hood changes colour at 3s"
/status
```
The plain CLI (bookkeeping, prompt builds, lint, edit):
```bash
python -m studio status
python -m studio library
python -m studio lint 001
python -m studio prompt 001 03
python -m studio edit 001
```

## The team
| Agent | Model | Skills | Job |
|---|---|---|---|
| showrunner / **director's chair** (main session) | your session model | intake | interviews you, orchestrates, holds the gates and budget |
| creative-director | opus | short-form-story, style-recipes, ai-shot-design, film-craft, library | hook, logline, style, beats, dialogue |
| art-director | sonnet | character-design, ai-shot-design, film-craft, higgsfield-production, style-recipes, library | character sheets, location plates, props, scene stills |
| director | opus | cinedance-prompting, ai-shot-design, film-craft, style-recipes, library | shot JSON: blocking, optics, camera, timed action, light, sound |
| prompt-engineer | sonnet | cinedance-prompting, cinema-studio, film-craft, style-recipes | prompts and requests per engine; lessons; corrections |
| render-operator | sonnet | higgsfield-production, cinema-studio | quotes, renders, downloads, registers takes |
| qa-reviewer | opus | qa-checklist, library | contact sheets, transcripts, one correction per failure |
| editor | haiku | edit-publish, trailer-edit, exact-frame-props | the cut: structure, grade, speed ramps, music, loudness |
| publisher | haiku | edit-publish, film-craft | cover, caption, "how it was made" breakdown. Never posts. |

## Skills (`.claude/skills/`)
| Skill | What it teaches |
|---|---|
| `intake` | the director's question rounds and the story recap |
| `short-form-story` | hooks, beat timing, formats, the brief schema |
| `film-craft` | angle, lens, camera and lighting vocabulary, location realism, tactile inserts, series identity, the teaching-reel template, on-screen text |
| `ai-shot-design` | what AI video does well and badly, one idea per shot, still-first, test before long takes, character consistency, credit planning |
| `style-recipes` | 14 look recipes and how to write new ones |
| `character-design` | character sheets (from your photos or text), plates, props, stills |
| `cinedance-prompting` | block-structured shot prompts: first frame, timing, physics, light, sound, negatives |
| `cinema-studio` | driving Higgsfield Cinema Studio 4.0 in Chrome: references, picker names, costs, pitfalls |
| `higgsfield-production` | Higgsfield connector recipes: uploads, estimates, Seedance, MAGI-2, music |
| `qa-checklist` | the pass/fail rubric, corrections and lessons |
| `trailer-edit` | the edit playbook: structure, letterbox, speed ramps, music drops, salvage cuts |
| `exact-frame-props` | pixel-exact props built from a render frame |
| `edit-publish` | `studio edit`, loudness, and the publish package |
| `library` | the reusable canon: cast, locations, props, styles, lessons |

## Layout
```
CLAUDE.md               the showrunner playbook (pipeline, gates, delegation)
config/studio.toml      language, aspect, model ids, budget, edit options
library/                styles/ (14 recipes), lessons.md; your cast/, locations/, props/ stay local
shorts/NNN-slug/        short.json, shots/, stills/, prompts/, renders/, qa/, final/, publish/ (local, gitignored)
studio/                 the CLI (Python stdlib + ffmpeg)
.claude/                agents/ (8), skills/ (14), commands/ (/director /new-short /produce /design /fix-shot /status)
docs/method/            the cinedance prompting method notes
docs/setup/             suggested Claude Code settings (copy them yourself if you want them)
```

## Requirements
- [Claude Code](https://claude.com/claude-code), Python 3.11+, and ffmpeg/ffprobe on PATH.
- The Higgsfield connector in Claude, and a Higgsfield account with credits.
- For Cinema Studio renders: the Claude in Chrome extension, signed in to Higgsfield.
- Optional: a Python with `faster-whisper` (`[qa] whisper_python`), so QA can check spoken lines against the script.

## Rules the studio keeps
- **Original work only.** Genres and techniques are fair game; another creator's or film's prompts, characters, costumes, shots and scores are not.
- **Real people:** only you (from your own photos) and people who have agreed. No celebrities.
- **Spending and posting:** every credit spend is quoted and needs your yes in chat, and the studio never posts for you.
- Music you supply is your responsibility: commercial tracks will usually be flagged on social platforms.

## License
MIT. See `LICENSE`.
