# DRAFT for OSF registration: Prior exposure and validation-set replacement

*Status: draft for team review. **The replacement list below is provisional.** It is final only once (1) Vivian has confirmed the locked-file papers and the full reading list in `exposure_inputs.json`, (2) Tani and Gabe have both returned the exposure statement, and (3) `exposure_audit.py` has been re-run on those inputs. All three happen **before** registration. The set is frozen at registration. Items marked [CONFIRM] need checking. This section replaces the current "Registration timing" statement (Protocol row 27), which undercounts the exposure.*

## What was done before registration

- Searching: pilot paper-index queries Q1–Q8, and pilot runs of PubMed S1 and arXiv S5 on 12 Nov 2026. Title/abstract screening was also done.
- On 1 Nov 2026 we ran an AI pilot of rubric v1, committed to the public GitHub repo that day as `oi-review/pilot_v1/pilot_scores_ai.csv` (commit 07fba45). The prompt was not AI-P1.1. The pilot produced item scores for five sources:

  | Source | Items answered | How the AI read it |
  |---|---|---|
  | Khajehnejad et al. | 9 (8 scored, 1 NA) | full text |
  | Liu et al., Braille | 9 | full text |
  | Jordan et al., FinalSpark | 9 (8 scored, 1 NA) | through a summary tool |
  | Kagan et al. 2022, DishBrain | 6 (4 scored, 2 NA) | team notes only; the paper was not read |
  | Smirnova et al. 2023, roadmap | 4 | first 100k characters |

  These scores are not used as data.
- Two sources were scored under the retired prompt AI-P1.0 and are held in a private locked file: Khajehnejad et al. 2025 and Liu et al. 2025 (Braille), confirmed 8 Dec 2026. Protocol row 25 says they will be re-scored, so they are corpus sources and may be in the validation set.
- The pilot write-up (`../pilot_v1/pilot_findings.md`) used Khajehnejad, Liu, Jordan and Smirnova to frame its eight anchor questions, and the human anchor revision responds to those questions. Kagan 2022 is listed there only as not read.
- The 1 Nov scoring plan (`../search/search_protocol_v1.md`) proposed a blind human pilot on the four AI-pilot papers. [CONFIRM whether it was carried out, and by whom. If Tani or Gabe scored those papers, that is also covered by E6.]
- Khajehnejad, Liu and Smirnova (the 2023 roadmap) are on the group reading list [CONFIRM full list]. Khajehnejad et al. is the target of the team's DQN Pong replication, and that replication cites Kagan et al.'s controls as a comparator.

## Why this matters

The validation study uses the two blind human raters as the reference standard and the AI as the index test. A rater who has seen AI output for a source is not blind to the index test. QUADAS-2 asks: "Were the reference standard results interpreted without knowledge of the results of the index test?"

Choi et al. (EMNLP 2024) report annotator–LLM agreement (Cohen's κ, as percentages). It averaged 43.9% when expert annotators worked without LLM suggestions and 71.5% when they were shown them. That shift is larger than our non-inferiority margin of 0.15.

Sources used to frame the anchor questions are also not held-out test data for the revised rubric.

## Rule (set before registration and before any validation scores)

A validation source is **exposed** if any of these holds:
- **E1**: it has AI pilot scores in the public file.
- **E2**: it is in the AI-P1.0 locked file.
- **E3**: it is cited in the anchor questions of `pilot_findings.md`.
- **E4**: it is on the group reading list or was discussed at a sync.
- **E5**: it is the target of, or a cited comparator in, the team's own replication.
- **E6**: a rater declares prior exposure on the exposure statement.

Each exposed source is replaced by the next unexposed reserve of the same track (Empirical vs Review/grey), in the pre-set reserve order of Protocol row 26. The 14 empirical / 6 review-grey split is kept. `exposure_audit.py` applies the rule, and its output is attached to this registration.

Result on the current (unconfirmed) inputs:

| Out | Rules hit | In |
|---|---|---|
| Khajehnejad et al. 2025 (val. 8) | E1, E2, E3, E4, E5 | Reserve 22: From neurons to computation: biological reservoir computing for pattern recognition |
| Liu et al., Braille (val. 10) | E1, E2, E3, E4 | Reserve 23: Long-term potentiation and closed-loop learning in paired brain organoids |
| Kagan et al. 2022 (val. 14) | E1, E5 | Reserve 25: Engineered biological neuronal networks as basic logic operators |
| Jordan et al. 2024 (val. 17) | E1, E3 | Reserve 26: Embodied Neurocomputation |

The 12 Nov 2026 proposal to swap only Khajehnejad and Liu for reserves 21 and 22 is withdrawn. It left Kagan and Jordan in the set, and because reserve 21 is a review it changed the split to 13/7.

## Team decisions to settle before registration

The rule does not cover indirect exposure: a source from the same company or group as an exposed paper. The team should decide either "exclude none" or "exclude all of the following", and write that down:
- Validation 9 (FinalSpark homepage), the same company as Jordan et al.
- Validations 6, 11, 12 and 19, which have Cortical Labs/DishBrain authors, the same group as Kagan (authorship checked Dec 2026 and 2 Jan 2027).
- Validation 15 (Smirnova et al. 2023, ALTEX) and validation 19, which share author Lena Smirnova with the reading-list roadmap.
- Reserve 30 (Cortical Labs CL1 page).

If review/grey sources are replaced, the combined track rule gives reserve 21 and then 24, both reviews. Only reserve 30 is grey. If the team wants grey replaced only by grey, that sub-rule has to be written down now.

Only six empirical reserves exist (22, 23, 25, 26, 28, 29). If more than six empirical sources turn out to be exposed, the set cannot keep 14 empirical, and the team must decide whether to draw further sources with the same seed.

## What happens to the exposed sources

They stay in the main corpus, and every score for them goes to human verification whatever the auto-accept rules say. [Team decision] Tani and Gabe may also score them as a labelled "exposed set". It would be reported descriptively (n = 4) and never pooled with the 20 validation sources.

## Rater blinding

Before registration, each rater completes Part A of a written exposure statement covering:
- whether they have opened `pilot_scores_ai.csv` or `pilot_findings.md`;
- whether they have seen AI output for, scored, or discussed how to score any of the original 20 sources or reserves 21–30.

Those declarations trigger rule E6. Having read a paper's content is recorded but does not trigger replacement. The audit is re-run before the set is registered.

On the day scoring starts, each rater completes Part B, a short re-attestation. If Part B reveals an exposure, or one is found later, the set stays as registered. The exposure is reported in a Willroth & Atherton deviation table with its timing, and that source is analysed with and without it as a sensitivity check.

Reporting follows GRRAS items 8 (rating process, including blinding), 9 (independence) and 12 (rater characteristics).

AI runs use `run_ai.py`, which sends the source text only, with no web or tool access. The models cannot retrieve the public pilot file during scoring.

## Residual limits we will report

- If a rater had already opened the pilot scores or findings, replacing the four sources does not remove any general anchoring from reading the anchor discussion.
- Replacing well-known papers with lesser-known ones may make the validation set less typical of the main corpus. Nothing in the design corrects this. We report it as a limit on how far the validation result generalises to the best-known papers.

References:
- Whiting et al. 2011, QUADAS-2.
- Kottner et al. 2011, GRRAS.
- Choi, Akter, Singh & Anastasopoulos 2024, "The LLM Effect", EMNLP.
- van den Akker et al. 2021, Meta-Psychology 5 (prior knowledge in preregistration of existing data).
- Willroth & Atherton 2024, AMPPS 7(1) (reporting deviations).
