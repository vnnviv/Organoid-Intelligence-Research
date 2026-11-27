# OI Review: v1.2.1 notes (27 Nov 2026)

27 Nov 2026 · draft, not yet agreed by the team

v1.2.1 keeps method and rubric v1.2. It adds a draft rule for validation sources exposed to AI output or to rubric development (`../exposure_v1/`), and corrects the docs. Earlier notes: [notes_v1_2.md](notes_v1_2.md).

## Changes

- **Repo reorganised.** Files are named by version and grouped in folders: `method/`, `rubric/`, `search/`, `analysis/`, `exposure_v1/`, `pilot_v1/`, `workbook/`, `notes/` and `pong-replication/`. `UPDATE_NOTES.md` became `notes/notes_v1_2.md` plus this file. The live checklist moved to [../README.md](../README.md#next-steps). Git history follows each file (`git log --follow`).

- **The validation set has more exposure than the notes said.** Four validation sources, not three, have AI scores in the public `../pilot_v1/pilot_scores_ai.csv`: Khajehnejad (8), Liu Braille (10), Kagan 2022 (14) and Jordan FinalSpark (17). Khajehnejad, Liu and Jordan are also cited in the eight anchor questions in `pilot_findings.md`. Kagan is not, because it was not read, but it is cited as a comparator in the Pong replication. Khajehnejad is the replication's target.
- **The 12 Nov swap proposal is withdrawn.** Swapping Khajehnejad and Liu for reserves 21 and 22 left Kagan and Jordan in the set. Reserve 21 is a review, so the split would also have changed from 14/6 to 13/7.
- **Draft exposure rule (E1-E6), applied by `../exposure_v1/exposure_audit.py`.** Each exposed source is replaced by the next unexposed reserve of the same track, in Protocol row 26 order. On the current, unconfirmed inputs this gives 8 → 22, 10 → 23, 14 → 25, 17 → 26, and keeps the 14/6 split. The result is provisional until the inputs and rater statements are in. The exposed sources stay in the main corpus with mandatory human verification.
- Still needed before registration:
  - Vivian confirms the locked AI-P1.0 papers and the full reading list in `../exposure_v1/exposure_inputs.json`.
  - Tani and Gabe complete `../exposure_v1/rater_exposure_statement_v1.md`.
  - Re-run the audit.
  - Edit Protocol rows 19, 22, 26 and 27, the Validation tab (columns K and L) and the Checks tab rows (`../exposure_v1/workbook_changes_v1.md`). Until then, ../method/method_v1_2.md is ahead of the workbook on rows 22 and 27.
  - Add `../exposure_v1/exposure_rule_v1.md` to the registration.
- Team decisions:
  - Indirect exposure. Do sources from the same company or group as an exposed paper count? Candidates are validation 9 (FinalSpark homepage), validations 11 and 12 (reported to be Cortical Labs/Kagan group; check authorship) and reserve 30 (CL1).
  - Grey literature. Should grey sources be replaced only by grey?
  - Off-by-2 rule. `agreement.py` codes the per-item rule as `off2 <= max(1, round(0.10*n))`, which allows 1 in 6 (17%) on review items, against the stated "at most 10%". Fix the code or the wording before registration.
- `run_ai.py`: the OpenAI path now sends `max_completion_tokens` and leaves out temperature for reasoning models, and logs what was sent. Still untested against a real model.
- `agreement.py`: the per-item table now says "always human-verified" for judgment and review items, so "AI-assisted" can't be read as auto-accept.

