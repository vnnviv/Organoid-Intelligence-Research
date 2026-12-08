# Manuscript outline v1: Methods and Results skeletons (draft, 8 Dec 2026)

Target: full draft 16 Apr 2027, submission and preprint 28 May 2027 (draft plan, not yet agreed by the team). This is a skeleton: headings, what each part must say, and where the content already lives. Most of the Methods can be written now from the registration draft; the Results can only be filled after the validation (16 Feb) and main-corpus scoring.

**Reporting guideline (decide before writing).** The critique (`../rubric/rubric_v1_1_critique.md`, row 16) left PRISMA 2020 vs PRISMA-ScR open. My suggestion: PRISMA 2020 for the review, because we appraise every source with a tool (PRISMA-ScR assumes appraisal is optional), with a table of items that don't apply; GRRAS for the rater study; and check whether RAISE (guidance on AI in evidence synthesis) is the right citation for the AI part. Write the Methods in the same order as the registration so a reviewer can compare them.

## Methods

| Section | Must say | Source in repo | Ready to write now? |
|---|---|---|---|
| M1 Design and registration | Metascience review with a nested validation study; OSF DOI and date; what happened before registration (pilot search, screening, AI pilot) | `registration/osf_registration_draft_v1.md` GSRRF-5 to -7 | Yes, except DOI |
| M2 Eligibility | I1-I4, E1-E8, context codes C1-C4; selection by claim, not quality | Protocol tab; GSRRF-24 | Yes |
| M3 Search | S1-S8 strings and dates; pilot Q1-Q8 reported as pilot; citation chaining; grey literature archiving | Search_Log; `search/`; GSRRF-21 to -32 | After S2-S8 are run |
| M4 Screening | One screener + 20% second screener + all Maybes; kappa; full-text check | GSRRF-33 to -40 | After screening |
| M5 Rubric development | v1 → v1.1 → v1.2; why rule items became factual checks; human anchor revision; expert content validity (I-CVI, S-CVI/Ave); Item_Evidence | `rubric/`, `notes/`, Expert_Review | After the freeze |
| M6 Validation study | 20 sources, random draw and seed; exposure rule and replacements; two blind raters (who they are); two LLMs (exact IDs, settings, prompt hash, no tools); order of steps; acceptance rule and margin rationale | `method/method_v1_2.md`, `exposure_v1/`, `analysis/run_ai.py` | Mostly yes |
| M7 Main-corpus appraisal | Routing rules; human verification at cited location; blind audit 15-20% and withdrawal rule | method v1.2 "Main-corpus routing" | Yes |
| M8 Analysis | Item profiles; domains; rank-based tiers; exploratory most-discriminating item with leave-one-out; COI comparisons with exact tests; sensitivity analyses | GSRRF-56, -62 | Yes |
| M9 Deviations | Table of every change after registration with date, reason and effect (Willroth & Atherton format) | Protocol change log | Fill as you go |
| M10 Reflexivity and roles | Team's prior views; who ran the AI (not a rater); CRediT | GSRRF-4, -19 | Yes |
| M11 Data and code | Repo + OSF, commit hash, what is shared | GSRRF-64 | Yes |

## Results

Each block names the table or figure and the script or tab that produces it, so filling the draft is mostly pasting outputs.

| Section | Content | Table / figure | Produced by |
|---|---|---|---|
| R1 Search and selection | Records per source, duplicates, exclusions by code, Includes by track; second-screener kappa | Fig 1 PRISMA flow; Table S1 exclusions | Flow tab |
| R2 Rubric content validity | I-CVI per item, S-CVI/Ave, what the experts changed | Table 1 | Expert_Review |
| R3 Validation of AI-assisted appraisal | Human-human κw; AI-human κw per model; delta with 95% CI and the verdict; AC2 sensitivity; per-item exact agreement and off-by-2; per-check sensitivity/specificity with Wilson CIs; U rates | Table 2 (items), Table S2 (checks), Fig 2 (delta with CI against the −0.15 margin) | `agreement.py Validation.csv`, `agreement.py --checks Checks.csv` |
| R4 How the main corpus was scored | Share auto-accepted vs human-verified per item; audit agreement with CI; whether auto-accept was withdrawn | Table 3 | AI_Scoring tab |
| R5 Corpus description | Sources by year, track, system (2D / organoid / other), COI, peer-review status | Table 4 | Scoring, Scoring_Reviews |
| R6 Empirical item profiles (main finding) | Distribution of 0/1/2/NA per item; which items fail most; domain scores | Fig 3 (stacked bars per item); Table S3 per-source profiles | Scoring tab |
| R7 Comparisons and energy claims | CF and EA in detail: how many claim superiority to AI, how many ran a comparator, how many measured whole-system energy | Table 5 | Checks answers CF1-5, EA1-3 |
| R8 Claims | Claim tags (demonstrated → aspirational) by source type; system mismatch (SM) cases | Fig 4 | Claims tab |
| R9 Reviews and grey sources | PS, HR, MP, SR, CC profiles; caveat loss from primary to secondary | Table 6 | Scoring_Reviews |
| R10 Exploratory | Rank-based tiers; most discriminating item with leave-one-out; COI vs scores | Table S4 | Analysis tab + exact tests |
| R11 Sensitivity | Exposure, indirect exposure, drop-one-item, alternative weights | Table S5 | `agreement.py` options, Analysis |

## If the validation result is not "non-inferior"

Write R3 so it works for all three verdicts. If inconclusive or inferior, humans score the main corpus, R4 becomes "human scoring and agreement", and the AI result is reported as exploratory. Decide now who scores ~20+ more sources in that case and how long it takes, because it moves the 16 Apr draft date.

## Discussion headings (placeholders)

1. What the field's evidence does and doesn't support. 2. Where AI-assisted appraisal helped and where it didn't. 3. A fair-comparison framework for biological vs AI efficiency claims (same task, same metric, full energy accounting, measured not projected). 4. Limitations: student raters as reference standard; small validation set; pilot corpus vs reproducible search; publication and indexing bias; the rubric scores reporting and justification, not whether the science is right. 5. Recommendations for authors and reviewers.
