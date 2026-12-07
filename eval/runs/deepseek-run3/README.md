# Eval results: DeepSeek run 3 (after the verifier and day-count fixes)

Same case matrix, same model and settings as [run 2](../deepseek/) (`uv run brief-eval --run deepseek-run3
--no-cache`; DeepSeek reported `deepseek-flash` behind the `deepseek-chat` alias in both runs). The code changed
between the runs; no prompt changed:

- **Verifier:** a number in the prose may repeat a figure from a cited record only if it appears there as a
  whole number. Digits inside the record's dates and IDs no longer count.
- **Day counts:** a passed notice deadline or expected close date is now a positive "days since" fact instead
  of a negative "days to" fact.

Raw output: [`results.md`](results.md), [`results.json`](results.json); briefings in [`out/`](out/).

## Summary

| | Run 2 | Run 3 |
|---|---|---|
| all checks passed | 11/11 | **9/11** |
| numbers (independent scan) | 11/11 | 11/11 |
| citations | 11/11 | 11/11 |
| bullets removed by the verifier | 18 | 28 (14 of them in R2) |
| semantic flags | 18 | 25 |
| "passed **-N days** ago" in a briefing | 6 | **0** |

The day-count fix worked: run 2 had six negative day counts across five briefings, run 3 has none. No
unsupported number reached any briefing. The two failures are writer behaviour, not the fixes:

## Failure 1: R2 (Corvane Media, upsell): must_cite

The writer ignored the placeholder contract for this case. It typed rendered values ("133%", "€98,560",
"8.6", "80%") instead of `{{fact_id}}` placeholders, and most bullets had no citation. The verifier removed 14 of
19 statements, including the whole headline, so the briefing no longer mentions STREAM overage and fails
must_cite. Every removed number was in fact correct, but the writer did not cite it, so removal is the
intended outcome: the rep gets a thin briefing rather than an unverified one. In run 2 the same case had 1
removal, so this is run-to-run variance in the writer.

## Failure 2: C005 (Marrowfield Sports Network, meeting prep): sections

The draft that reached the verifier had three headline bullets and no sections, so all three required
sections are reported missing. The writer's reply was not saved, so the cause can't be confirmed. The likely
cause: `writer.py` salvages a reply that fails validation one top-level key at a time, so one malformed bullet
drops the whole `sections` list. Three more live runs of C005 all returned valid drafts.

## What this suggests

- Salvage a partly invalid writer reply section by section and bullet by bullet, not key by key. **Done
  after this run.**
- Save the raw writer reply in `trace.json`, so a failure like C005 can be diagnosed afterwards. **Done
  after this run.** [Run 4](../deepseek-run4/) re-ran R2 and C005: both passed, though neither used the new
  salvage path.
- R2 shows the remove-not-repair policy at its cost: safe, but the rep loses the main point. A single retry
  of the writer when most bullets fail would be worth measuring.
