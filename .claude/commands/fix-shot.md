---
description: Fix one shot from a note — correction, re-prompt, re-render, QA, re-select, re-edit.
argument-hint: <short> <NN> <what is wrong>
---
Showrunner task: fix one shot. Arguments: $ARGUMENTS

1. Turn the note into one CORRECTION (`cinedance-prompting` §6), then run:
   `python -m studio verdict <short> <NN> fail --note "user: …" --correction "…"`
2. Decide the kind of fix:
   - **Mouth only:** render-operator LIPSYNC.
   - **Staging or performance:** director (if the shot JSON needs rework) or prompt-engineer, then render-operator DRAFT for that shot (check the budget), then qa-reviewer.
   - **Wrong start composition:** art-director (that shot's still), then the steps above.
3. After a pass: render-operator FINAL. Then run `python -m studio edit <short>` and tell the user it's ready to watch.
