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
