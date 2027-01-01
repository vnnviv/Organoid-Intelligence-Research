# OSF registration: pre-filled draft v1 (8 Dec 2026)

Status: **draft for team review. Not submitted.** Proposed registration date 2 Apr 2027, after the rubric freeze (19 Mar at the earliest); the team has not agreed these dates yet. This draft still describes rubric v1.2. If the team adopts the proposed v2, GSRRF-14, -43, -45, -52 to -57 have to be rewritten. Nothing here is final until the items marked [TEAM] are decided and the items marked [CONFIRM] are checked.

Template: **Generalized Systematic Review Registration** on OSF Registries (van den Akker et al. 2023, Systematic Reviews 12:170). It fits a methods/metascience review better than the standard OSF Preregistration, and PROSPERO does not take reviews without a health outcome. The field numbers below (GSRRF-n) follow the published form. The live OSF version requires every box to be filled; where a field does not apply, write "Not applicable" and why.

Text below is pre-filled from the repo (`method/method_v1_2.md`, `search/search_protocol_v1.md`, the workbook Protocol and Search_Log tabs, and `exposure_v1/exposure_rule_v1.md`). Where the workbook and the repo differ, the workbook wins, except rows 22 and 27 (see `exposure_v1/workbook_changes_v1.md`).

**Is this a preregistration?** Partly. Searching (pilot index queries and pilot runs of S1 and S5) and title/abstract screening of the pilot corpus happened before registration, so for those stages this is a registration, not a preregistration. Appraisal (scoring) and the AI validation study have not started, and no validation scores exist. The registration should say this plainly in GSRRF-7 and frame the appraisal and validation plan as the preregistered part.

---

## Metadata

**GSRRF-1 Title.** How well supported are claims in organoid intelligence and biocomputing research? A metascience review with LLM-assisted appraisal validated against blind human raters. [TEAM: final title]

**GSRRF-2 Contributors.** Tani-Jade Tak (lead), Vivian Chan, Gabriel Koskinen-Sansone. [CONFIRM affiliations, ORCIDs, and whether an adviser or the anchor reviser is listed]

**GSRRF-3 Subjects.** Metascience; neuroscience; bioengineering; research methods.

**GSRRF-4 Tasks and roles (CRediT).** Tani: conceptualization, project administration, screening, blind validation rater. Vivian: methodology (rubric, validation design, scripts), software, AI runs (not a rater). Gabe: blind validation rater, screening [CONFIRM]. First title/abstract screener: an AI model (Claude) [CONFIRM wording and model version; the workbook Screening_Log names it as the single screener]. Second screener for the 20% sample: [TEAM]. Anchor reviser: [TEAM, name].

## Review methods

**GSRRF-5 Type of review.** Methodological (metascience) review of a defined corpus, appraising how well each source's claims are supported, using a purpose-built rubric. Includes a nested validation study of LLM-assisted appraisal against two blind human raters. Reporting will follow PRISMA 2020 items that apply [TEAM: or PRISMA-ScR; see manuscript outline], GRRAS for the rater study, and [CHECK] RAISE guidance for AI use in evidence synthesis.

**GSRRF-6 Review stages.** (1) Search, (2) screening, (3) rubric revision, expert content validation and freeze, (4) validation study: two LLMs and two blind humans appraise 20 random sources, (5) main-corpus appraisal with routing to human verification, (6) blind human audit of 15-20%, (7) synthesis and reporting.

**GSRRF-7 Current review stage.** Pilot searches done (paper-index queries Q1-Q8, Nov 2026; PubMed S1 and arXiv S5 pilot runs, 12 Nov 2026). Title/abstract screening of the pilot corpus done by one screener, an AI model [CONFIRM], with no human check yet (41 Includes). Search strings S2-S4 and S6-S8 not yet run; 1,685 new records from S1/S5 not yet screened [CONFIRM status on registration day]. No appraisal or validation scores exist. Prior AI exposure of some sources is disclosed under GSRRF-65.

**GSRRF-8 Start date.** October 2026 (protocol v1 written before searching, 22 Oct 2026).

**GSRRF-9 End date.** Planned: full paper 29 Oct 2027. [TEAM: proposed date, not agreed]

**GSRRF-10 Background.** Organoid intelligence (OI) and related biocomputing work claim that living neural tissue can compute or learn, sometimes more efficiently than AI. These claims are cited widely in reviews and company materials. Whether the evidence supports them has not been appraised systematically: claims may extend from 2D cultures to organoids or brains, statistics may treat repeated sessions as independent, comparisons with AI may use weak baselines, and energy claims may omit life support.

**GSRRF-11 Primary research question.** How well are published computational, learning and efficiency claims about neural cultures and brain organoids used as computing substrates supported by the evidence reported, as measured by a pre-specified rubric?

**GSRRF-12 Secondary research questions.** (a) Do reviews, roadmaps and company pages keep the caveats of the primary studies they cite? (b) Which rubric items most often fail? (c) Can LLM-assisted appraisal with human verification match the agreement of two human raters (non-inferiority, margin 0.15 weighted kappa)?

**GSRRF-13 Expectations / hypotheses.** For the validation study: AI-human agreement is non-inferior to human-human agreement (see GSRRF-57). For the review itself there are no directional hypotheses; it is descriptive. The team started from an argumentative paper and holds views on OI; this is disclosed under GSRRF-19.

**GSRRF-14 Main variables.** Item scores (0/1/2/NA) per source. Empirical track: SM system match, UA unit of analysis, CT controls, CF comparator fairness, EA energy accounting, RB robustness, TR transparency (rule items scored from factual checks), CC claim calibration (judgment). Review track: SR search transparency (rule), PS primary sourcing, HR hedge retention, MP measured vs projected, CC claim calibration (judgment). Rubric version v1.2 [CONFIRM frozen version and date].

**GSRRF-15 Independent variables.** Not applicable as causal variables. Descriptors used for comparison: source track (empirical / review / grey), COI or affiliation, peer-review status, publication year.

**GSRRF-16 Additional variables.** Independent replication (recorded, not scored); claims logged per source with a tag (demonstrated, demonstrated under constraints, projected, illustrative, aspirational, not demonstrated); hypothesis stated up front.

**GSRRF-17 Software.** Google Sheets workbook (Screening_Log, Checks, Validation, AI_Scoring). Python 3 standard library: `agreement.py` (agreement, bootstrap, routing), `run_ai.py` (scripted AI runs, logs model, settings and prompt SHA-256), `exposure_audit.py`, search scripts. Code in the public repo [link] at commit [hash on registration day]. LLMs: two models from different providers, exact dated model IDs recorded in `run.json` [fill on run day].

**GSRRF-18 Funding.** Unfunded. [CONFIRM]

**GSRRF-19 Conflicts of interest.** None financial. [CONFIRM] Intellectual: the group first planned an argumentative paper about OI and holds views on it. Mitigations: written rubric and checks, blind human raters, pre-set acceptance rule, AI run by a non-rater.

**GSRRF-20 Overlapping authorships.** None of the team authored any included source. One team member runs a public replication of one included source (Khajehnejad et al.); that source is excluded from the validation set (rule E5).

## Search strategy

**GSRRF-21 Databases.** PubMed; Scopus or Web of Science Core Collection (whichever the library provides) [CONFIRM which]; bioRxiv; medRxiv; arXiv.

**GSRRF-22 Interfaces.** PubMed web and E-utilities; Scopus / WoS web; bioRxiv/medRxiv advanced search; arXiv advanced search and API.

**GSRRF-23 Grey literature.** Company product and claims pages (Cortical Labs, FinalSpark and any company named in included papers), archived with the Wayback Machine or as PDF with URL and date (S8). Market reports found by the pilot web query.

**GSRRF-24 Inclusion and exclusion criteria.** Include if all hold: I1 living neural tissue (organoid, 2D culture, assembloid) on an electrode or similar interface used as a computing or learning substrate, or a review/roadmap/grey source making explicit claims about such systems; I2 at least one explicit claim about computational performance, learning, or efficiency (energy, sample, cost) relative to AI or silicon; I3 enough text to code the rubric; I4 English, 2020 onward. Selection is by making an in-scope claim, not by quality. Exclusion codes E1-E8 (workbook Codes tab). Context sources (C1-C4) are kept but not scored.

**GSRRF-25 Query strings.** S1-S5 exactly as in the Search_Log tab (paste the strings). S1 as run on 12 Nov 2026 returned 1,723 records (1,722 fetched); S5 returned 23 from 2020 onward. [TEAM: S1 string choice after `search/S1_string_test.md` — as planned or revision A-D]

**GSRRF-26 Search validation procedure.** Check that S1 and S2/S3 retrieve the five seed papers and all 41 pilot Includes that are indexed in that database; report misses and adjust syntax only.

**GSRRF-27 Other search strategies.** S6 backward chaining from the reference lists of the five seed papers; S7 forward chaining with Google Scholar "Cited by" for the same papers. Earlier pilot paper-index queries Q1-Q8 are reported as a pilot search; they are not reproducible (proprietary index, top-N cut-offs).

**GSRRF-28 Procedures to contact authors.** None planned. [TEAM]

**GSRRF-29 Results of contacting authors.** Not applicable.

**GSRRF-30 Search expiration and repetition.** Searches are dated in Search_Log. If more than [TEAM: 6] months pass between the last search and submission, S1, S2/S3 and S5 are re-run and new records screened.

**GSRRF-31 Search strategy justification.** PubMed plus one multidisciplinary database plus preprint servers covers the biology and engineering literature; preprint servers matter because much of this field appears there first; grey literature is needed because company claims are part of what is appraised.

**GSRRF-32 Miscellaneous.** The pilot corpus (41 Includes) was assembled before the reproducible search; the validation set was drawn from it (GSRRF-39). New Includes from S1-S8 join the main corpus only.

## Screening

**GSRRF-33 Screening stages.** Title/abstract, then full text for every Include and Maybe. De-duplication by DOI/PMID/arXiv ID; preprints of an included paper logged as E3 and the version of record kept.

**GSRRF-34 Screened fields / blinding.** Title, abstract, authors and venue visible; no masking.

**GSRRF-35 Used exclusion criteria.** E1-E8 as in the Codes tab.

**GSRRF-36 Screener instructions.** Protocol tab and Codes tab [attach].

**GSRRF-37 Screening reliability.** One main screener, an AI model for the pilot corpus [CONFIRM; TEAM: who screens the S1-S8 records]. A human second screener independently screens a random 20% of title/abstract decisions plus every Maybe; agreement reported as Cohen's kappa. If kappa < 0.6, all records are dual-screened.

**GSRRF-38 Reconciliation.** Discussion; unresolved cases go to Tani.

**GSRRF-39 Sampling and sample size.** All records are screened. Validation set: all 41 pilot Includes put in random order (Python `random.Random(202611082)`, stratified about two empirical per review/grey source); sources 1-20 form the validation set (14 empirical, 6 review/grey), reserves 21-30 in fixed order. Exposed sources are replaced by rule (GSRRF-65).

**GSRRF-40 Justification.** Single screening with a 20% check is a stated trade-off for a three-person student team.

**GSRRF-41 Data management and sharing.** Screening_Log exported as CSV to the public repo / OSF at submission.

**GSRRF-42 Miscellaneous.** None.

## Extraction

**GSRRF-43 Entities to extract.** Per source: answers to the 23 factual checks (rubric v1.2 Check_Items), judgment-item scores with location and paraphrase, claim log, descriptors (GSRRF-15, -16).

**GSRRF-44 Extraction stages.** Validation set: two LLMs answer checks and judgment items from full text with prompt AI-P1.1, stored outside the shared sheet; Tani and Gabe answer the same blind and independently; consensus agreed; AI answers pasted last. Main corpus: two LLMs answer every source, then routing (GSRRF-54).

**GSRRF-45 Extractor instructions.** Rubric v1.2 (Check_Items, Rubric_Anchors), prompt AI-P1.1 with its SHA-256 [fill], rater instructions [attach].

**GSRRF-46 Extractor blinding.** Human raters do not see AI output or each other's answers before consensus. They complete exposure statement Part A before registration and Part B on scoring day. AI models get the source text only, no web or tool access.

**GSRRF-47 Extraction reliability.** Validation: two human raters, two AI models. Main corpus: two AI models, human verification as routed, blind human audit of a random 15-20%.

**GSRRF-48 Reconciliation.** Human disagreements resolved by discussion to a consensus; disputed 0-vs-2 items adjudicated by [TEAM: Margaret or an outside expert].

**GSRRF-49 Justification.** AI-assisted extraction reduces human workload on factual checks; the validation study and audit measure its error before and after use.

**GSRRF-50 Data management.** All check answers, scores and AI call logs (`calls.jsonl`, `run.json`) shared in the repo / OSF at submission.

**GSRRF-51 Miscellaneous.** Score the version of record; a preprint only when no published version exists.

## Synthesis and quality assessment

**GSRRF-52 Planned transformations.** Rule items: checks turned into 0/1/2/NA by the fixed rules in Check_Items (identical in the workbook and `agreement.py --score`).

**GSRRF-53 Missing data.** "U" (not reported or cannot tell) counts as not-Y. NA only when an item cannot apply (rules in Check_Items). Sources with fewer than 6 of 8 empirical items scored are Unrated.

**GSRRF-54 Data validation (routing).** A rule-item AI score is accepted without human verification only if both models agree, the item passed the per-item rule on validation, models-when-agreeing matched consensus on ≥90% of validation sources, and that rests on ≥10 sources. All judgment-item and review-track scores are verified by a person at the cited location. If audit agreement on auto-accepted scores falls below 85%, auto-accept is withdrawn.

**GSRRF-55 Quality assessment.** The rubric is itself the appraisal tool. Its content validity: human anchor revision (Anchor_Revision) and three outside experts (Expert_Review; I-CVI = 1.0 to keep an item unchanged, S-CVI/Ave ≥ 0.90). [CONFIRM: three experts rated before freeze]

**GSRRF-56 Synthesis plan.** Report item profiles per source and per track, not single totals. Domain scores (Design, Comparison, Reporting) and CC shown beside any tier. Tiers, if used, by rank-based thirds; absolute bands (1.5 / 1.0) descriptive only. "Most discriminating item" is exploratory with leave-one-item-out. COI and track comparisons with exact tests (Mann-Whitney / Fisher). Review sources: item profiles only.

**GSRRF-57 Inference criteria.** Validation acceptance: delta = mean(κw Tani-AI, κw Gabe-AI) − κw Tani-Gabe, 95% CI from 2,000 paper-level bootstrap resamples. Non-inferior if the lower bound > −0.15; inferior if the upper bound < −0.15; otherwise inconclusive, and humans score the main corpus. [TEAM: decide before registering whether the AI must also pass the proposed checks P1-P3 in `agreement.py`. As written, rows where the AI answers NA or UNCLEAR are dropped, so an AI can pass by skipping hard items; see `analysis/simulations/README.md`.] Per item: AI-assisted only if consensus-vs-AI exact agreement ≥ 70% and off-by-2 on at most [TEAM: 10% / at most one source]. Margin rationale: published LLM risk-of-bias studies report AI-human κw of about 0.3-0.5 [CHECK citations].

**GSRRF-58 Synthesist blinding.** Not applicable (descriptive synthesis of scored data).

**GSRRF-59 Synthesis reliability.** One analyst runs the scripts; a second team member re-runs them from the shared data before submission.

**GSRRF-60 Reconciliation.** Discrepancies between runs resolved by fixing the code and re-running; logged.

**GSRRF-61 Publication bias.** Not tested statistically. The corpus is shaped by what is published and indexed; reported as a limitation.

**GSRRF-62 Sensitivity analyses.** (1) Agreement test with Gwet's AC2. (2) Drop-one-item and alternative weights for any aggregate. (3) Exposure: if a rater exposure is found after registration, that source analysed with and without it. (4) Indirect exposure [TEAM decision: "exclude none" plus sensitivity analysis without the indirect candidates: validation 9, 11 and 12 from the 4 Dec brief, plus 6, 15 and 19 found since].

**GSRRF-63 Justification.** Domain profiles rather than a composite follow risk-of-bias practice; the composite is kept only because the team needs tiers to compare.

**GSRRF-64 Data sharing.** Workbook export (CSV), scripts and AI logs in the public repo and on OSF at submission. Workbook sharing changed from "anyone with link" to named editors before scoring starts [CONFIRM done].

**GSRRF-65 Miscellaneous: prior exposure and validation-set replacement.** Paste `../exposure_v1/exposure_rule_v1.md` here, updated with: the confirmed locked-file papers (Khajehnejad 2025, Liu 2025 Braille; confirmed 8 Dec 2026), the reading list from the group's Notion (8 Dec 2026; added Smirnova, no change to the set), both rater statements, the re-run audit output, and the team's indirect-exposure and grey-for-grey decisions. On the inputs as of 8 Dec the replacements are 8 → 22, 10 → 23, 14 → 25, 17 → 26 and the 14/6 split holds.

---

## Before pressing submit (checklist)

- [ ] Rubric frozen; Check_Items, Rubric_Anchors exported and attached; AI-P1.1 built and its SHA-256 written in GSRRF-45.
- [ ] Rater statements Part A in; `exposure_inputs.json` marked confirmed; audit re-run; output attached.
- [ ] Team decisions recorded: indirect exposure, grey-for-grey, off-by-2, S1 string, D1-D8 in the revision packet.
- [ ] Workbook Protocol rows 19, 22, 26, 27 and Validation/Checks tabs updated to match.
- [ ] Repo commit hash recorded in GSRRF-17.
- [ ] Workbook sharing restricted.
- [ ] All [CONFIRM] and [TEAM] markers removed.
