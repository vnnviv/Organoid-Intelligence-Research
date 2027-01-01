# AI validation run: prep and run-day guide (draft, 8 Dec 2026)

Goal: the agreement result by 28 May 2027 (proposed date, not yet agreed by the whole team; updated 2 Jan 2027). This file lists what has to exist before the run, what was tested on 8 Dec, and the exact steps on the day.

## What the 28 May date depends on

The AI runs are the quick part (an hour or two). The date really depends on the humans: Tani and Gabe have to score 20 sources blind and agree a consensus before the AI answers are pasted in. Working backwards:

| By | What | Who |
|---|---|---|
| 19 Mar at the earliest | Rubric frozen; AI-P1.1 built (`build-prompt`), hash recorded | Vivian + reviser |
| 2 Apr | OSF registration (validation set frozen there) | team |
| 2-5 Apr | Full texts collected and frozen (below); both AI runs done; outputs kept private | Vivian |
| 5 Apr - 14 May | Blind human scoring, ~20 sources × 2 raters (roughly 45-60 min per source each, about 15-20 h per rater) | Tani, Gabe |
| 14-21 May | Consensus | Tani, Gabe |
| 21-28 May | Paste AI rows, run `agreement.py`, write up | Vivian |

The human block is the tightest. If Tani and Gabe can't do about 3 hours a week each from 5 April to 14 May, the date slips.

## Tested on 8 Dec (mock model, no API key)

- `build-prompt` on Check_Items and Rubric_Anchors exported from the 9 Nov workbook snapshot: works, 6.1k-character prompt.
- `score --provider mock` for two "models", then `agreement.py --score`: works end to end; outputs are in the right shape for the Checks and Validation tabs.
- Guard rails work: texts under 2,000 characters are refused and logged.

## Fixed on 8 Dec (in this PR)

1. **The Anthropic path would have failed on every call.** `run_ai.py` sent `temperature` to Claude. The AI_Prompt tab names Claude Opus 5.5, and current Claude models (Opus 4.7 and later, Sonnet 5+, Haiku 5+) reject `temperature` with an error. The script now leaves it out for those models, sends an explicit effort level (`--effort`, default `high`), and logs `temperature_sent` and `effort_sent` in `calls.jsonl`. Older models still get `temperature`.
2. **Thinking tokens count against `--max-tokens`.** Current Claude models always think, and the old default of 4,000 could cut the JSON reply off. Default is now 16,000.
3. **A missing text file crashed the whole run.** It's now logged as a failure for that source and the run continues.

Not changed: there is no dated snapshot ID for current Claude models (the ID `claude-opus-5-5` is complete as is), so reproducibility rests on recording the model ID, run date, `model_reported`, effort and prompt hash. Say this in the Methods. The OpenAI path was not re-checked against current OpenAI models; check the model ID and parameters on run day.

## Still open before the run

1. **Rubric gaps from the revision packet** (`../rubric/rubric_v1_2_revision_packet.md`): SR has no NA path for the two grey sources; gated checks are not marked; the claim log is not in the prompt. Any fix to Check_Items changes the prompt, so make them before building AI-P1.1.
2. **Choose model 2.** Must be a different provider from Claude. Record the exact, dated ID if the provider has one.
3. **API keys and budget.** 20 sources × 2 models × up to 3 attempts. Full texts run roughly 15-45k tokens each, so expect roughly 1-2M input tokens per model per full pass (the script cuts texts at 180k characters). Check prices on run day.
4. **Full texts.** See next section.
5. **Where the outputs live.** This repo is public. AI outputs for the validation set must not be visible to Tani or Gabe before consensus, so `run_*/` and `texts/` are now in `.gitignore`. Keep the outputs in a private Drive folder until the consensus is done.

## Full texts: one frozen file per source, the same for AI and humans

`validation_sources_v1.csv` lists the 20 sources after the provisional replacements (8 → 22, 10 → 23, 14 → 25, 17 → 26), with the text-file path `run_ai.py` expects. For each source:

1. Get the version of record (preprint only if there's no published version). Six of the 20 are preprints with DOIs or arXiv IDs; check each for a published version first, since protocol says score the version of record.
2. Make a `.txt` with plain `pdftotext paper.pdf texts/valNN_....txt` (no `-layout`: on 8 Dec, `-layout` padded val. 16 and 20 past the 180,000-character cut in `run_ai.py`, so the model would have lost part of the methods; without it every collected text is under 170,000). Check it has the methods and figure legends, not just the abstract.
3. Fill "Version used", "Date text frozen" and the SHA-256 (`certutil -hashfile file SHA256` on Windows) in the CSV. Give Tani and Gabe the same PDF.
4. Grey sources: val. 9 (FinalSpark homepage) changes over time, so everyone must score the same archived snapshot. The Wayback Machine has one from 23 Oct 2026 (`web.archive.org/web/20261023025941/https://finalspark.com/`). Val. 18 (InsightAce market report) may be a paid report; confirm what text the team actually has. If it's only a sales summary, it may fail inclusion rule I3, and that should be settled before registration, not on scoring day.
5. `texts/` stays out of git (copyright).

If the team settles indirect exposure as "exclude", validation 6, 9, 11, 12, 15 and 19 change (there may not be enough same-track reserves) and so does this file. Re-run `exposure_audit.py` and regenerate the list.

## Run day (Windows CMD, from `oi-review\analysis`)

```
python run_ai.py build-prompt --check-items Check_Items.csv --anchors Rubric_Anchors.csv --version AI-P1.1
set ANTHROPIC_API_KEY=...
python run_ai.py score --sources validation_sources_v1.csv --prompt prompt_AI-P1.1.md --provider anthropic --model claude-opus-5-5 --effort high --rater "AI model 1" --out run_ai1
set OPENAI_API_KEY=...
python run_ai.py score --sources validation_sources_v1.csv --prompt prompt_AI-P1.1.md --provider openai --model <exact id> --max-tokens 32000 --rater "AI model 2" --out run_ai2
```

Then check `run.json` in each folder: `scored` should be 20 and `failed` empty. Re-run only failed sources (make a CSV with just those rows; `calls.jsonl` appends). Write the prompt hash, model IDs, effort and dates on the Protocol tab.

Do a one-source smoke test with each real model a few days before, so a provider error doesn't eat the day. That test uses a validation source, so keep its output private like the rest.

## After consensus

Paste `run_ai1/checks.csv` and `run_ai2/checks.csv` into the Checks tab (AI rows), `judgment.csv` into Validation columns H and M, download Validation and Checks as CSV, then:

```
python agreement.py Validation.csv
python agreement.py --checks Checks.csv
```

When reading the `--checks` U rates, remember gated checks (CF2-5, EA2-3, RB2, UA2): if the models answer them when they don't apply, U rates there are inflated (revision packet, problem 7).
