# Rubric v1.2: revision packet for the human rewrite (draft, 8 Dec 2026)

For whoever does the Anchor_Revision and Check_Items rewrite before the freeze (target was 13 Jan 2027).

*Date note, 2 Jan 2027: the January-May dates in this file come from the 4 Dec plan, which is dropped. Current proposed dates (not yet agreed by the whole team) are in [../README.md](../README.md#next-steps).*

## Why this packet has no new wording in it

Audit issue C2 says the anchors were drafted with AI help, so a person has to rewrite them before the freeze. If an AI wrote the "rewritten" anchors too, C2 would still be open. So this packet only lists problems, inconsistencies and decisions. All replacement wording goes in the yellow "Revised" columns of Anchor_Revision and Check_Items, written by the reviser. Where a decision has options, they are short labels for the choice, not anchor text.

## The job is smaller than the Anchor_Revision tab suggests

Anchor_Revision still lists all 13 v1/v1.1 anchors. Since v1.2, the rule items (SM, UA, CT, CF, EA, RB, TR, SR) are scored from checks by a fixed rule, so their old anchors are no longer used for scoring. What actually needs a human rewrite:

| Part | Count | Where |
|---|---|---|
| Factual checks (questions + allowed answers) | 23 | Check_Items column E-F |
| Scoring rules that turn checks into 0/1/2/NA | 8 | Check_Items column G |
| Judgment anchors: CC (empirical), CC (review), PS, HR, MP | 5 × (2/1/0/NA) | Anchor_Revision rows for these items |

The 8 old rule-item anchors can be marked "superseded by checks" in Anchor_Revision, with a one-line reason. That is a scope decision the reviser should confirm, not something to assume.

## Problems found (fix before the freeze)

These are inconsistencies between files or gaps the 8 Dec dry run of `run_ai.py` and `agreement.py --score` exposed. Each needs a decision or an edit by the reviser.

1. **SR has no NA path, but its anchor has one.** The anchor says NA for "grey literature that is not a literature synthesis (company pages, market reports)". The SR checks only allow Y/N/U, and the rule (here, in the workbook Checks tab and in `agreement.py`) has no NA branch. Two of the six review/grey validation sources are a company homepage (val. 9, FinalSpark) and a market report (val. 18, InsightAce), so both would score SR 0 instead of NA. Decide: add a gate check ("Is this source a literature synthesis?" Y/N, N gives NA) or drop the NA from the anchor. Either way the workbook formula and `agreement.py` must change together.
2. **SR3 row carries the wrong rule text.** In both Check_Items (row for SR3) and `rubric_v1_2_checks.md`, the "Rule" cell of SR3 contains the CC verification sentence ("Scored directly by two AI models; a human verifies every CC score..."). It looks like a pasted-in-the-wrong-row error. Move it to the empirical CC row.
3. **Empirical CC routing is described two ways.** Check_Items says "Two AI models; disagreements go to a human." Method v1.2 (main-corpus routing) says every judgment-item score is verified by a person. The method is stricter. Make Check_Items match it.
4. **MP has two different anchors for 2.** Rubric_Anchors and Anchor_Revision: 2 = "clearly separated throughout". `rubric_v1_1.md`: 2 = "explicit labels or a table", prose only = 1. This is exactly pilot question 8 (Smirnova separates in prose). Pick one; the v1.1 evaluation found it moves a roadmap's score by 0.25.
5. **Pilot questions 2, 3 and 4 never made it into the check wording.**
   - Q2: noise added to a classifier is not robustness. RB1 doesn't say so.
   - Q3: cross-validating many trials from 3 organoids. UA2 asks about "sessions, recordings or electrodes", not trials inside a cross-validation split.
   - Q4: controls inherited from an earlier paper. v1.1 says "score the chain, tick inherited". CT1 says "were run", which reads as "run in this paper".
   Decide for each whether the check text covers it, and if not, reword.
6. **CF1 only fires on favourable comparisons.** CF1 asks whether the paper claims the system "compares well". A paper that runs an AI comparison and reports the biology doing worse gets CF = NA, so its comparator quality is never scored. Decide whether that is intended.
7. **Gated checks.** CF2-CF5 only matter when CF1 = Y, EA2-EA3 when EA1 = Y, RB2 when RB1 = N, UA2 when UA1 = Y. The rule handles this, but neither the human instructions nor the AI prompt say to skip them. AI models will answer them anyway (often "U"), which inflates the U rate that `agreement.py --checks` uses to flag checks for rewording (>20%). Decide: humans leave gated checks blank and the prompt tells models to answer "skip"; or both answer everything and the U rate is computed only on applicable rows.
8. **SM categories.** SM1/SM2 have no "assembloid" and no rule for "mixed" vs a single system (mixed tested, organoid claimed: match or not?).
9. **The claim log dropped out of the AI prompt.** Check_Items says CC is scored "after logging claims on Claims", and AI-P1.0 had a claim-log step. The prompt that `run_ai.py build-prompt` generates has no claim step. Decide whether AI-P1.1 should log claims before CC (closer to the human procedure) or not (shorter, cheaper).
10. **Off-by-2 rule.** `agreement.py` allows `max(1, round(0.10*n))`, so 1 in 6 (17%) on review items, against the stated "at most 10%". Team decision already open; it has to be settled before registration because it is part of the acceptance rule.

## Decisions for the reviser and team (record the answer in Anchor_Revision column M)

| # | Decision | Options |
|---|---|---|
| D1 | Rule-item anchors | Mark superseded by checks / keep as guidance text for humans |
| D2 | SR on non-synthesis grey sources | Add gate check (NA) / drop NA from anchor (score 0) |
| D3 | MP = 2 | Explicit labels or table only / clear separation in prose is enough |
| D4 | Inherited controls (CT) | Count if cited and same data / count only controls run in this paper |
| D5 | Unfavourable AI comparisons (CF) | Score CF whenever any comparator is run / NA unless a favourable claim |
| D6 | Gated checks | Blank and "skip" / answer all, U rate on applicable rows only |
| D7 | Claim log in AI-P1.1 | Yes / no |
| D8 | Off-by-2 | Fix code to 10% / change wording to "at most one source" (4 Dec brief recommends the wording) |

## What the experts need to see

Expert_Review asks for relevance and clarity on 13 items and, for rule items, whether the checks capture the item. Send them the revised Check_Items and the 5 revised judgment anchors, not the old 13 anchors, or their ratings will be for text that is no longer used. Item_Evidence column F (each reference checked against the source) is still all N; the experts will read that column, so checking at least the 13 references first is worth an hour.

## Timing risk

The freeze needs (a) a human reviser, (b) 3 expert ratings and (c) the reviser's changes applied. Late December is a slow time to get expert replies, so the 13 Jan freeze depends on expert ratings coming back in December.
