---
name: style-recipes
description: The style recipe library (library/styles/*.json) — what each recipe controls, how to choose one for a story, how recipes flow into prompts and stills, and how to write a new recipe that holds across shots. Load when choosing, applying or creating a style.
---
# Style recipes

A recipe is the **only** place style text lives. `python -m studio prompt` injects it into every shot:
- `look` goes in the header
- `medium`, `motion` and `palette` go in the STYLE block
- `not` and `negative` go in the NEGATIVE block

The art-director applies the same recipe to sheets (`sheet_style`) and stills, so the images and the video match.

## Fields
| Field | Write it as |
|---|---|
| `look` | one dense sentence: medium + capture device or lens + surface qualities + light character |
| `medium` | what everything is *made of* in this world, and the one rule that keeps it consistent |
| `motion` | how things move: frame rate feel (on twos, real time), smears, holds, camera behaviour |
| `palette` | the colour logic, including what is forbidden |
| `not` | the styles it must never slide into, as `NOT …` |
| `negative` | optional extra negative groups, e.g. `{"style": "…"}` |
| `music` | true only if this style's shorts usually carry music |
| `best_for`, `sheet_style` | guidance for the creative-director and art-director |

## Choosing a style
| Story | Good recipes |
|---|---|
| Grounded drama, creator-as-star | `cinematic-photoreal`, `faded-87-film` |
| Fable, emotional | `painted-2d-gouache`, `stylised-3d-painterly` |
| Action, epic | `feature-anime` |
| Chaotic comedy, music | `rough-sketch-anime`, `paper-collage` |
| Toy-like comedy, series | `stop-motion-clay`, `toy-brick` |
| Magic in the real world | `mixed-media-2d-live` |
| Sitcom, talking animal | `sitcom-90s` |
| Found footage, nostalgia | `vhs-camcorder`, `phone-footage` |
| Quirky, colour-blocked | `bold-storybook` |

## Keeping a style from drifting
- **Restyles and drawn styles:** "every pixel is drawn; if any part could pass for a photograph, it failed". The character and the world are made by the same hand.
- **Painted backdrops** stay painted when the camera moves.
- **Mixed media:** say exactly which pixels are stylised (body, hair, clothes) and that everything they touch stays real.
- **Motion is part of the style.** Stepped motion is what stops 2D from looking like glossy AI animation.

## Writing a new recipe
1. Copy the closest recipe to `library/styles/<new-id>.json` and rewrite every field in your own words.
2. Name techniques, not other people's titles or characters. Brand names never go in a recipe.
3. Test it with one 4–5 s shot before any full short uses it. Record the result in `library/lessons.md`.
