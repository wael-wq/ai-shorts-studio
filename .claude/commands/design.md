---
description: Design library assets on Higgsfield — a character (from your selfies or from text), a location plate, or a prop — for your approval.
argument-hint: cast <id> "<description or 'from my selfies'>" | location <id> "<description>" | prop <id> "<description>"
---
Showrunner task: design a library asset. Arguments: $ARGUMENTS

1. **Cast from selfies:** the photos must be in `library/cast/<id>/selfies/`. If they aren't, tell the user to put 2–5 clear photos there (front, 3/4, profile, plus a full body if possible), then stop.
2. Brief `art-director` with:
   - the asset, the description, and the style recipe (the user's choice, or the short's)
   - "2 candidates, estimate first, follow the character-design order and rubric"
3. Show the user both candidates (their paths) and the rubric notes.
   - **Approved:** set `"status": "approved"` in the asset's JSON.
   - **Rejected:** move it to `candidates/` and log the reason in `library/lessons.md`.
