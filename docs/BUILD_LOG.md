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
