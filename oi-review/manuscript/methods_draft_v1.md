# Methods draft v1: sections that don't depend on results (8 Dec 2026)

Draft for the team. Not agreed. Covers M1, M2, M6, M7 and M8 from [outline_v1.md](outline_v1.md), plus short M10 and M11 because they are ready too. M3 (search), M4 (screening) and M5 (rubric development) wait on the S2-S8 runs, screening and the rubric freeze.

How to read this file:
- Text in plain paragraphs is meant to go into the paper close to as is.
- `[TEAM]` = a decision the team hasn't made yet. `[CONFIRM]` = a fact to check. `[REF]` = a reference listed from memory or from Item_Evidence that nobody has opened yet (Item_Evidence column F is still all N). Don't submit with any of these left.
- Each section ends with "Built from", so a reviewer (or we) can check it against the registration and the repo.
- It follows the registration's order and numbers, so the two can be compared side by side.
- Numbers that come from the validation result (kappas, the verdict, how many items were auto-accepted) are left out on purpose.

---

## M1. Design and registration

We carried out a metascience review of research on organoid intelligence (OI) and related biocomputing. For each source we appraised how well its claims about computation, learning and efficiency are supported by the evidence it reports. Nested inside the review is a validation study. In it, two large language models (LLMs) and two blind human raters appraised the same 20 randomly drawn sources, so we could test whether LLM-assisted appraisal agrees with a human about as well as two humans agree with each other.

We registered the protocol on OSF Registries using the Generalized Systematic Review Registration form (van den Akker et al., 2023) on [DATE] ([DOI]). We chose this form over PROSPERO because the review has no health outcome, and over the standard OSF preregistration because it is built for reviews.

This is only partly a preregistration, and we want to be exact about which parts. Before registering, we had already (1) run pilot searches (paper-index queries Q1-Q8 in November 2026, and pilot runs of search strings S1 in PubMed and S5 in arXiv on 12 November 2026); (2) screened titles and abstracts of the pilot corpus, which gave 41 Includes [CONFIRM: the first screener was an AI model (Claude), not a person; say so here with the model version, and give the human second-screener result in M4]; and (3) run an exploratory AI pilot of an earlier rubric (v1) on five sources (1 November 2026), whose scores were committed to our public repository that day. Two further sources were scored with an earlier prompt (AI-P1.0) and kept in a private file. None of those scores are used as data. When we registered, no validation-study scores and no main-corpus scores existed. So the appraisal and the validation study are preregistered, while searching and screening of the pilot corpus are only registered. The AI pilot is handled by the exposure rule in M6.

We report the review following PRISMA 2020 (Page et al., 2021) for the items that apply, with a table of items that don't [TEAM: or PRISMA-ScR], and the rater study following GRRAS (Kottner et al., 2011). [CHECK: whether RAISE is the right guidance to cite for AI use in evidence synthesis, and its exact reference.] Every change after registration is listed with its date, reason and likely effect in a deviations table (M9), in the format of Willroth and Atherton (2024).

*Built from:* registration draft GSRRF-1, -5, -6, -7, -8; `method/method_v1_2.md` ("Registration timing"); `exposure_v1/exposure_rule_v1.md` ("What was done before registration").

## M2. Eligibility

We included a source if all four of these held:

- **I1. System.** It studies living neural tissue (a brain organoid, a 2D neuronal culture or an assembloid) connected to an electrode array or a similar interface and used as a substrate for computing or learning. Reviews, roadmaps, perspectives and grey literature (company pages, market reports) were eligible if they make explicit claims about such systems.
- **I2. Claim.** It makes at least one explicit claim about computational performance, learning, or efficiency (energy, samples or cost) compared with AI or silicon computing.
- **I3. Enough text.** Enough of it is available to answer the rubric.
- **I4. Language and date.** It is in English and dated 1 January 2020 or later.

Records were excluded with one of eight codes (E1-E8; Table S[n]), for example no computing, learning or efficiency claim (E1), a passing mention of OI only (E2), or a duplicate or earlier version (E3). When a preprint and a journal version of the same work both existed, we kept the version of record and logged the preprint as E3. Sources that give useful context but make no in-scope claim (context codes C1-C4) were kept and cited but not scored.

We selected sources for making an in-scope claim, not for their quality. A weak paper that makes a big claim is exactly what the review is meant to catch, so quality was never a reason to include or exclude.

We sorted included sources into two tracks, because they are appraised with different items. The **empirical track** is primary studies that report their own data. The **review track** is reviews, roadmaps, perspectives and grey literature. [TEAM: decide whether non-synthesis grey sources (a company homepage, a market report) stay in the review track and get NA on SR, or form a third track; see revision packet problem 1 and decision D2.]

*Built from:* registration draft GSRRF-24, -33, -35, -51; `search/search_protocol_v1.md`; workbook Protocol and Codes tabs. [CONFIRM: wording of E5-E8 and C1-C4 against the Codes tab before pasting.]

## M6. Validation study

### Sources

The validation set is 20 sources drawn at random from the 41 pilot Includes. We put all 41 in random order with Python's `random.Random(202611082)`, stratified so there were about two empirical sources for every review or grey source. Sources 1-20 became the validation set (14 empirical, 6 review/grey), and sources 21-30 were kept as reserves in that fixed order. We didn't hand-pick any source. An earlier 9-source set, drawn the same day with a different procedure, was withdrawn before any scoring.

### Prior exposure and replacement

A rater who has seen AI output for a source is not blind to the method being tested. QUADAS-2 asks whether the reference standard was interpreted without knowledge of the index test (Whiting et al., 2011). Showing annotators LLM suggestions is known to move their labels toward the LLM's: Choi et al. (2024) report agreement rising from 43.9% without suggestions to 71.5% with them, a shift larger than our non-inferiority margin.

Before registering, we therefore wrote a rule (E1-E6) that marks a validation source as exposed if it (E1) has AI pilot scores in the public file, (E2) was scored under the retired prompt AI-P1.0, (E3) was used to frame the anchor questions in our pilot write-up, (E4) is on the group reading list or was discussed at a group meeting, (E5) is the target of, or a cited comparator in, a team member's replication, or (E6) was declared by a rater on a written exposure statement. Each exposed source was replaced by the next unexposed reserve of the same track, which kept the 14/6 split. A script (`exposure_audit.py`) applies the rule, and its output is attached to the registration. Four sources were replaced: Khajehnejad et al. (E1, E2, E3, E4, E5), Liu et al. (E1, E2, E3, E4), Kagan et al. 2022 (E1, E5) and Jordan et al. (E1, E3), by reserves 22, 23, 25 and 26. [CONFIRM after rater statements and the final audit run: this list is provisional as of 8 Dec 2026.]

[TEAM: indirect exposure. Sources by the same company or group as an exposed paper are not covered by E1-E6. Write here what the team decided, e.g. "We did not replace sources only because they share authors or a company with an exposed source; instead we report a sensitivity analysis without them (M8)". As of 8 Dec 2026 the candidates are validation 9 (FinalSpark), and 6, 11, 12 and 19, which have Cortical Labs authors. See `../rubric/data_fixes_v1.md`.]

Exposed sources stay in the main corpus. Every score for them is checked by a person, whatever the routing rules in M7 would otherwise allow.

### Full texts

Each source was scored from one frozen copy, and the AI and the human raters used the same copy. We used the version of record where one existed and the latest preprint version otherwise, and we recorded the version, the date we froze it and a SHA-256 hash of the text file (Table S[n]). The one company homepage was scored from a single Wayback Machine capture (23 October 2026) so that everyone saw the same page. [TEAM/CONFIRM: market report (val. 18), what text was used and whether it met I3.] Full texts are not shared because of copyright; the hashes let anyone check that a copy they get matches.

### Raters

The two human raters, [Tani-Jade Tak] and [Gabriel Koskinen-Sansone], are undergraduate students on the team [CONFIRM how they want to be described, and any training]. Each scored all 20 sources independently from the full text, without seeing the AI output or each other's answers. Before registration each completed Part A of a written exposure statement (whether they had opened the AI pilot file or the pilot write-up, and whether they had seen AI output for, scored, or discussed how to score any validation source or reserve). On the first day of scoring each completed Part B, a short re-attestation. If any exposure was found after registration, the set stayed as registered, and we report the exposure in M9 with a sensitivity analysis. After both had finished, the two raters agreed a consensus answer for every check and item, and only then were the AI answers added. Disputed 0-versus-2 judgment scores were settled by [TEAM: Margaret Jordan or an outside expert].

The person who ran the AI ([Vivian Chan]) was not a rater and did not take part in the consensus.

### Rubric used

All raters, human and AI, used rubric v1.2 as frozen on [DATE] (M5). For eight "rule" items (system match, unit of analysis, controls, comparator fairness, energy accounting, robustness and transparency for empirical sources; search transparency for review sources), raters answered short factual checks (23 in total), and a fixed rule turned the answers into a 0, 1, 2 or NA score. Nobody made the 0/1/2 call directly on these items. The same rules are coded in the scoring workbook and in `agreement.py --score`, and we checked the two against each other on edge cases. Claim calibration (CC), and primary sourcing, hedge retention and measured-versus-projected for review sources, are judgment items scored against written anchors. A "U" answer (not reported, or cannot tell) counts as not-yes.

### AI runs

We used two LLMs from different providers: [Claude Opus 5.5, model ID `claude-opus-5-5`, Anthropic] and [MODEL 2, exact ID, provider] [TEAM: which model's agreement is the primary test; see M8]. Both were called through their APIs by a script (`run_ai.py`) with the frozen prompt AI-P1.1 (SHA-256 [HASH]), the source text only, and no web access or tools, so they couldn't look up the public pilot file or anything else. Settings were fixed in advance: [effort `high` and a 16,000-token output limit for model 1; temperature is not accepted by current Claude models and was not sent], [model 2 settings]. Texts longer than [180,000] characters were cut, and any cut was logged [CONFIRM: none of the 20 frozen texts were cut]. Current Claude model IDs have no dated snapshot, so for reproducibility we logged the model ID, the run date, the model name reported back by the API, the settings and the prompt hash for every call (`run.json`, `calls.jsonl`). Runs were done on [DATES], and their outputs were kept outside the shared workbook until the human consensus was finished.

### Order of steps

1. Rubric v1.2 and prompt AI-P1.1 frozen; prompt hash recorded.
2. Protocol registered, which also froze the validation set.
3. Full texts frozen and hashed.
4. Both AI runs done; outputs stored privately.
5. Raters complete exposure statement Part B, then score blind and independently.
6. Raters agree a consensus.
7. AI answers added; `agreement.py` run once on the complete data.

### Acceptance rule

We set the acceptance rule before any validation scores existed. The primary outcome is

  delta = mean(κw(rater 1, AI), κw(rater 2, AI)) − κw(rater 1, rater 2),

where κw is linear-weighted Cohen's kappa on the 0/1/2 item scores, pooled over items and sources. NA and unclear scores are left out of the kappa and counted separately. The 95% confidence interval comes from 2,000 bootstrap resamples of sources (seed 20261108), so all items from one source stay together. We called the AI non-inferior if the lower bound was above −0.15, inferior if the upper bound was below −0.15, and inconclusive otherwise. If it was inconclusive or inferior, humans scored the main corpus and we report the AI result as exploratory. As a sensitivity analysis we repeat the test with Gwet's AC2 (linear weights), which is less affected by skewed score distributions. [TEAM: decide before registering whether unanswered items should count against the AI (proposed checks P1-P3 in `agreement.py`, tested in `../analysis/simulations/README.md`). As written, an AI could pass by answering "unclear" on the items it would get wrong.]

We picked a margin of 0.15 because published studies of LLMs on risk-of-bias assessment report AI-human weighted kappas of roughly 0.3-0.5 [REF: add 2-3 of these studies], so a smaller margin would be unrealistic for a 20-source study and a larger one wouldn't mean much.

An item could be AI-assisted in the main corpus only if, on the validation set, the AI matched the consensus exactly on at least 70% of sources and was two points off on [TEAM: at most 10% of sources / at most one source]. Other items were scored by humans.

For each check we also report agreement between the two humans (exact agreement and Gwet's AC1), and the AI's sensitivity and specificity against the consensus with Wilson 95% intervals. Checks with fewer than five consensus "yes" answers are reported as not estimable.

### What the validation set can and can't tell us

With 14 empirical sources, per-item accuracy is imprecise. For example, 13 out of 14 correct has a lower 95% bound of about 0.69. So for auto-accepted scores, the main evidence is the blind audit in M7, not the validation set. The reference standard is two student raters, not domain experts. Replacing well-known exposed papers with less-known reserves may also make the validation set less typical of the best-known work in the field.

*Built from:* `method/method_v1_2.md` (validation set, acceptance rule, check-level reporting, known limits); `exposure_v1/exposure_rule_v1.md`; `analysis/run_ai.py`, `analysis/agreement.py`; `analysis/validation_run_prep_v1.md`; registration draft GSRRF-39, -44 to -48, -57.

## M7. Main-corpus appraisal

How the main corpus was scored depended on the validation result.

**If the AI was non-inferior.** Both LLMs answered every main-corpus source with the same prompt, settings and frozen-text procedure as in M6. A rule-item score was accepted without human checking only if all four of these held: (a) both models gave the same score; (b) the item passed the per-item rule in M6; (c) on the validation set, whenever both models agreed, they matched the human consensus on at least 90% of sources; and (d) that 90% rested on at least 10 sources. Every other score was checked by a person, who opened the source at the location the model cited and either kept the score or entered the score the passage supports, with a reason. This included every claim calibration score and every review-track score; there were only six review sources in the validation set, too few to validate. When a model answered "unclear", the person scored that item from the paper.

**Blind audit.** A random [15-20]% of main-corpus sources [TEAM: exact share and seed] were also scored by a human who hadn't seen the AI output, including items that had been auto-accepted. We report audit agreement with a 95% confidence interval. If agreement on auto-accepted scores fell below 85%, auto-accept was withdrawn and all those scores were checked by a person.

**If the AI was inconclusive or inferior.** Humans scored the main corpus using the same checks and anchors, and we report agreement on a [TEAM: share] of double-scored sources instead. [TEAM: who, and how many hours; this changes the full-paper date.]

In both cases, only verified scores enter the analysis. Exposed sources (M6) were always checked by a person. Sources scored by an AI pilot or prompt before registration were scored again from scratch.

*Built from:* `method/method_v1_2.md` ("Main-corpus routing"); registration draft GSRRF-47, -54; workbook AI_Scoring tab instructions; `manuscript/outline_v1.md` ("If the validation result is not non-inferior").

## M8. Analysis

**Item profiles first.** We report every source as a profile across items, not as one total, as risk-of-bias tools do (e.g. Sterne et al., 2019 [REF]). For each item we report how many sources scored 0, 1, 2 and NA, by track. NA means the item cannot apply (for example, energy accounting when no energy claim is made anywhere). If a claim is made only as motivation and never tested, the item scores 0, not NA. Empirical sources with fewer than 6 of 8 items scorable were marked Unrated.

**Domains.** We group empirical items into three domains: Design (system match, unit of analysis, controls, robustness), Comparison (comparator fairness, energy accounting) and Reporting (transparency) [CONFIRM grouping], and show claim calibration next to them, not inside them, because it is a judgment about the other items.

**Tiers (exploratory).** Where we group sources into tiers, we use rank-based thirds of the mean item score. The absolute cut-offs (1.5 and 1.0) are descriptive only. Any "most discriminating item" is labelled exploratory and checked by leaving each item out in turn, because tiers built from the same scores make a "determining factor" circular.

**Comparisons.** We compare item scores by track, by conflict of interest or company affiliation, and by peer-review status, using Mann-Whitney U tests for ordinal scores and Fisher's exact tests for proportions. A conflict of interest is a descriptor, not a flaw, and we report these comparisons as descriptive, with no correction for multiple testing [TEAM: or Holm].

**Review sources.** We report item profiles only, with no tiers, because there are few of them.

**Claims.** Each headline claim was logged with a tag (demonstrated; demonstrated under constraints; projected; illustrative; aspirational; not demonstrated) and the claim calibration score summarises those rows. We report claim tags by source type.

**Sensitivity analyses** (all pre-specified):
1. Validation test repeated with Gwet's AC2 instead of weighted kappa.
2. Any aggregate (domain score, tier) recomputed after dropping each item in turn, and with alternative weights.
3. Any source with an exposure found after registration analysed with and without it.
4. [TEAM: indirect exposure] Validation result recomputed without the sources that share a company or author group with an exposed source (as of 8 Dec 2026: validation 6, 9, 11, 12 and 19).

**Software.** All analyses used Python 3 with the standard library only (`agreement.py`, `exposure_audit.py`, `run_ai.py`), at commit [HASH] of our public repository. A second team member re-ran every script from the shared data before submission, and any difference was fixed and logged.

[TEAM: the primary test in `agreement.py` uses AI model 1 only, while the protocol says "two LLMs". Say in the registration which model is primary, and report model 2 as secondary. Otherwise a reader can't tell whether the primary model was picked after seeing the results.]

*Built from:* registration draft GSRRF-53, -56, -59, -60, -62, -63; Rubric_Anchors "Scoring rules (v1.1)"; `analysis/agreement.py`.

## M10. Reflexivity and roles (short)

Our group started out planning an argumentative paper about OI, and we hold views about it. We changed to a metascience review in October 2026 partly to put those views to a test. To limit how much they could affect the scores, we used written checks with fixed scoring rules, blind human raters, an acceptance rule set before any scores existed, and a team member who was not a rater to run the AI. One of us runs a public replication of one included source (Khajehnejad et al.). That source was excluded from the validation set (rule E5). None of us is an author of any included source.

Roles (CRediT): T.-J.T. conceptualization, project administration, screening, validation rater; V.C. methodology (rubric, validation design, scripts), software, AI runs; G.K.-S. validation rater, screening [CONFIRM]. [TEAM: second screener; anchor reviser; acknowledgement of the outside experts who rated the rubric.]

## M11. Data and code (short)

The scoring workbook (exported as CSV), every check answer and item score, the AI call logs (`run.json`, `calls.jsonl`), the frozen prompt and all scripts are in our public repository at [URL, commit HASH] and on OSF [DOI]. Full texts are not shared for copyright reasons; instead we share each text's version, date and SHA-256 hash. AI outputs for the validation set were kept private until the human consensus was complete, so the raters couldn't see them.

---

## References to check before citing

Listed from the repo. None has been opened against the original yet except where noted.

- van den Akker OR et al. 2023. Generalized systematic review registration form. *Systematic Reviews* 12:170.
- Page MJ et al. 2021. The PRISMA 2020 statement. *BMJ* 372:n71.
- Kottner J et al. 2011. Guidelines for Reporting Reliability and Agreement Studies (GRRAS). *J Clin Epidemiol* 64:96-106.
- Whiting PF et al. 2011. QUADAS-2. *Ann Intern Med* 155:529-536.
- Choi, Akter, Singh & Anastasopoulos 2024. The LLM effect. *EMNLP 2024*.
- Willroth EC & Atherton OE 2024. Best laid plans: a guide to reporting preregistration deviations. *AMPPS* 7(1).
- Sterne JAC et al. 2019. RoB 2. *BMJ* 366:l4898. [REF: only if we cite it for "profiles, not totals"]
- Gwet KL 2008 (AC1/AC2). [REF: pick the citation]
- LLM risk-of-bias agreement studies for the margin rationale. [REF: still needed]
