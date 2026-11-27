# Rater exposure statement

**Part A: complete before OSF registration.** **Part B: complete again on the day you start scoring.**

Rater: ____________  Date: ____________

Answer honestly. A "yes" doesn't disqualify you. Before registration, it only means that source is replaced. Don't discuss your answers with the other rater.

## Part A (before registration)

1. Have you opened `oi-review/pilot_v1/pilot_scores_ai.csv` (in the repo or in any copy)?  Yes / No / Not sure
   If yes or not sure, roughly when, and which papers? ____________
2. Have you read `oi-review/pilot_v1/pilot_findings.md` (the AI pilot write-up)?  Yes / No / Not sure
3. Have you seen any AI-generated score, summary or rubric judgment for any source in the review? This includes chat, a sync, the workbook or the locked file.  Yes / No / Not sure
   If yes, which sources? ____________
4. Did you score any source with the rubric before now? Examples are the 1 Nov plan's human pilot on four papers, or practice scoring.  Yes / No   Which? ____________
5. For each source below, tick what applies. The list is the **original** 20 validation sources plus **all** reserves 21-30, because the final set depends on your answers.

| Source | Seen AI output (E6) | Scored it before (E6) | Discussed how to score it (E6) | Read or discussed its content (record only) | None |
|---|---|---|---|---|---|
| (paste the original 20 validation sources and reserves 21-30 from `output/exposure_audit.csv`) | | | | | |

### How Vivian uses this

- **Triggers rule E6, so the source is replaced:**
  - any source named in Q1, Q3 or Q4;
  - any tick in the first three columns of Q5.
- **All of Q1 and Q2 (even if no source is named) and "Not sure" answers:**
  - A "yes" or "not sure" on Q1 with no paper named means the rater may have seen all five pilot papers. Treat every pilot paper as E6 for that rater. The four in the set are already replaced under E1.
  - A "yes" or "not sure" on Q2 replaces no source, because the anchor discussion is general. Disclose it in the OSF section.
- **"Read or discussed its content" is recorded only.** It does not trigger replacement, because reading a paper is normal rater expertise, not AI exposure. It goes into the GRRAS rater-characteristics report.

Then put the E6 sources into `exposure_inputs.json` → `rater_attestations`, re-run `exposure_audit.py`, and register the set it gives. **The set is frozen at registration.**

## Part B (the day scoring starts)

6. Since signing Part A, have you seen any AI output for, or discussed how to score, any source in the registered validation set?  Yes / No   Which? ____________

A "yes" here **does not change the set**. It is reported as a deviation (Willroth & Atherton table, with timing). That source is also analysed with and without it as a sensitivity check.

Signature (A): ____________   Signature (B): ____________
