# OI rigor review: working files

Start here. The table shows which version of each part is current. A new version gets a new file; earlier files are in the git history.

## Current versions

| Part | File | Status |
|---|---|---|
| Method | [method/method_v1_2.md](method/method_v1_2.md) | Draft. The workbook Protocol tab wins where the two differ |
| Rubric | [rubric/rubric_v1_2_checks.md](rubric/rubric_v1_2_checks.md) (judgment anchors in [rubric_v1_1.md](rubric/rubric_v1_1.md)) | Draft, not frozen. A restructured v2 is proposed, not yet agreed; no v2 file exists yet |
| Rubric revision | [rubric/rubric_v1_2_revision_packet.md](rubric/rubric_v1_2_revision_packet.md), [rubric/data_fixes_v1.md](rubric/data_fixes_v1.md) | Open problems and team decisions D1-D8, J1-J7 |
| Exposure rule | [exposure_v1/exposure_rule_v1.md](exposure_v1/exposure_rule_v1.md) | Draft; replacements provisional |
| Search protocol | [search/search_protocol_v1.md](search/search_protocol_v1.md) | Its scoring-plan section is superseded by method v1.2 |
| AI validation run | [analysis/validation_run_prep_v1.md](analysis/validation_run_prep_v1.md), [analysis/validation_sources_v1.csv](analysis/validation_sources_v1.csv) | Dry run passed with a mock model. Dates are proposed |
| Agreement tests | [analysis/test_agreement.py](analysis/test_agreement.py), [analysis/simulations/](analysis/simulations/README.md) | Tests pass; extra pass checks in `agreement.py` are proposed, not agreed |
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

**Proposed 2027 dates, not yet agreed by the whole team.** They replace the 4 Dec plan (freeze 13 Jan, registration 15 Jan, AI result 16 Feb, full draft 16 Apr, submission 28 May), which is dropped. The proposal is to move from rubric v1.2 to a restructured v2, using the expert feedback, before freezing. If the team keeps v1.2, the steps below stay the same.

| Proposed date | Step |
|---|---|
| 8 Jan | Team agrees on v2, the dates, and who writes the final wording |
| 29 Jan | v2 structure done |
| 1-19 Feb | Outside experts re-check it |
| 22 Feb-12 Mar | Rater training and pilot |
| 19 Mar at the earliest | Rubric freeze |
| 2 Apr | OSF registration |
| 5 Apr-14 May | Blind human scoring of the validation set |
| 28 May | AI validation result |
| 21 Jun-13 Aug | Main-corpus scoring |
| 29 Oct | Full paper |

- [ ] **Rubric freeze (19 Mar at the earliest):** final wording written by a person; team decisions D1-D8; outside expert ratings; rater training and pilot; build and freeze the AI prompt
- [ ] **Registration (2 Apr):** decide on the proposed extra pass checks in `agreement.py`; finish the exposure rule and rater statements; settle J1-J7; fill the [TEAM]/[CONFIRM] markers in the OSF draft and register
- [ ] **AI validation (28 May):** collect the last 3 full texts; two AI runs (outputs kept private); blind human scoring of the 20 sources; run `agreement.py`
- [ ] **Search and main corpus:** choose the S1 string; run the remaining searches; screen 1,685 records; main-corpus scoring with a 15-20% blind audit
- [ ] **Manuscript (29 Oct):** pick PRISMA 2020 vs PRISMA-ScR; team read of the Methods draft

## Running the scripts

- Agreement: `cd oi-review/analysis` then `python agreement.py Validation.csv` (more options in [method_v1_2.md](method/method_v1_2.md#running-the-analysis))
- Tests: `cd oi-review/analysis` then `python -m unittest test_agreement`
- AI runs: `cd oi-review/analysis` then `python run_ai.py --help`
- Exposure audit, from the repo root: `python oi-review/exposure_v1/exposure_audit.py --repo . --inputs oi-review/exposure_v1/exposure_inputs.json --out oi-review/exposure_v1/output`
- Searches: `cd oi-review/search` (see its [README](search/README.md))
