# Build log

How the coding agent (Claude Code) was steered, and what had to be corrected. Newest last.

## Setup
- Profiled the starter data *before* writing any code (scratch pandas scripts) so tests could assert
  hand-checked values instead of whatever the implementation produced.
- Design agreed through a one-question-at-a-time interview with the agent; decisions recorded in the plan,
  then condensed into `CLAUDE.md` hard rules + architecture map.
- Generality is enforced mechanically: `tests/test_guards.py` fails if any record ID, client name, or
  `date.today()` appears in `src/`, `config/` or `prompts/`.
- Two subagents in `.claude/agents/`: `tool-builder` (one tool + hand-checked tests) and
  `briefing-reviewer` (read-only audit of outputs vs evidence).

## Log
- **Guard test caught the agent's own docstrings.** Example citations like `usage:U-…` with real IDs in
  docstrings tripped `test_no_record_ids…`. Kept the guard strict; replaced examples with `U-nnnnn`.
- **Zero-count facts had no provenance** (e.g. "0 P1 tickets"). The every-tool/every-client test flagged
  it. Decision: cite the client row as the query scope rather than relax the test.
- Tool tests assert values computed during profiling (independent scratch scripts), e.g. C001 notice
  deadline 2026-12-02, ODDS_LIVE −40% YoY, C006 duplicate month counted once, C004 has no YoY.
- **Fake provider from day one.** No API key was available while building, so a deterministic `fake`
  provider lets the whole DAG (planner → writer → verifier → render) run in tests. The fake writer fails
  the eval's must-surface checks (as it should — it's a template), which showed the checks discriminate.
- **Sweep with the fake provider: 100/100 client×trigger runs** complete with zero errors, numbers and
  citations checks passing — evidence the plumbing has no client-specific assumptions.
- **Finished without a key.** Committed sample outputs and eval results come from the fake provider and are
  labelled as such in the README and in every briefing header. Real-model eval, reviewer-subagent audit and
  writer-quality claims are explicitly left as not done rather than estimated.

## First real-model runs (Haiku via the Claude Code CLI)
Still no API key, so I added a test-only `claude_cli` provider: it shells out to `claude -p --model haiku`
with our runtime prompt *replacing* Claude Code's system prompt, tools disabled, settings/MCP/CLAUDE.md
not loaded, run from an empty temp dir. It exercises the real prompts and JSON parsing; it does **not**
exercise the `anthropic`/`openai` SDK adapters. Opt-in only (`LLM_PROVIDER=claude_cli`).

What the first real runs found, each fixed and covered by a regression test:
- **Bare fact ids in `cites`.** The writer put `usage.STREAM.yoy_pct` in its cites list instead of a row
  citation; the verifier (correctly, by its rules) removed 6 of 23 bullets in the Brenmoor briefing,
  including the streaming contradiction, the most important finding. Fix: a *format-only* normalisation
  (a bare/bracketed id that is a real fact becomes that fact's citation; anything else still fails) plus a
  prompt line. Test: `test_verifier_normalises_bare_fact_id_citations_but_not_fake_ones`.
- **Contradiction fallback ran in the wrong place.** Code is meant to add any contradiction the writer
  didn't raise. It ran *before* verification, so a writer bullet that raised it and was then removed
  counted as "raised", and the briefing said "No conflicts found". Moved after verification (the added
  bullets go through the same checks). Test: `test_contradiction_restored_when_writer_bullet_removed`
  (fails on the old orchestrator).
- **Planner called day counts "stale".** The model knows the real date is later than the dataset's. The
  payloads didn't include `as_of`; now they do, and the prompts say `as_of` is today.
- **Note citations rejected on upsell.** The extractor reads notes for every trigger, but `meeting_notes`
  was only optional for upsell, so note rows weren't in the evidence; the writer cited N-004/N-005 correctly
  and 4 bullets were removed. Notes are now always part of the evidence. Test:
  `test_note_rows_citable_for_every_trigger`.
- **Window lengths typed as digits** ("last 12 months", "90-day window") — removed by the verifier as
  designed; prompt now says to phrase windows in words.

Eval run 1 (before the last two fixes): 11/11 passed every check, including must_cite/headline (fake
model: 5/11). 11 bullets removed across all runs, ~35 semantic flags (mostly cross-product comparisons
like "largest line" where only one side was cited).

Eval run 2 (after the citation, fallback, notes and `as_of` fixes): 11/11; removals 11 → 6, R2's
note-citation removals gone.
- **Semantic check also lacked `as_of`.** Three run-2 flags said C001's notice deadline, 31 days away, "has
  already passed", because the checker assumed today is the real date. Same fix as the planner and writer.
  Run 3: 11/11, 6 removals, flags 31 → 24 with no date flags. The remaining flags are listed and grouped in
  the README failure analysis. Two patterns are left as next steps rather than fixed: cross-product
  comparisons, and white-space reasons that aren't citable as a single record.
- **Removed the `claude_cli` provider after the eval.** It was a stopgap for having no key. The submission
  keeps only the API adapters plus `fake`. The committed real-model outputs and results were produced with it,
  and their headers still say `claude_cli (haiku)`.
