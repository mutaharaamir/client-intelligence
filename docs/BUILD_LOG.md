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

What the first real runs found, each fixed (all but the `as_of` fix are covered by a regression test):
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
  the failure analysis in `eval/runs/haiku/README.md`. Two patterns are left as next steps rather than fixed: cross-product
  comparisons, and white-space reasons that aren't citable as a single record.
- **Removed the `claude_cli` provider after the eval.** It was a stopgap for having no key. The submission
  keeps only the API adapters plus `fake`. The committed real-model outputs and results were produced with it,
  and their headers still say `claude_cli (haiku)`.

## First run through a live API (DeepSeek)
- **Tried Gemini first.** With a Gemini key, the repo's default `gemini-2.5-flash` returned 404 (it still
  appears in the model list, but calls to it fail). The newer `gemini-4-hydrogen` and `gemini-3.8-flash` both returned 503
  ("currently experiencing high demand") on every attempt, so the requests didn't go through.
- **Switched to DeepSeek and it worked.** No code change was needed. DeepSeek's API is OpenAI-compatible, so
  it runs through the existing `openai` adapter, configured only in `.env`: `OPENAI_API_KEY=<deepseek key>`,
  `LLM_BASE_URL=https://api.deepseek.com`, `LLM_MODEL=deepseek-chat`.
- First run: `uv run brief "Halden Bet" at_risk --context "Usage feels down and they have been complaining."
  --no-cache`. Preflight passed, then 4 uncached LLM calls, 20,562 input and 3,005 output tokens, 14 s.
  Verification: 21 statements checked, 20 passed, 1 removed, 1 flagged. The cost shows as blank because
  `config/providers.yaml` has no DeepSeek prices.
- This is the first time the SDK adapter path (`_openai` in `llm/client.py`) has run against a live API.
  Before this, only the fake provider and the removed `claude_cli` stopgap had been used.
- **Next, with more time: compare models.** I'd like to run the same cases through several models (e.g.
  DeepSeek, Gemini, Claude Haiku, GPT) and compare the briefings: what each one leads with, how many
  bullets the verifier removes or flags, and whether the key signals are surfaced. `brief-eval` already
  scores this per run, so the comparison is mainly a matter of running it once per `LLM_MODEL`.

## Numbered citations
- **Why:** inline citations after every value (`**-22.6%** [calc:usage.STREAM.yoy_pct]`) made the briefing hard
  to read. The brief only asks for a source for every figure and claim, and the starter pack's tool catalogue
  allows "any consistent citation style", so the IDs moved to a footer.
- **What changed:** `render.py` now numbers citations `[1]`, `[2]`… in order of first appearance, and the same
  source always gets the same number. A Sources table at the end maps each number to its citation, with the
  value, label and input rows for computed facts. The map is also saved in `evidence.json → sources`. The
  verifier is unchanged, because it checks the writer's draft before rendering. The semantic check still sees
  raw citations inline.
- **Eval:** `number_scan.py` (still independent of the agent) reads the Sources table from the Markdown and
  skips a marker only if the table lists its number, so an unmatched `[n]` is still caught as a number.
  `eval_cli.py` resolves markers through the same table for the citations and must_cite checks, and requires a
  Sources section.
- **Checked:** new unit tests for numbering, reuse and marker resolution; 61 tests pass. An offline (fake
  model) run of all 25 clients × 4 triggers passes numbers, citations and sections 100/100. Not re-run with a
  real model, and the committed sample outputs in `eval/runs/haiku/out/` still use the old inline style.

## Eval matrix on DeepSeek
- **Run 1** (`eval/runs/deepseek-run1/`): 10/11. Every run passed numbers, citations and sections, and R3 and R4
  still caught their note/data contradictions. But the verifier removed 25 bullets (Haiku: 6), and 12 of those
  were the writer typing the support window as "last 90 days". The prompt already said never to write "90
  days", but gave no alternative. R1 failed headline because its "Risk level: HIGH" bullet had no citation and
  was removed.
- **Fix:** one line in `prompts/writer.md`: to state the support window's length, use `{{support.window_days}}`
  (the fact already existed).
- **Run 2** (`eval/runs/deepseek/`): 11/11. "90" removals 12 → 0; total removals 25 → 18; flags 14 → 18.
  The other removals moved around between runs (uncited sentences 11 → 8; a few typed numbers such as "12"
  months, "€200,000", "+10%"), which is run-to-run variance rather than the fix. "12 months" is the same
  pattern as "90 days", with no placeholder to point to yet.

## Verification notes moved out of the briefing
- The "Verification notes" section listed removed statements, with their text, at the bottom of a rep-facing
  briefing. It now goes to `verification.md` next to `briefing.md`; the briefing keeps the counts in its header
  line and the ⚠ marks on flagged statements. Eval no longer requires the section.
- The committed sample briefings were split with a one-off script (section moved verbatim), not re-generated,
  so their LLM output is unchanged.

## Review fixes: verifier number matching, negative day counts
- **Verifier loophole.** A number in the prose was allowed if it appeared anywhere in the cited record's text,
  as a substring. Digits inside dates and IDs counted, so "Renewal is 3 months late and worth 2 million",
  citing a contract row, was kept. Now only whole numbers written in the record's text count; dates and record
  IDs are removed first. Regression test: `test_verifier_rejects_digits_taken_from_dates_and_ids_in_cited_text`.
- **Negative day counts.** `contract.days_to_notice_deadline` and `opp.<id>.days_to_expected_close` went
  negative once the date had passed, and writers produced "the notice deadline passed **-31 days** ago"
  (10 instances across the DeepSeek sample briefings). A passed date now gets `days_since_notice_deadline` /
  `days_past_expected_close` (positive) plus `contract.notice_deadline_passed`, and the snapshot row says
  "passed N days ago". A test checks that no `days` fact is negative for any client.
- No prompt changed. The fake-provider run of all 100 client/trigger pairs passes the number scan, with no
  negative day counts. The Haiku and DeepSeek run 2 sample briefings predate this fix.
- **DeepSeek run 3** (`eval/runs/deepseek-run3/`), live, after the fixes: 9/11. No negative day counts (run 2
  had 6), numbers 11/11. R2 failed must_cite: the writer typed rendered numbers without placeholders, and 14 of
  19 statements were removed. C005 failed sections: the draft had no sections, which three re-runs did not
  reproduce; the likely cause is the key-by-key salvage in `writer.py`. Follow-ups: salvage per section or
  bullet, and save the raw writer reply in the trace.

## Writer hardening (after DeepSeek run 3)
- `writer.py` used to salvage a reply that failed validation one top-level key at a time, so a single
  malformed bullet dropped the whole `sections` list (likely cause of C005 in run 3). `salvage_draft` now
  validates each section and bullet on its own. Format repairs only: a bare string becomes a bullet, and a
  single citation string becomes a list. Every salvaged bullet still goes through the verifier. Dropped items
  are listed in `verification.md` as "malformed writer output" and in `trace.json`.
- `trace.json` now stores each LLM call's raw reply (`reply`), because run 3's C005 couldn't be diagnosed
  without it.
- Tests: `test_salvage_keeps_valid_bullets_when_one_is_malformed`, `test_salvage_passes_valid_reply_through_unchanged`,
  `test_malformed_writer_items_reported_and_raw_reply_traced` (68 pass).
- DeepSeek run 4 (`eval/runs/deepseek-run4/`, R2 and C005 only): both pass. Neither reply needed salvaging, so
  this shows variance, not the fix working; the unit tests cover the salvage.

## Local web page (`brief-ui`)
- Added `uv run brief-ui`: one HTML page (`src/client_intel/ui_page.html`) and a small JSON API (`ui.py`) on
  Python's built-in HTTP server, bound to 127.0.0.1. It calls the same `orchestrator.run()` as the CLI, so the
  pipeline, verifier and output files don't change. No new dependency: `ui.py` has a small Markdown-to-HTML
  converter for the subset the briefing uses, and turns `[n]` markers into links to their Sources row.
- Client resolution runs first, so an ambiguous or unknown name returns the candidates as clickable buttons
  instead of an error.
- Tests (`tests/test_ui.py`): page and API served, a full run through the fake model writes the four files,
  ambiguous name returns candidates, bad trigger is an error not a crash, converter subset. The converter was
  also checked on all 22 DeepSeek output files: every `[n]` link has a Sources row.
- Pasted meeting notes: the page can send notes with a request. `run(extra_notes=...)` adds them through
  `loader.with_extra_notes`, which returns a copy of the cached data with rows `PASTED-1`, `PASTED-2`, ... for that
  client (date defaults to `as_of`; a later date is refused). They are then just notes: cited as
  `note:PASTED-n`, read by the extractor, checked by the comparator. Tests cover the cache staying untouched, a
  future date being refused, and a pasted note's usage claim coming out "contradicted" and listed under Sources.
- Rep-focused design: removed the run trace and token/cost bar (not useful to a rep), colour per trigger, the
  headline / "Check before you go" / next steps shown as coloured boxes.

## Data gaps & confidence moved to verification.md
- Like the verification notes, the data gaps & confidence section is ancillary to a rep, so it moved out of
  `briefing.md` into `verification.md` (after the checks). It cites source rows by ID there, since that file has
  no Sources table. The briefing's header line keeps the overall level ("data confidence: Low").
- `brief-eval`: the section is no longer required in the briefing; the per-case `gaps` check reads it from
  `verification.md` (re-checked offline on the three gaps cases: all pass). The web page's second tab is now
  "Checks & data gaps". Saved runs under `eval/runs/` are left as they were generated.

## Semantic flags: a bare ⚠ in the briefing
- The checker's reason text ("⚠ *Claims every product is up…*") was clutter in a rep-facing briefing. A flagged
  sentence now carries only a small ⚠; the reason is in `verification.md`, and `evidence.json` keeps the
  reasons in the order the marks appear so the web page shows each one on hover.
- Found on a real run: a flag whose own reason ended "not a mismatch on its face — no flag" (the same noise
  as in the DeepSeek eval). `verifier.SELF_CLEARED` now drops such flags into `flags_ignored`; they're listed
  in `verification.md` as ignored, not hidden. Test: `test_flags_show_as_bare_mark_and_self_cleared_flags_are_ignored`.

## Final DeepSeek run → `sample_outputs/`
- `uv run brief-eval --run final --no-cache` on `deepseek-chat`, then moved to `sample_outputs/` as the final
  outputs. **11/11 pass every check**; 23 removed (0–7 per case), 25 flagged. No prompt changed since run 4.
- Most removals: the writer typed a euro amount (e.g. "€541,500") although the placeholder existed. C003-renewal
  lost 7 statements, 5 of them this way, so it reads thinner. A writer retry for failed bullets stays in "what I'd
  do next".
