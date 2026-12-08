# Rubric and validation data: clerical fixes and open judgment calls (8 Dec 2026)

This file covers two things. Part 1 is clerical errors: places where the files disagree with each other or with the method, with only one right answer. I fixed those in the repo, and the live workbook needs the same edits. Part 2 is judgment calls that change what gets scored, so they go to the team. Neither part writes anchor or check wording (audit issue C2: that rewrite has to be done by a person).

## 1. Clerical fixes

### Done in this PR

| # | Where | What was wrong | Fix |
|---|---|---|---|
| F1 | `rubric_v1_2_checks.md`, SR3 row and empirical CC row | The "Rule" cell of SR3 held the CC routing sentence ("Scored directly by two AI models; a human verifies every CC score..."). The empirical CC row said "disagreements go to a human", which contradicts method v1.2 (every judgment score is checked by a person) | Sentence moved to the empirical CC row; SR3 rule cell left blank (the SR rule is on the SR1 row, like every other multi-check item). Revision packet problems 2 and 3 |
| F2 | `analysis/validation_sources_v1.csv` | Val. 2, 4 and 6 were labelled "PMC full text", but the PMC records are preprints (bioRxiv, bioRxiv and arXiv). For val. 4 a version of record exists (Cell Reports 2026), and protocol says score that | Access notes corrected; val. 4 points to the Cell Reports version |
| F3 | `analysis/validation_sources_v1.csv` | Version, date and SHA-256 columns were empty | Filled for the 17 texts collected on 8 Dec (marked provisional until registration) |
| F4 | `analysis/validation_run_prep_v1.md` | It told people to use `pdftotext -layout`. That pads text with spaces, which pushed val. 16 and 20 past the 180,000-character cut in `run_ai.py`, cutting into their methods, while humans would read the whole paper | Now says plain `pdftotext`; all collected texts are under 170,000 characters |

### Still to do in the live workbook (Drive)

The repo has a 9 Nov snapshot of the workbook, which I didn't edit, because it's the record of that date. The live sheet is the source of truth, so it needs the same edits by hand:

| Tab | Cell | Change |
|---|---|---|
| Check_Items | G28 (SR3 row, "Rule" column) | Clear it |
| Check_Items | G25 (empirical CC row, "Rule" column) | Replace "Scored directly. Two AI models; disagreements go to a human." with "Scored directly by two AI models; a human verifies every CC score at its cited location (CC is never auto-accepted). Model disagreements are marked for closer reading." |

Row numbers are from the 9 Nov snapshot. Check them against the live sheet first, in case rows were added since.

I also checked the Expert_Review formulas (I-CVI, clarity share, S-CVI/Ave and the decision rule). They match the stated rule (Lynn 1986; Polit & Beck 2006). The rating sheet sent to Macleod on 20 Nov (`OI_Rubric_Expert_Review_v1.2.xlsx`) doesn't have the SR3 error: its SR rule text is correct.

## 2. Judgment calls for the team

The first ten are already in the [revision packet](rubric_v1_2_revision_packet.md) as D1-D8. Items J1-J7 are new from today.

| # | Issue | Why it matters | Options (labels, not wording) |
|---|---|---|---|
| J1 | **More Cortical Labs sources in the validation set.** Val. 6 (Patel et al., arXiv 2509.23896) and val. 19 (Alam El Din et al., Commun Biol 2025) both have Brett Kagan and other Cortical Labs authors. Only val. 11 and 12 are in `exposure_inputs.json` as indirect candidates | If the team picks "exclude all indirect", 5 sources change, not 3 (6, 9, 11, 12, 19: 2 empirical, 3 review/grey). That uses up 2 of the 6 empirical reserves and needs 3 review/grey reserves, but only 21, 24 and 30 exist, and 30 is itself Cortical Labs. If the pick is "exclude none plus sensitivity", the sensitivity analysis should drop all five | Add 6 and 19 to the indirect candidates list / decide authorship isn't exposure at all |
| J2 | **Val. 8 has a version of record.** Iannello et al. appeared in *Neural Information Processing* (ICONIP proceedings, Springer) as well as arXiv v2. Protocol says score the version of record | The Springer version is probably paywalled. Scoring arXiv v2 needs a recorded reason | Get the Springer PDF through the library / score arXiv v2 and log it as a deviation |
| J3 | **Val. 18 (InsightAce).** Only the public report page is available: a sales summary of a 170-page paid report. It has claims (OI is "energy-efficient", organoids "mimic... learning, memory and decision-making") but no evidence, citations or numbers apart from a 16.3% growth rate. It was also updated on 18 Dec 2025, so it can change | Decides rule I3. If it stays, it must be scored from a frozen copy | Keep and score the public page (archive it first) / exclude under I3 and replace with the next review/grey reserve |
| J4 | **Which AI model is primary.** `agreement.py` computes the primary delta with AI model 1 only. The method and registration say "two LLMs" but never say which one counts | Without this, a reader can't rule out that the model was picked after seeing results | Name model 1 (Claude) as primary in GSRRF-57 / pre-specify the mean of the two models |
| J5 | **Domain groupings.** The registration and outline mention Design, Comparison and Reporting domains, but no file says which items go in which | They're used for reporting (M8) | Agree a mapping before registration (the methods draft guesses one, marked [CONFIRM]) |
| J6 | **What the experts are rating.** The sheet Macleod has (and the one the 31 new experts would get) shows the AI-drafted v1.2 anchors and checks, before the human rewrite. The revision packet says experts should rate the revised text | Ratings on the old wording may not carry over once the reviser changes checks. With the 13 Jan freeze, the rewrite can't come before the expert ratings | Keep the current sheet and report that ratings were on the pre-revision draft, plus a quick clarity re-check of changed items / hold the sheet until the rewrite (slips the freeze) |
| J7 | **Indirect exposure through the reading list.** Val. 15 (Smirnova, Pantoja & Hartung 2023, ALTEX) has the same first author as the reading-list item (Smirnova et al. 2023, *Frontiers in Science*). The audit alias points to the Frontiers paper, so val. 15 is correctly not flagged under E4, but it's the same group | Only matters if the team counts group overlap as exposure | Same decision as J1 |

## 3. Validation full texts (task 3)

17 of 20 collected on 8 Dec and stored outside git in the project files folder (`oi-review/validation_texts/`, with PDFs and a manifest of versions and SHA-256 hashes). The three still missing are all open access but blocked automated download. They take a minute each in a browser:

- Val. 11: Habibollahi et al. 2023, *Nat Commun* 14:5287, https://doi.org/10.1038/s41467-023-41020-3
- Val. 12: Kagan et al. 2023, *Biotechnol Adv* 68:108233, https://doi.org/10.1016/j.biotechadv.2023.108233 (if the Elsevier version isn't open, use the PMC author manuscript PMC7615149 and log it)
- Val. 19: Alam El Din et al. 2025, *Commun Biol* 8:1237, https://doi.org/10.1038/s42003-025-08632-5

Notes:
- **Val. 9 (FinalSpark)** is frozen from the 23 Oct 2026 Wayback capture (`20261023025941`). The page is short: 2,564 characters after removing navigation, just above the 2,000-character floor in `run_ai.py`. It is all marketing claims (the brain's 20 W, "outperforming by far... any human-made computing devices", no measurements). That makes it a clean test of HR, MP and CC, but SR can only be 0 or NA (D2).
- **Val. 18 (InsightAce)**: I saved the public page as it was on 8 Dec. It has not been archived in the Wayback Machine yet, so it's worth pressing "Save Page Now" on web.archive.org for that URL so there's a public, dated copy (see J3).
- **Preprint versions**: the bioRxiv texts are v1. Before the freeze, check each source for a newer version or a journal version (val. 1, 2, 10, 13, 16, 20; arXiv val. 3, 7, 17).
- Except val. 9 and 18, which had to be read to freeze them, I only checked the first page and length of each text. I'm not a rater, but this keeps anything I'd have to report as exposure to a minimum.
