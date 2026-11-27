# OI rigor review: working files

Start here. The table shows which version of each part is current. Older versions stay in the repo as the record of what was done. Never edit them in place: make a new versioned file instead.

## Current versions

| Part | Current | Status | Older versions |
|---|---|---|---|
| Method | [method/method_v1_2.md](method/method_v1_2.md) | Draft. Copied from the workbook Protocol tab, which wins where the two differ (one 27 Nov exception, noted in the file) | none in repo |
| Rubric | [rubric/rubric_v1_2_checks.md](rubric/rubric_v1_2_checks.md) | Draft, **not frozen**. Needs the human anchor rewrite and 3 expert ratings | [v1 anchors](rubric/rubric_v1_anchors.md), [v1.1](rubric/rubric_v1_1.md) ([evaluation](rubric/rubric_v1_1_evaluation.md), [critique](rubric/rubric_v1_1_critique.md)) |
| Exposure rule | [exposure_v1/exposure_rule_v1.md](exposure_v1/exposure_rule_v1.md) | Draft. Inputs **unconfirmed**; replacements provisional | none |
| Search protocol | [search/search_protocol_v1.md](search/search_protocol_v1.md) | Its scoring-plan section is superseded by method v1.2 | none |
| AI prompt | AI-P1.1 (built by `analysis/run_ai.py build-prompt`) | Not written. AI-P1.0 retired | AI-P1.0 (workbook AI_Prompt tab) |
| Workbook snapshot | [workbook/OI_scoring_workbook_v1_2_2026-11-09.xlsx](workbook/OI_scoring_workbook_v1_2_2026-11-09.xlsx) | Snapshot. The live sheet in Drive is the source of truth | none |

## Version history

| Version | Date | What changed | Notes |
|---|---|---|---|
| v1 | 28 Oct-1 Nov 2026 | Rubric v1 with anchors; AI pilot of 5 papers | [pilot_v1/](pilot_v1/) |
| v1.1 | 8 Nov 2026 | Review track, tighter NA rule, replication as a descriptor | [rubric/rubric_v1_1.md](rubric/rubric_v1_1.md) |
| v1.2 | 8-12 Nov 2026 | Factual checks scored by rule; LLM-assisted method with human validation; 20-source random validation set; agreement.py; pilot runs of S1 and S5; run_ai.py | [notes/notes_v1_2.md](notes/notes_v1_2.md) |
| v1.2.1 (draft) | 27 Nov 2026 | Validation-set exposure rule v1 (4 exposed sources, rule-based replacement); count corrections; run_ai.py and agreement.py fixes; repo reorganised into folders with version-named files | [notes/notes_v1_2_1.md](notes/notes_v1_2_1.md) |

## Next steps

The rubric freeze is the blocker: nothing downstream can start until the first two items are done.

- [ ] Rewrite anchors and checks (Anchor_Revision, Check_Items): Margaret or an instructor
- [ ] Recruit 3 outside experts and collect Expert_Review ratings: Vivian
- [ ] Write and freeze prompt AI-P1.1: Vivian (the scripted runner `analysis/run_ai.py` exists; test it against a real model)
- [ ] Run Search_Log S1-S8 (S1 and S5 pilot runs done 12 Nov); second screener on 20% plus Maybes: Tani
- [ ] Apply the exposure rule: confirm `exposure_v1/exposure_inputs.json`, get rater statements (Part A), re-run the audit, update the Protocol, Validation and Checks tabs ([workbook_changes_v1.md](exposure_v1/workbook_changes_v1.md)), and add the OSF section: Vivian, Tani and Gabe
- [ ] Team decisions before registration: indirect exposure, grey-for-grey replacement, the off-by-2 rule in `agreement.py` (see [notes_v1_2_1.md](notes/notes_v1_2_1.md))
- [ ] Register Protocol, rubric v1.2 and analysis plan on OSF, including the prior-exposure section: team
- [ ] Rater statement Part B on scoring day, then blind scoring of the 20 validation sources: Tani and Gabe
- [ ] Two AI runs, paste last, run agreement.py: Vivian
- [ ] Change workbook sharing from "anyone with link" to named editors: Vivian
- [x] Merge pull request #1 (done 12 Nov)
- [ ] Tell Tani about the method change and file RM 7: Vivian

## Running the scripts

- Agreement: `cd oi-review/analysis` then `python agreement.py Validation.csv` (more options in [method_v1_2.md](method/method_v1_2.md#running-the-analysis))
- AI runs: `cd oi-review/analysis` then `python run_ai.py --help`
- Exposure audit, from the repo root: `python oi-review/exposure_v1/exposure_audit.py --repo . --inputs oi-review/exposure_v1/exposure_inputs.json --out oi-review/exposure_v1/output`
- Searches: `cd oi-review/search` (see its [README](search/README.md))
