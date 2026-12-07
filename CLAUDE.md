# CLAUDE.md — instructions for coding agents working in this repo

## What this is
A prototype **client intelligence agent**. Input: a client (ID or free-text name) + a trigger
(`renewal | meeting_prep | upsell | at_risk`) + optional rep context. Output: a ~1-page Markdown briefing where
every figure and claim is cited, plus `evidence.json` and `trace.json`.

## Hard rules (do not break these; tests enforce several of them)
1. **No figures from the LLM.** Every number in a briefing comes from a deterministic tool. The writer refers to
   numbers only via `{{fact_id}}` placeholders; code renders them. Never let a prompt ask the model to compute.
2. **No client-specific logic.** Never write a client ID (`C0xx`), client name, contract/usage/ticket ID or
   any special case for one client in `src/`, `config/` or `prompts/`. `tests/test_guards.py` fails if you do.
   Thresholds and rules must apply to every client equally.
3. **Never edit `data/`.** The starter pack is read-only input. Clean data in code (`loader.py`) and log it.
4. **`AS_OF = 2026-11-01`** (see `client_intel/config.py`). Never use `date.today()`.
5. **A missing usage month is unknown, not zero.** Never fill gaps. A `0` row is a real zero.
6. **Never add usage across products** — units differ per product.
7. **`pending_signature` contracts are not in force.** Don't count their ARR as current.
8. **Every tool output carries its source row IDs.** Every fact in the fact table must have `source_rows`
   or a `calc_id` whose inputs are row IDs.
9. When data is missing/sparse/inconsistent, surface it (data_quality / the gaps section in verification.md) — never paper over it.

## Architecture map
```
cli.py ─► orchestrator.run()            fixed DAG, every stage wrapped by @traced (trace.py)
  1 preflight        llm/ (provider detect from env, free list-models check)
  2 resolve_client   tools/resolve.py
  3 trigger config   config/triggers.yaml
  4 parallel stage   tools/* (deterministic, pandas)  +  extractor.py (LLM: notes -> claims)
  5 planner          planner.py (LLM: emphasis + rep-context claims; cannot drop required tools)
  6 extra tools
  7 fact table       facts.py (flatten tool outputs -> fact_id -> value/unit/label/source_rows)
  8 comparator       comparator.py (deterministic: claims vs facts -> "Check before you go")
  9 writer           writer.py (LLM: JSON sections with {{fact_id}} + [table:ID] citations)
 10 verifier         verifier.py (deterministic remove+flag; semantic LLM check = flag only)
 11 render           render.py (substitute values, snapshot table; verification.md = checks + data gaps & confidence) -> out/<run>/
```
- Data: `loader.py` is the only module that reads files; it returns cleaned frames + a `cleaning_log`.
- Tools: `tools/registry.py`. Add a tool = write fn returning `ToolResult`, `@register`, list it in triggers.yaml.
- Prompts live in `prompts/*.md` (runtime prompts are a deliverable — keep them readable).
- LLM layer: `llm/` — anthropic + openai SDKs, `fake` provider for tests. Keys only from env/.env.

## Commands
```bash
uv sync                                   # install
uv run pytest -q                          # unit + guard + e2e (fake LLM) tests
uv run ruff check . && uv run ruff format --check .
uv run brief "Halden Bet" at_risk --context "Usage feels down"   # needs a provider key in .env
LLM_PROVIDER=fake uv run brief C001 renewal                       # offline run
uv run brief-eval --run <name>            # eval matrix -> eval/runs/<name>/ (results + briefings)
uv run brief-ui                           # local web page (ui.py + ui_page.html) over orchestrator.run()
```

## Definition of done for any change
- `uv run pytest -q` passes and `uv run ruff check .` is clean.
- New tool => unit test with a hand-checked value from the real data.
- Prompt change => re-run `uv run brief-eval` and note the result in `docs/BUILD_LOG.md`.

## Style
- Python 3.12, type hints, pydantic models for anything crossing a stage boundary.
- Small pure functions; no global mutable state besides the cached loader.
- Don't add frameworks (LangChain, LangGraph, etc.). Plain functions.
