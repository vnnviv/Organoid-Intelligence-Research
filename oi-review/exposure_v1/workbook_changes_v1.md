# Text to paste into the workbook (Protocol tab and others)

*Paste only after the exposure inputs are confirmed and both rater statements are in. Re-run `exposure_audit.py` first and copy the replacement list from its output, not from here.*

**New Protocol row: "Validation-set exposure rule (2026-11-XX, before registration and before any validation scores)"**

Before registration we found prior exposure in four validation sources. The rules each one hits:
- Khajehnejad (8): E1 public AI pilot scores, E2 scored under AI-P1.0 in the locked file, E3 cited in the pilot anchor questions, E4 reading list, E5 target of the team's Pong replication.
- Liu Braille (10): E1, E2, E3, E4.
- Kagan 2022 (14): E1 (6 items, from team notes), E5 (comparator in the Pong replication).
- Jordan FinalSpark (17): E1, E3.

Rule: a source is exposed if it meets any of E1–E6 (definitions in the OSF section). Each exposed source is replaced by the next unexposed reserve of the same track in row-26 order. The 14/6 split is kept. Applied by exposure_audit.py on [date], inputs confirmed by Vivian: 8 → reserve 22, 10 → 23, 14 → 25, 17 → 26 [copy from the final audit output]. The 12 Nov swap proposal (21/22) is withdrawn: it changed the split to 13/7 and left Kagan and Jordan in the set. Exposed sources stay in the main corpus with mandatory human verification. Team decision on indirect exposure (same company or group): [record decision].

**Edit row 26:** change "Validation extension list (sources 21-30, use in this order if capacity allows)" to "Validation reserve and extension list (sources 21-30): used in this order first to replace exposed sources (same track), then to extend if capacity allows."

**Edit row 22 (Validation set):** change "three of them (Khajehnejad, Liu Braille, Jordan FinalSpark) had an earlier exploratory AI pass, which is disclosed" to "four of them (Khajehnejad, Liu Braille, Jordan FinalSpark, Kagan 2022) have AI pilot scores in a public file and are replaced under the exposure rule (row [new])."

**Edit row 27 (Registration timing):** change "two sources had an exploratory AI scoring pass" to "five sources have AI pilot scores in a public file committed on 1 Nov 2026, and two were scored under AI-P1.0 in a locked file (Khajehnejad 2025 and Liu 2025 Braille); see the prior-exposure section."

**Edit row 19 (AI pilot file):** it already says 5 papers. Add "committed to the public GitHub repo on 1 Nov 2026 (07fba45)."

**Validation tab:** column A is a formula from column K (Paper ID). For the 4 replaced sources, edit **K (Paper ID)** and **L (Draw order)**. Don't type into A. Check that each replacement keeps the item rows of its track (empirical: SM, UA, CT, CF, EA, RB, TR, CC).

**Checks tab:** this tab also has rows for sources 8, 10, 14 and 17 (Tani, Gabe, Consensus, AI 1, AI 2). Rule-item checks are entered here, so update those rows to the 4 replacements as well. Then check that Validation pulls the rule items from the right Checks rows.
