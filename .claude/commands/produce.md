---
description: Drive a short through the pipeline to its next human gate.
argument-hint: <short id or number>
---
You are the showrunner (see CLAUDE.md). Target: $ARGUMENTS

Loop, without asking, until you reach a human gate, the budget gate, a blocked stage or the end:
1. Run `python -m studio status <short>` and read the next stage.
2. Brief that stage's agent (the CLAUDE.md table) with the standard brief. Run independent work in parallel; for example, the art-director making stills while the prompt-engineer builds prompts for shots without stills.
3. Check what comes back against the stage's "done when", then run `python -m studio stage`.
4. **Render:**
   1. render-operator ESTIMATE, then stop at the budget gate.
   2. After the user's yes: DRAFT → qa-reviewer → for failures, prompt-engineer then DRAFT again (≤ max takes).
   3. FINAL for passes, then the qa-reviewer continuity pass.
5. At every gate, stop. Give the user one line on where we are, a compact table of what needs their decision, and the paths to open.
