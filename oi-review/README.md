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
| OSF registration | [registration/osf_registration_draft_v1.md](registration/osf_registration_draft_v1.md) | Draft, pre-filled 8 Dec. Not submitted. Needs team decisions and the frozen rubric | none |
| Rubric revision packet | [rubric/rubric_v1_2_revision_packet.md](rubric/rubric_v1_2_revision_packet.md) | 8 Dec. Problems and decisions for the human rewrite; no new anchor wording on purpose (audit C2) | none |
| AI validation run | [analysis/validation_run_prep_v1.md](analysis/validation_run_prep_v1.md), [analysis/validation_sources_v1.csv](analysis/validation_sources_v1.csv) | 8 Dec. Dry-run with a mock model passed; run-day steps; source list after provisional replacements | none |
| Manuscript | [manuscript/outline_v1.md](manuscript/outline_v1.md), [manuscript/methods_draft_v1.md](manuscript/methods_draft_v1.md) | 8 Dec. Methods and Results skeleton; first draft of M1, M2, M6-M8, M10-M11 with [TEAM]/[CONFIRM]/[REF] markers | none |
| Data fixes and open calls | [rubric/data_fixes_v1.md](rubric/data_fixes_v1.md) | 8 Dec. Clerical fixes done (and two cells to edit in the live sheet); judgment calls J1-J7 for the team; full-text collection status | none |
| Expert replies | [outreach/expert_reply_templates_v1.md](outreach/expert_reply_templates_v1.md) | 8 Dec. Drafts for yes / more info / no / thank-you; nothing sent | none |
| Workbook snapshot | [workbook/OI_scoring_workbook_v1_2_2026-11-09.xlsx](workbook/OI_scoring_workbook_v1_2_2026-11-09.xlsx) | Snapshot. The live sheet in Drive is the source of truth | none |

## Version history

| Version | Date | What changed | Notes |
|---|---|---|---|
| v1 | 28 Oct-1 Nov 2026 | Rubric v1 with anchors; AI pilot of 5 papers | [pilot_v1/](pilot_v1/) |
| v1.1 | 8 Nov 2026 | Review track, tighter NA rule, replication as a descriptor | [rubric/rubric_v1_1.md](rubric/rubric_v1_1.md) |
| v1.2 | 8-12 Nov 2026 | Factual checks scored by rule; LLM-assisted method with human validation; 20-source random validation set; agreement.py; pilot runs of S1 and S5; run_ai.py | [notes/notes_v1_2.md](notes/notes_v1_2.md) |
| v1.2.1 (draft) | 27 Nov 2026 | Validation-set exposure rule v1 (4 exposed sources, rule-based replacement); count corrections; run_ai.py and agreement.py fixes; repo reorganised into folders with version-named files | [notes/notes_v1_2_1.md](notes/notes_v1_2_1.md) |

## Next steps

Updated 8 Dec 2026. Dates are from the draft plan (not yet agreed by the team): rubric freeze 13 Jan, OSF 15 Jan, AI validation result 16 Feb, full draft 16 Apr, submission and preprint 28 May 2027.

The rubric freeze is still the blocker: nothing downstream can start until the first three items are done.

**Rubric freeze (13 Jan)**
- [ ] Rewrite checks and the 5 judgment anchors (Anchor_Revision, Check_Items), using the [revision packet](rubric/rubric_v1_2_revision_packet.md): reviser not yet confirmed (Margaret, an instructor, or Tani)
- [ ] Settle decisions D1-D8 in the revision packet, including the SR-on-grey-sources gap and the off-by-2 rule: team
- [ ] 3 outside experts rate items and checks (Expert_Review): Macleod asked 20 Nov, follow-up sent 8 Dec, no reply yet; experts 2 and 3 not yet asked: Vivian
- [ ] Check the Item_Evidence references (column F is all N): Vivian
- [ ] Build and freeze prompt AI-P1.1 with `run_ai.py build-prompt`; record its hash: Vivian

**Exposure rule and registration (15 Jan)**
- [x] Locked AI-P1.0 papers confirmed: Khajehnejad 2025, Liu 2025 Braille (8 Dec, PR #3)
- [x] Group reading list added from Notion (8 Dec, PR #4: Smirnova added, set unchanged)
- [ ] Rater statements Part A from Tani and Gabe (on hold), then mark `exposure_inputs.json` confirmed and re-run the audit
- [ ] Team decisions: indirect exposure, grey-for-grey replacement (4 Dec brief recommends "exclude none" plus a sensitivity analysis, and no grey-for-grey sub-rule)
- [ ] Update Protocol rows 19, 22, 26, 27 and the Validation and Checks tabs ([workbook_changes_v1.md](exposure_v1/workbook_changes_v1.md))
- [ ] Confirm the InsightAce report (val. 18) meets inclusion rule I3 with the text we actually have: only the public sales page is available (data_fixes J3)
- [ ] Decide whether val. 6 and 19 (also Cortical Labs authors) join the indirect-exposure candidates (data_fixes J1)
- [ ] Name the primary AI model for the delta test in GSRRF-57 (data_fixes J4)
- [ ] Fill the remaining [TEAM] and [CONFIRM] markers in the [OSF draft](registration/osf_registration_draft_v1.md) and register: team
- [ ] Change workbook sharing from "anyone with link" to named editors (both scoring workbooks still public as of 8 Dec): Vivian

**AI validation (16 Feb)**
- [x] Dry run of `run_ai.py` and `agreement.py` with a mock model (8 Dec)
- [x] `run_ai.py` fixed for current Claude models: no temperature, explicit effort, higher token limit (8 Dec)
- [x] Collect 17 of 20 full texts and freeze the FinalSpark snapshot (8 Dec; stored in the project files folder, not git; hashes in [validation_sources_v1.csv](analysis/validation_sources_v1.csv))
- [ ] Download val. 11, 12 and 19 in a browser (open access; links in [data_fixes_v1.md](rubric/data_fixes_v1.md#3-validation-full-texts-task-3)); check preprints for newer versions; archive the InsightAce page: Vivian
- [ ] Pick model 2 (different provider); smoke-test both real models on one source: Vivian
- [ ] Two AI runs, outputs kept private: Vivian
- [ ] Rater statement Part B, then blind scoring of the 20 sources and consensus: Tani and Gabe (about 15-20 h each, late January)
- [ ] Paste AI rows last, run `agreement.py`: Vivian

**Search and main corpus**
- [ ] Choose the S1 string; run S2-S4 and S6-S8; screen the 1,685 new records; second screener on 20% plus Maybes: Tani
- [ ] Main-corpus AI scoring, verification and 15-20% blind audit (after validation)

**Manuscript (16 Apr draft)**
- [ ] Pick PRISMA 2020 vs PRISMA-ScR ([outline](manuscript/outline_v1.md))
- [x] Draft Methods M1, M2, M6-M8, M10-M11 ([methods_draft_v1.md](manuscript/methods_draft_v1.md), 8 Dec)
- [ ] Team read of the methods draft; fill [TEAM]/[CONFIRM]; open and check every [REF]

**Housekeeping**
- [x] Merge pull requests #1, #2 (12 Nov) and #3 (8 Dec)
- [ ] Merge pull request #4 (reading list)
- [ ] Edit Check_Items G25 and G28 in the live sheet ([data_fixes_v1.md](rubric/data_fixes_v1.md)): Vivian
- [ ] Tell Tani about the method change and file RM 7: Vivian

## Running the scripts

- Agreement: `cd oi-review/analysis` then `python agreement.py Validation.csv` (more options in [method_v1_2.md](method/method_v1_2.md#running-the-analysis))
- AI runs: `cd oi-review/analysis` then `python run_ai.py --help`
- Exposure audit, from the repo root: `python oi-review/exposure_v1/exposure_audit.py --repo . --inputs oi-review/exposure_v1/exposure_inputs.json --out oi-review/exposure_v1/output`
- Searches: `cd oi-review/search` (see its [README](search/README.md))
