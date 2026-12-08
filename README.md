# Rigor Review of Organoid Intelligence Research

Working files for a critical review of how rigorous organoid intelligence (OI) and biocomputing research is. A separate Pong replication tests one paper's claim directly: see [pong-replication/](pong-replication/README.md).

## Overview

OI claims that living neurons can compute or learn, sometimes more efficiently than AI. Our group first planned an argumentative paper. About a month ago we changed it to a metascience review: instead of arguing for or against OI, we check how well the field's claims are supported. The questions are:

- Does each claim match the system that was actually tested (2D cultures vs organoids, whole brain vs organoid)?
- Are the controls, statistics and comparisons to AI fair?
- Do reviews and company pages keep the original authors' caveats, or drop them?
- Has anyone outside the original team reproduced the result?

## Where it stands (8 Dec 2026)

Method: LLM-assisted rigor appraisal, validated against blind human raters. Details in [method_v1_2.md](oi-review/method/method_v1_2.md). The live checklist with dates is in [oi-review/README.md](oi-review/README.md#next-steps). Since 27 Nov: the exposure inputs are confirmed except the rater statements; drafts of the OSF registration, a rubric revision packet, a manuscript outline and an AI-run guide are in the repo; `run_ai.py` now works with current Claude models (dry run only).

Done:
- Rubric v1.1 (review-track items, tighter NA rule) and a v1.2 draft that splits items into factual checks scored by a fixed rule and judgment items with anchors ([rubric_v1_2_checks.md](oi-review/rubric/rubric_v1_2_checks.md)).
- Reproducible search strings (Search_Log tab), 20-source random validation set, pre-set acceptance rule, and the analysis script ([agreement.py](oi-review/analysis/agreement.py)), tested on synthetic data.
- An AI pilot (1 Nov) that scored five papers (`oi-review/pilot_v1/`). Khajehnejad and Liu were read in full text, Jordan through a summary tool, Smirnova from its first 100k characters, and Kagan 2022 from team notes only. It is a diagnostic, not data, and its scores are not used. Four of these papers are validation sources, and a draft exposure rule replaces them (see below).
- Pilot runs of PubMed S1 and arXiv S5 (12 Nov): 1,685 new records to screen. The scripted AI runner `run_ai.py` is built but has only been tested with a mock model.

Not done:
- Human revision of the anchors and checks, and ratings from 3 outside experts. Then freeze v1.2.
- Choosing the S1 string; Scopus or Web of Science; S2-S4 and S6-S8 (S1 and S5 were run on 12 Nov as a pilot); screening the 1,685 records; second screener on 20%; citation chaining.
- Applying the validation-set exposure rule (`oi-review/exposure_v1/`, draft): get rater exposure statements (the other inputs were confirmed 8 Dec), re-run the audit, and record the final 20 sources in the Protocol. All of this before registration.
- Blind human scoring of the 20 validation sources (Tani and Gabe) and the two AI runs.
- OSF pre-registration, before any validation scores exist.

## Plan

1. Human rewrite of anchors and checks; expert content-validity ratings; freeze rubric v1.2 and prompt AI-P1.1.
2. Apply the exposure rule and collect rater exposure statements, then pre-register on OSF, including the prior-exposure section.
3. Two AI models and two blind human raters score the 20 validation sources. `agreement.py` decides whether the AI is acceptable, using a non-inferiority margin of 0.15 on weighted kappa with a paper-level bootstrap.
4. Main corpus: factual-check scores are auto-accepted only when both models agree and validation supports that item; every other score is verified by a person. A blind human audit of 15-20% checks the result.
5. Report item profiles, not single totals.

## Repository layout

```
README.md                  this page
oi-review/                 the rigor review (start at oi-review/README.md)
  README.md                current versions, version history, live checklist
  method/                  method_v1_2.md: validation design, acceptance and routing rules
  rubric/                  rubric_v1_anchors, rubric_v1_1 (+ evaluation, critique), rubric_v1_2_checks
  search/                  search_protocol_v1, review_sources, search scripts and run log
  analysis/                agreement.py, run_ai.py, synthetic test_data/
  exposure_v1/             validation-set exposure rule v1 (draft): audit script, inputs, output, OSF text
  registration/            OSF registration draft (Generalized Systematic Review form)
  manuscript/              manuscript outline
  pilot_v1/                AI pilot of rubric v1 (1 Nov). Raters: do not open before scoring
  workbook/                dated snapshot of the live Google Sheets workbook
  notes/                   notes_v1_2, notes_v1_2_1: what changed in each version
pong-replication/          DQN Pong replication of Khajehnejad et al. (README, DEVIATIONS, code, results/)
```

Files are named by version (`_v1_2`), not by date or "update". A new version gets a new file, and the old one stays as the record. See [oi-review/README.md](oi-review/README.md) for which version is current.
