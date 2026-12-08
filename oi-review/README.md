# OI rigor review: working files

Start here. The table shows which version of each part is current. A new version gets a new file; earlier files are in the git history.

## Current versions

| Part | File | Status |
|---|---|---|
| Method | [method/method_v1_2.md](method/method_v1_2.md) | Draft. The workbook Protocol tab wins where the two differ |
| Rubric | [rubric/rubric_v1_2_checks.md](rubric/rubric_v1_2_checks.md) (judgment anchors in [rubric_v1_1.md](rubric/rubric_v1_1.md)) | Draft, not frozen |
| Rubric revision | [rubric/rubric_v1_2_revision_packet.md](rubric/rubric_v1_2_revision_packet.md), [rubric/data_fixes_v1.md](rubric/data_fixes_v1.md) | Open problems and team decisions D1-D8, J1-J7 |
| Exposure rule | [exposure_v1/exposure_rule_v1.md](exposure_v1/exposure_rule_v1.md) | Draft; replacements provisional |
| Search protocol | [search/search_protocol_v1.md](search/search_protocol_v1.md) | Its scoring-plan section is superseded by method v1.2 |
| AI validation run | [analysis/validation_run_prep_v1.md](analysis/validation_run_prep_v1.md), [analysis/validation_sources_v1.csv](analysis/validation_sources_v1.csv) | Dry run passed with a mock model |
| OSF registration | [registration/osf_registration_draft_v1.md](registration/osf_registration_draft_v1.md) | Draft, not submitted |
| Manuscript | [manuscript/outline_v1.md](manuscript/outline_v1.md), [manuscript/methods_draft_v1.md](manuscript/methods_draft_v1.md) | Outline and first Methods draft |
| Workbook snapshot | [workbook/OI_scoring_workbook_v1_2_2026-11-09.xlsx](workbook/OI_scoring_workbook_v1_2_2026-11-09.xlsx) | Snapshot; the live sheet is the source of truth |

## Version history

| Version | Date | What changed | Notes |
|---|---|---|---|
| v1 | 28 Oct-1 Nov 2026 | Rubric v1; AI pilot of 5 papers | [pilot_v1/](pilot_v1/) |
| v1.1 | 8 Nov 2026 | Review track, tighter NA rule, replication as a descriptor | [rubric/rubric_v1_1.md](rubric/rubric_v1_1.md) |
| v1.2 | 8-12 Nov 2026 | Factual checks scored by rule; LLM-assisted method with human validation; 20-source validation set | [notes/notes_v1_2.md](notes/notes_v1_2.md) |
| v1.2.1 (draft) | 27 Nov 2026 | Validation-set exposure rule; fixes to run_ai.py and agreement.py | [notes/notes_v1_2_1.md](notes/notes_v1_2_1.md) |

## Next steps

Draft plan, not yet agreed by the team: rubric freeze 13 Jan, OSF registration 15 Jan, AI validation result 16 Feb, full draft 16 Apr, submission and preprint 28 May 2027.

- [ ] **Rubric freeze (13 Jan):** human rewrite of checks and judgment anchors; team decisions D1-D8; outside expert ratings; build and freeze prompt AI-P1.1
- [ ] **Registration (15 Jan):** finish the exposure rule and rater statements; settle J1-J7; fill the [TEAM]/[CONFIRM] markers in the OSF draft and register
- [ ] **AI validation (16 Feb):** collect the last 3 full texts; two AI runs (outputs kept private); blind human scoring of the 20 sources; run `agreement.py`
- [ ] **Search and main corpus:** choose the S1 string; run the remaining searches; screen 1,685 records; main-corpus scoring with a 15-20% blind audit
- [ ] **Manuscript (16 Apr):** pick PRISMA 2020 vs PRISMA-ScR; team read of the Methods draft

## Running the scripts

- Agreement: `cd oi-review/analysis` then `python agreement.py Validation.csv` (more options in [method_v1_2.md](method/method_v1_2.md#running-the-analysis))
- AI runs: `cd oi-review/analysis` then `python run_ai.py --help`
- Exposure audit, from the repo root: `python oi-review/exposure_v1/exposure_audit.py --repo . --inputs oi-review/exposure_v1/exposure_inputs.json --out oi-review/exposure_v1/output`
- Searches: `cd oi-review/search` (see its [README](search/README.md))
