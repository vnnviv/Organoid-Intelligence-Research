# Can an AI pass the validation test without being good? (simulation, 1 Jan 2027)

All ratings here are made up. No validation paper was scored and no real score was used.

**Why.** `agreement.py` leaves out every row where the AI answers NA or UNCLEAR. So an AI that says UNCLEAR on the items it would get wrong removes its own mistakes. The 23 Dec rigor check raised this; the simulation measures how much it matters.

**Setup.** 7 items per paper, 20 or 36 papers, two humans with the same accuracy, 300 simulated studies per row, 800 bootstrap resamples each, margin 0.15. With 300 studies, a pass rate is good to about ±6 points. "Clearly worse" means a true delta of -0.25. Human-human kappa is 0.52 in the first table; the CSVs also have 0.30 and lower.

| AI | Papers | Passes now | Passes with P1 added |
|---|---|---|---|
| As good as a person | 20 / 36 | 69% / 89% | 64% / 88% |
| As good, 5% random UNCLEAR | 20 / 36 | 72% / 89% | 57% / 81% |
| As good, 15% random UNCLEAR | 20 / 36 | 58% / 81% | 12% / 22% |
| Clearly worse, always answers | 20 / 36 | 0% / 0% | 0% / 0% |
| Clearly worse, half its errors become UNCLEAR | 20 / 36 | 10% / 17% | 0% / 0% |
| Clearly worse, all its errors become UNCLEAR | 20 / 36 | **99% / 100%** | 0% / 0% |

**P1** counts NA and UNCLEAR as answers: as far from a score as 0 is from 2, and equal to the same non-answer. The AI has to pass the current test and this version.

**P2 and P3** cover the opposite problem. If the two humans barely agree, almost any AI looks as good as a person. With human-human kappa at 0.03, an AI that guesses at random passes the current rule 36% / 42% of the time. Requiring the lower 95% bound of mean human-AI kappa to be above 0 (P2) cuts that to 2%, at no cost when human-human kappa is 0.30 or more. Requiring human-human kappa of at least 0.2 (P3) cuts it to 0%, at a small cost at kappa 0.30 (52% to 45%, 74% to 71%).

**Limits.**
- P1 is strict. A good AI that is unsure 15% of the time mostly fails. It also counts rows where both humans say NA and the AI gives a score. In the synthetic test file, 4 skipped rows and 5 such rows out of 142 are enough to miss P1.
- Results depend on the assumed rating model. An AI that turns every error into UNCLEAR is the worst case, not a prediction.
- More papers help more than any of these rules: 36 instead of 20 raises a good AI's pass rate by about 20 points.

**Status: proposed.** P1-P3 are printed by `agreement.py` in a separate block and do not change the primary result. The team decides before registration whether to adopt them.

Files: `agreement_simulation.py` (needs numpy and pandas; writes the CSVs to the current folder), `agreement_nonanswer_simulation_2027-01-01.csv`, `agreement_floor_simulation_2027-01-01.csv`.
