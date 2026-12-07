# Client intelligence agent

Give it a client and a trigger. It produces a one-page briefing for a sales rep in which **every figure comes
from code and every statement is cited**, plus an evidence file and a run trace.

```bash
uv run brief "Halden Bet" at_risk --context "Usage feels down and they have been complaining."
# ✓ Using anthropic (claude-haiku-5-5)
# ✓ C001 at_risk: <n> statements checked, <n> passed, <n> removed, <n> flagged | 4 LLM calls, <tokens>, $<cost>, <s>
#   briefing: out/C001_at_risk/briefing.md   evidence: .../evidence.json   trace: .../trace.json
```

**Final outputs: [`sample_outputs/`](sample_outputs/)**. The 11-case matrix run fresh on DeepSeek on the
final code passes **11/11**, with 23 statements removed by the verifier and 25 flagged. Each case has its
briefing, verification.md, evidence and trace.

Earlier eval runs are kept per model under [`eval/runs/`](eval/runs/), each with a write-up, results and all
11 sample briefings:
- **[DeepSeek](eval/runs/deepseek/)** (`deepseek-chat` through the `openai` API adapter): run 2, with
  numbered `[n]` citations and a Sources table. **[Run 3](eval/runs/deepseek-run3/)** repeats it after the
  verifier and day-count fixes: 9/11, with both failures from writer variance (write-up in the folder).
  **[Run 4](eval/runs/deepseek-run4/)** re-ran those two cases after hardening the writer: both pass.
- **[Haiku](eval/runs/haiku/)**, via the Claude Code CLI, using a temporary test provider (since removed)
  because no API key was available while building. These briefings predate numbered citations, so they show
  the older inline style (`**-22.6%** [calc:usage.STREAM.yoy_pct]`).

`out/` is a scratch folder for your own runs and is gitignored. See [Evaluation](#evaluation).

## How to run it (clean checkout)

Requires [uv](https://docs.astral.sh/uv/). Python 3.12 is fetched automatically.

```bash
uv sync
cp .env.example .env        # then set ONE key: ANTHROPIC_API_KEY, OPENAI_API_KEY, GEMINI_API_KEY or OPENROUTER_API_KEY
uv run brief "<client name or ID>" <renewal|meeting_prep|upsell|at_risk> [--context "..."]
uv run brief-ui              # or: a local web page at http://127.0.0.1:8765
```

- **Bring any key.** The provider is detected from whichever key variable is set, and a cheap default model
  is used ([`config/providers.yaml`](config/providers.yaml)). `LLM_MODEL` overrides the model. `LLM_BASE_URL`
  points at any OpenAI-compatible endpoint (Ollama, Groq, Azure, vLLM, DeepSeek). For example, DeepSeek is
  `OPENAI_API_KEY=<deepseek key>`, `LLM_BASE_URL=https://api.deepseek.com`, `LLM_MODEL=deepseek-chat`.
- **Fail fast on a bad key.** Startup makes a free "list models" call and either prints
  `✓ Using <provider> (<model>)` or stops with a plain message, such as "ANTHROPIC_API_KEY was rejected (401)",
  "no credit left", or "model not found: set LLM_MODEL".
- **No key?** `LLM_PROVIDER=fake uv run brief C001 renewal` runs the whole pipeline offline with a deterministic
  stand-in model. Useful for checking the plumbing; the writing is deliberately dumb.
- **Web page.** `uv run brief-ui` opens a small local page for reps ([`ui.py`](src/client_intel/ui.py),
  [`ui_page.html`](src/client_intel/ui_page.html)): pick a client (with suggestions) and a trigger, and add
  optional context. Reps can also paste meeting notes: they are added for that briefing only, as
  `note:PASTED-n`, and go through the same extractor, claim checks and citations as stored notes
  (`loader.with_extra_notes`, which copies the cached data and never changes it). The briefing appears below the form, with hoverable `[n]` citations and a second tab
  ("Checks & data gaps") showing `verification.md`. An ambiguous name shows the candidate clients to pick from. It
  calls the same `orchestrator.run()` as the CLI and writes the same files to `out/`. Python's built-in HTTP
  server, bound to 127.0.0.1, no new dependencies. Works offline with `LLM_PROVIDER=fake`.
- Other commands:
  - `uv run pytest -q` runs the unit, guard and end-to-end tests (no key needed).
  - `uv run brief-eval` runs the evaluation matrix.
  - `uv run brief-eval --sweep` runs all 25 clients × 4 triggers.
  - `--no-cache` forces fresh LLM calls.

Each run writes `out/<client_id>_<trigger>/` containing:

| File | Contents |
|---|---|
| `briefing.md` | The briefing, for the rep |
| `verification.md` | The ancillary detail, kept out of the briefing so the rep reads only what matters: what the verifier removed (with the reason), what the semantic check flagged, and the **Data gaps & confidence** section. The briefing's header line gives the verification counts and the overall data confidence |
| `evidence.json` | Every fact with its value, display string, label and source rows. Also data issues, claim checks, raw tool outputs, the citation-number map (`sources`), the writer's draft *before* verification, and what the verifier removed or flagged |
| `trace.json` | Every stage, with start offset, duration, thread, LLM tokens and cost, and stage-specific info |

## Design

### Flow: a fixed DAG with no framework
```
 request ─► preflight ─► resolve client ─► trigger config (triggers.yaml)
                                               │
              ┌────────────── parallel ────────┴──────────────────────┐
              │ deterministic tools (pandas)        LLM notes extractor│
              │ contract · usage · support · pipeline   notes → claims │
              │ notes · whitespace · profile · data quality            │
              └──────────────────────────┬─────────────────────────────┘
                                         ▼
          LLM planner (emphasis + checkable claims in the rep's context; may add tools, never drop them)
                                         ▼
          fact table  ─►  claim checks (code: notes / rep claims vs data)  ─►  LLM writer ({{fact_id}} placeholders)
                                         ▼
          verifier: deterministic gate (remove + list)  ─►  semantic LLM check (flag only)  ─►  render
```
[`orchestrator.py`](src/client_intel/orchestrator.py) is one readable function. I chose a fixed pipeline over
an autonomous tool-calling loop because the work is the same shape every time. A fixed DAG is predictable,
cheap, easy to trace, and easy to test, and the brief values "as simple as works".

| Step | What it does | Model? |
|---|---|---|
| Resolve | ID, then exact name, then fuzzy match. Stops with candidates if ambiguous ("Media" → asks); never guesses | no |
| Trigger config | [`config/triggers.yaml`](config/triggers.yaml) sets the required tools, sections, emphasis, key questions and thresholds per trigger | no |
| Tools | 9 deterministic pandas tools. Each returns facts (`fact_id`, value, unit, label, **source row IDs**) plus records the writer can cite | no |
| Notes extractor | Turns free-text meeting notes into structured claims (topic, product, direction, stated %, verbatim quote) | **yes** |
| Planner | Picks 2–4 lead findings and extracts checkable claims from the rep's context (e.g. "growing fast" → usage up). It may add tools from an allow-list but cannot remove required ones | **yes** |
| Claim checks | Code compares each claim with the facts: usage direction vs year on year (±5% counts as flat), a stated renewal % vs the CRM opportunity vs ARR, complaints vs the ticket trend. Contradictions become "Check before you go" items | no |
| Writer | Writes structured JSON sections. **It never types a number:** it refers to `{{usage.ODDS_LIVE.yoy_pct}}` and code substitutes the value and citation. Non-numeric claims cite rows (`[note:N-003]`, `[ticket:T-0284]`) | **yes** |
| Verifier | A deterministic gate, then an advisory semantic check (below) | gate: no; check: **yes** |
| Render | Values, citations, account snapshot table, Sources table; `verification.md` with the checks and the data gaps & confidence section. All code | no |

**Where the model is used and why.** The model is used only where language is the job:
- reading notes
- interpreting the rep's request
- choosing emphasis
- writing
- judging whether wording matches evidence

Everything numeric, every threshold and every confidence level is code. This makes figures correct by
construction and makes behaviour the same for every client.

### Key decisions
- **No agent framework.** LangGraph and similar would add overhead for a flow that is the same shape every
  time. An agent SDK (e.g. the Claude Agent SDK) would make the run more autonomous but give less
  deterministic control, and control is what keeps the numbers right. So the flow is plain functions.
- **Config plus a model for each trigger.** There are only four triggers, but any number of clients. Each
  trigger's tools, sections and emphasis are fixed in YAML. The planner reads the rep's context and can add
  tools, never drop them. In practice only `whitespace` can be added today, because the other tools are
  already required for every trigger.
- **Four LLM steps; the "specialists" are tools.** Extractor, planner, writer and semantic check are the only
  model calls. Data work is done by deterministic tools. I put reliability and predictability ahead of
  agents deciding what to do. The model's judgement goes into planning; the other steps are narrow, and
  checking claims against data is plain code.
- **The rep's context is a starting point, not a fact.** It may be empty (the briefing still works). When
  it isn't, its claims ("usage feels down") are checked against the data like note claims.
- **CSVs, not the SQLite copy.** Both hold the same data, and the SQLite copy stores every column as text, so
  the database adds no types or constraints. Either way the data ends up in pandas, where it is cleaned and
  every action logged (duplicates, conflicting rows, missing months). Reading the CSVs was simply the most
  direct route. `loader.py` is the only module that reads data, so switching to a database or warehouse
  changes one file.
- **Bring your own key.** Any supported provider works, with a cheap default model per provider that
  `LLM_MODEL` overrides. Gemini was too busy to test against, so the live runs used DeepSeek through the
  OpenAI-compatible adapter.

### Generality
- No logic for particular clients anywhere.
- `tests/test_guards.py` **fails the build** if any client ID, client name, record ID or system-clock call
  appears in `src/`, `config/` or `prompts/`.
- Thresholds such as "big move", "low CSAT" and "notice soon" are in config and apply to every client equally.
- `brief-eval --sweep` runs all 100 combinations of client and trigger.
- A new trigger is a YAML entry: `question`, `required_tools`, `sections`, `emphasis`.

### Numbers and citations
- Tools return each figure as a `Fact`. The fact table formats it once (e.g. `-40.0%`, `€752,000`,
  `31 days`), and that display string is stored in `evidence.json`.
- Citations are numbered markers. A rendered value is followed by its marker, e.g. `**-40.0%** [3]`, and
  non-numeric statements get a marker at the end of the sentence. Numbers follow first appearance, and the same
  source always has the same number.
- A **Sources** table at the end of the briefing maps each number to its citation. For a computed value
  (`calc:usage.ODDS_LIVE.yoy_pct`) it also shows the value, a plain-English label and its input rows (full list in
  `evidence.json → facts`). A value copied straight from a source row cites that row instead
  (`contracts:K-0002`). The same map is saved in `evidence.json → sources`.
- Key metric definitions:
  - **Usage trend:** last 3 full months vs the same 3 months a year earlier. This is the primary metric
    because usage is strongly seasonal, with a summer dip every year. Last 3 vs the previous 3 is also shown,
    labelled as seasonal.
  - **Utilisation:** used ÷ included volume.
  - **Estimated overage:** excess units × the contract's overage rate.
  - **Notice deadline:** end date − notice period.
  - **Support:** last 90 days vs the 90 days before.
  - **White space:** products not held, scored with a documented additive score (segment fit, peer adoption,
    related products, prerequisites, demand signals, recent lost opportunity). The components are shown, not
    just the total.

### Verifier: what happens when a check fails
Deterministic checks, run on every bullet:
1. Every placeholder resolves to a fact.
2. There are **no literal numbers in the prose**. Allowed exceptions: P1–P4 labels, cited record IDs, dates
   present in the evidence, and whole numbers written in the text of a record the bullet cites, such as a
   note's "+10%". Digits inside that record's dates and IDs don't count, so "3 months" can't borrow the 3
   from "2023-02-01".
3. Every bullet has a citation, and every citation exists in the evidence.
4. All required sections are present.

**A failing bullet is removed and listed in `verification.md`**, with the reason. There is no repair
loop. The reasons:
- **Safe:** nothing unsupported reaches the rep.
- **Honest:** removals are shown, not hidden.
- **Simple and cheap:** no second writer call, and the result is deterministic.

The cost is that a removed point is lost from that briefing. The removal rate is therefore tracked in the eval.

The **semantic check** is one cheap LLM call. It asks whether each statement's wording is supported by the
facts and records it cites, catching things like "growing" next to a negative number or a fact from the wrong
product. It **only flags**, because an LLM judge can also be wrong. A flagged sentence gets a small ⚠ in the
briefing with no text; the reason is in `verification.md` and shows on hover in the web page. A flag whose own
reason says there's no problem ("…not a mismatch — no flag") is ignored, and listed in `verification.md` as ignored.

A deterministic safety net also sits in front of the verifier. If the claim checks found a contradiction
that the writer didn't raise, code adds a templated "Check before you go" bullet.

### Honest data handling
[`loader.py`](src/client_intel/loader.py) is the only module that reads files, so it is the only module that
would change to read from a warehouse. It cleans on load and logs every action:
- **Duplicates:** exact duplicate rows are dropped, keeping the first. The dropped IDs are logged.
- **Same key, different values:** all rows are kept and the value is treated as unknown.
- **Missing months:** never filled in.
- **Blank included volume:** utilisation is treated as unknown.

Tools add their own issues, for example:
- short history (no year-on-year figure is computed)
- no contract in force
- usage without a contract
- stale or missing notes
- sparse CSAT
- truncated contract history

The **Data gaps & confidence** section (in `verification.md`, next to the checks; the briefing's header line
shows the overall level) lists every issue with its source rows. It also shows a per-area confidence level
(High / Medium / Low / Unknown) **computed in code** from the issues that affect that area, plus an overall level.

What the profiling found in the starter data:
- duplicate usage, contract and ticket rows
- a missing month for one client
- a client with two months of history
- a lapsed contract with a pending renewal and usage continuing
- contract history that starts later than `customer_since` for 17 clients
- meeting notes that contradict the usage data

Tests assert each of these.

## Evaluation

`uv run brief-eval` runs [`eval/cases.yaml`](eval/cases.yaml): the 5 sample requests plus 6 edge cases,
11 runs in total. Three clients each run with two triggers. Checks:

| Check | How |
|---|---|
| **numbers** | [`eval/number_scan.py`](eval/number_scan.py) **shares no code with the agent**. It reads only `briefing.md` and `evidence.json` and fails on any number in the briefing that isn't in the evidence. Citation markers are skipped only if the Sources table lists that number. Unit-tested to catch invented numbers and dates |
| **citations** | Every bullet in the written sections has a citation marker, every marker resolves through the Sources table, and every citation it resolves to exists in the evidence |
| **sections** | All required headings are present |
| **must_cite** | Per case, in the eval file only: did the writer surface the key signals? Checked via citations, e.g. R3 must cite both `usage.STREAM.yoy_pct` and the note that contradicts it |
| **headline / gaps** | Per case: headline verdict word; the data gaps section in `verification.md` discloses the planted problem |

### Results: Claude Haiku via the Claude Code CLI

No API key was available, so the real-model runs used a temporary provider that sent each call to
`claude -p --model haiku` (the Claude Code CLI). Our runtime prompt replaced Claude Code's system prompt, and
tools, settings and MCP were off. It was removed after the eval so the submission keeps only the API adapters.
It tested the real prompts, real JSON parsing, the verifier on real writing and the semantic
check. It does **not** test the `anthropic`/`openai` SDK adapters in [`llm/client.py`](src/client_intel/llm/client.py).

**Live API run (DeepSeek).** Later, I ran a briefing through the `openai` adapter against DeepSeek's
OpenAI-compatible API. Gemini was tried first: the default `gemini-2.5-flash` returned 404, and newer Gemini
models returned 503 (high demand). The run was `Halden Bet at_risk` with `deepseek-chat`: preflight passed,
4 uncached LLM calls, 14 s. 21 statements were checked: 20 passed, 1 was removed and 1 was flagged. This
confirms the `openai` adapter works end to end. The `anthropic` adapter still hasn't run against a live
API.

**DeepSeek case matrix**: full write-up in [`eval/runs/deepseek/`](eval/runs/deepseek/). Run 1 passed 10/11,
but the verifier removed 25 bullets, 12 of them because the writer typed "last 90 days". One line in the writer
prompt (use `{{support.window_days}}`) fixed that: run 2 passes **11/11**, with 18 removals and 18 flags, and
still no unsupported number in any briefing. R4's note/data contradiction was caught in run 1 but missed in
run 2, because the extractor didn't read "record season" as a direction. That is run-to-run variance in an LLM
step, and it's documented in the write-up. Run 3 ([`eval/runs/deepseek-run3/`](eval/runs/deepseek-run3/)),
after the verifier and day-count fixes, passed **9/11**. There were no negative day counts (run 2 had 6) and
still no unsupported number in any briefing. R2 failed because the writer typed numbers without placeholders
or citations, and the verifier removed 14 of 19 statements. C005 failed because the draft arrived with no
sections, which three re-runs did not reproduce. I then made the writer salvage a malformed reply bullet by
bullet and saved raw replies in `trace.json`. A targeted re-run of the two cases
([`eval/runs/deepseek-run4/`](eval/runs/deepseek-run4/)) passed both, though neither reply needed salvaging.

**Final run** ([`sample_outputs/`](sample_outputs/)): the full matrix again on DeepSeek, with `--no-cache`, on
the final code. It passed **11/11**, with 23 removals and 25 flags, and no unsupported number in any briefing.
Most removals were the writer typing a euro amount instead of its placeholder.

**Case matrix (11 runs)**: full write-up in [`eval/runs/haiku/`](eval/runs/haiku/), raw output in
[`eval/runs/haiku/results.md`](eval/runs/haiku/results.md). There were three rounds, with fixes in between. The final run:

- **11/11 on every check**: numbers (independent scan), citations, sections, must_cite/headline and gaps. The
  fake model, for comparison, surfaces the key signals in only 5/11.
- **6 bullets removed by the verifier** (11 in the first round). Five had no citation; one typed a number
  instead of using a placeholder. The cost is a lost sentence, never a wrong number.
- **24 advisory flags** (about 35 in the first round). Some are real writer errors caught, e.g. "least
  headroom of the three" when another line is at 133%. Most are cross-product comparisons citing one
  product's fact, or white-space reasons the checker can't see behind a `product:X` citation.
- **The first real runs exposed 4 bugs** that the fake model couldn't: bare fact ids, the contradiction fallback
  running before verification, note rows missing from evidence, and missing `as_of`. All four were fixed. The first three
  have regression tests; the `as_of` fix is a prompt and payload change with no test.

The numbers are safe by construction. The remaining risk is in qualitative framing, which the flags make visible
rather than prevent.

**Sweep (all 25 clients × 4 triggers = 100 runs)**, [`eval/sweep_results.md`](eval/sweep_results.md): run with
the offline fake model only. 100/100 complete with no errors and pass the numbers, citations and sections
checks, which shows the pipeline makes no client-specific assumptions. A real-model sweep would take about two
hours via the CLI and wasn't run.

**Not covered:** variance across runs (each case ran once and reruns hit the cache), other providers and
models, and a human review of usefulness beyond my own reading of the briefings.

To run it:

```bash
cp .env.example .env    # set one key
uv run brief-eval --run deepseek   # writes eval/runs/deepseek/: results.md, results.json, out/<case>/
uv run brief-eval --sweep          # without --run: out/_sweep/ and eval/sweep_results.md
```

After a real run, the `briefing-reviewer` subagent is meant to audit the briefings against their evidence.

## Known limitations
- **Whitespace demand signals** come from tickets and opportunities only. Interest expressed in notes reaches
  the writer through the extractor's claims, not through the score.
- **Claim checking covers usage, contract % and support direction.** Other claims (competitor, intent,
  sentiment) are passed through as cited context, not verified.
- **The semantic check is advisory** and uses the same small model as the writer. It can miss things or flag
  wrongly.
- **Thresholds are judgement calls** (±5% flat band, 90-day support window, 3-month usage window). They are
  global and in config, not tuned per segment.
- **Prices in `providers.yaml` are approximate**, so the cost figures in traces are estimates.
- **Real-model evals cover two models.** Haiku ran via the Claude Code CLI, and DeepSeek through the
  `openai` adapter. The `anthropic` adapter hasn't run against a live API, and the 100-run sweep used the fake
  model.
- **Cross-product comparisons aren't grounded.** "Largest line" or "fastest growing" can be stated while only
  one product's fact is cited. The semantic check flags these. A fix would be ranking facts computed by code
  (e.g. `usage.rank_by_yoy`), so the writer can cite the comparison itself.
- **White-space reasoning isn't citable as one record.** Segment fit, "often bought with" and prerequisites are
  computed, but they reach the semantic check only as separate facts, so citing `product:X` flags as
  unsupported. Next fix: give each candidate a `whitespace:<product>` citation whose text is its scored
  reasons.
- **Single-run evaluation.** Writer output varies between models and runs, and the cache makes reruns
  identical. Measuring variance would need repeated `--no-cache` runs.

## What I'd do next to make it production-ready
1. **Data:** replace the CSV loader with warehouse queries and data contracts. Run data-quality checks
   upstream and alert on them, rather than per briefing.
2. **Evaluation:**
   - a larger labelled set written with analysts (expected signals per case)
   - repeated runs to measure variance
   - comparing briefings across models (DeepSeek, Gemini, Claude, GPT): what each leads with, removal and
     flag rates, and whether key signals are surfaced. `brief-eval` already scores each run, so this means
     running it once per `LLM_MODEL` and keeping each results file
   - a rubric-based human review loop
   - testing client resolution on many more name variants (abbreviations, typos, partial names); today
     it's tested on the sample-request names, one ambiguous name and one unknown name
   - tracking removal and flag rates over time as a regression signal for prompt changes
3. **Briefing quality:** shorter, tighter writing (briefings are 860–1,400 words, more than one page), and a
   more visual layout, such as per-product usage sparklines and a risk or renewal gauge at the top.
4. **Writer robustness:**
   - **Stop the writer typing euro amounts.** This was the main weakness in the
     [final run](sample_outputs/). The writer often typed an amount such as "€541,500" in C001-renewal even
     though its placeholder (`{{contract.renewal_opp.amount_eur}}`) existed, so the verifier removed the
     statement. C003-renewal lost 7 statements, 5 of them this way, and reads thinner than the others. A
     clearer prompt rule for money, or the repair pass below, would fix it.
   - **A repair pass for removed bullets.** Today a failing bullet is removed, never repaired, so a briefing
     can lose a useful point when the writer slips (18 removals across the 11 DeepSeek cases). One targeted
     second writer call, limited to the removed bullets and verified like the rest, could recover them.
   - constrained JSON (structured outputs) where the provider supports it
5. **A thorough code review.** The code was written quickly with Claude Code. Tests and the eval check what
   it does, not how well it is written. Next would be a careful line-by-line review, starting where a bug
   would do the most harm:
   - the verifier and the independent number scan (the safety net)
   - the deterministic tools, especially window and date maths
   - the loader's cleaning rules
   - the orchestrator's error handling
6. **Product:**
   - CRM integration (a button on the account page). The local web page is a single-user demo, with no login
     and no job queue
   - caching tool outputs per day
   - a portfolio view ranking accounts by risk or growth from the same tools
7. **Ops:**
   - tracing to an observability backend
   - per-run cost budgets
   - PII review of note text sent to the LLM provider
   - provider allow-listing

## How I built it
I built this with Claude Code, in this order:

1. **Understand the task before any code.** I read the brief, the data dictionary, the tool catalogue (a
   starting point; I added tools as needed) and the sample requests. There are any number of clients but
   only four triggers, so the design centres on four trigger configs, not on clients.
2. **Profile the data with Claude.** Throwaway pandas scripts, before any agent code. What it found shaped
   the design:
   - Usage dips every summer, so year on year is the main metric; comparing with the previous period
     would mislead.
   - Request names don't match the records ("Brenmoor League" is "Brenmoor Football League"), so client
     resolution needs fuzzy matching.
   - One contract is expired with a renewal pending, so contract status needs that case. Deadlines can
     already have passed; those get a "days since" fact, because a negative count reads as "passed -31 days
     ago".
   - Renewal opportunity amount vs current ARR is a strong signal, so it is computed in the contract tool.
   - Every record has one row ID, so citations can point straight at rows.

   The tests assert these hand-checked values, not whatever the code happened to output.
3. **Interview, then rules.** Claude interviewed me one question at a time (stack, keys, planner shape,
   placeholders vs literal numbers, verifier failure policy, eval). I overrode several of its suggestions:
   no repair loop, no LLM judge, CLI first (a small local web page came last), "bring one key". The decisions went into
   [`CLAUDE.md`](CLAUDE.md): hard rules, an architecture map and a definition of done.
4. **Checks over instructions.** A guard test enforces generality, and it caught real record IDs in
   Claude's own docstrings. A `fake` provider let the whole pipeline run in tests without a key from day
   one. Two subagents: [`tool-builder`](.claude/agents/tool-builder.md) (one tool plus hand-checked tests)
   and [`briefing-reviewer`](.claude/agents/briefing-reviewer.md) (a read-only audit, not used yet).
5. **Real models, then fix what broke.** Haiku (via the Claude Code CLI) exposed four bugs the fake model
   couldn't. I fixed all four and added regression tests for three. Gemini was unavailable (404 and 503), so I switched to
   DeepSeek with no code change. Its eval showed the writer typing "90 days"; one prompt line fixed it.

Everything I had to correct is logged in [`docs/BUILD_LOG.md`](docs/BUILD_LOG.md).
