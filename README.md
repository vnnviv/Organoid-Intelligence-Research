# Rigor Review of Organoid Intelligence Research

Working files for a critical review of how rigorous organoid intelligence (OI) and biocomputing research is. 

## Overview

OI claims that living neurons can compute or learn, sometimes more efficiently than AI. A metascience review: instead of arguing for or against OI, we check how well the field's claims are supported. The questions are:

- Does each claim match the system that was actually tested (2D cultures vs organoids, whole brain vs organoid)?
- Are the controls, statistics and comparisons to AI fair?
- Do reviews and company pages keep the original authors' caveats, or drop them?
- Has anyone outside the original team reproduced the result?

## Where it stands (Jan 2027)

Method: LLM-assisted rigor appraisal, validated against blind human raters ([method_v1_2.md](oi-review/method/method_v1_2.md)). The rubric v1.2 draft splits items into factual checks scored by a fixed rule and judgment items with anchors ([rubric_v1_2_checks.md](oi-review/rubric/rubric_v1_2_checks.md)). It is being revised after feedback from outside experts. A restructured v2 is proposed but not yet agreed by the whole team, and nothing is frozen. The freeze is proposed for 19 March 2027 at the earliest. Current files and next steps are in [oi-review/README.md](oi-review/README.md).

## Plan

1. Revise the rubric (v2 proposed), get expert content-validity ratings, train raters, pilot it, and freeze it.
2. Pre-register on OSF.
3. Two AI models and two blind human raters score a 20-source validation set. `agreement.py` decides whether the AI is acceptable (non-inferiority margin of 0.15 on weighted kappa, paper-level bootstrap).
4. Main corpus: factual-check scores are auto-accepted only when both models agree and validation supports that item; everything else is checked by a person, plus a 15-20% blind audit.
5. Report item profiles, not single totals.

## Repository layout

```
README.md                  this page
oi-review/                 the rigor review (start at oi-review/README.md)
  README.md                current versions, version history, live checklist
  method/                  method_v1_2.md: validation design, acceptance and routing rules
  rubric/                  rubric_v1_1 (judgment anchors), rubric_v1_2_checks, revision packet, data fixes
  search/                  search_protocol_v1, review_sources, search scripts and run log
  analysis/                agreement.py and its tests, run_ai.py, synthetic test_data/, simulations/
  exposure_v1/             validation-set exposure rule v1 (draft): audit script, inputs, output, OSF text
  registration/            OSF registration draft (Generalized Systematic Review form)
  manuscript/              outline and Methods draft
  pilot_v1/                AI pilot of rubric v1 (1 Nov). Raters: do not open before scoring
  workbook/                dated snapshot of the live Google Sheets workbook
  notes/                   notes_v1_2, notes_v1_2_1: what changed in each version
pong-replication/          DQN Pong replication of Khajehnejad et al. (README, DEVIATIONS, code, results/)
```

Files are named by version (`_v1_2`), not by date. A new version gets a new file. See [oi-review/README.md](oi-review/README.md) for which version is current.
