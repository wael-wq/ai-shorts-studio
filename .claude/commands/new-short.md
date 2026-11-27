---
description: Start a new short — the director interviews you first (idea, look, length, camera, story), then briefs it to the brief gate.
argument-hint: "[idea]"
---
Showrunner task: a new short. Idea (may be empty): $ARGUMENTS

1. Load the `intake` skill and run the interview: Round 0 (the idea, if missing), then Rounds 1-3, asking only what isn't already answered. Use `AskUserQuestion` for the choices.
2. Write the **story recap** and wait for the user's confirmation. Change it until they say yes.
3. Run `python -m studio library` to see what can be reused.
4. Brief `creative-director` with the confirmed recap, all the intake answers, and "reuse approved library assets first". It creates the short (`python -m studio new …`) and stores the answers in `short.json` under `intake`.
5. Check the returned brief against the self-check in `short-form-story` and `ai-shot-design`. Then stop at the **brief gate** and show:
   - one line: the hook and logline
   - a table: shot · seconds · what happens · dialogue or sound
   - the style recipe, and the render engine with the camera style
   - the new assets to design
   - a credit estimate against the balance and the user's cap
