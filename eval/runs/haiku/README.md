# Eval results: Claude Haiku via the Claude Code CLI

The real-model evaluation of the case matrix in [`eval/cases.yaml`](../../cases.yaml): the 5 sample requests
plus 6 edge cases, 11 runs in total. Raw output is in [`results.md`](results.md) and
[`results.json`](results.json), and the 11 briefings are in [`out/`](out/). The checks themselves are described in the README's
[Evaluation](../../../README.md#evaluation) section.

## Setup

No API key was available while building, so these runs used a temporary provider that sent each call to
`claude -p --model haiku` (the Claude Code CLI). The runtime prompt replaced Claude Code's system prompt, and
tools, settings and MCP were off. The provider was removed after the eval, so the submission keeps only the API
adapters.

What this tested: the real prompts, real JSON parsing, the verifier on real writing, and the semantic check.

What it did **not** test: the `anthropic` and `openai` SDK adapters in
[`llm/client.py`](../../../src/client_intel/llm/client.py). The `openai` adapter later ran live once, on DeepSeek (see
the README and [`docs/BUILD_LOG.md`](../../../docs/BUILD_LOG.md)). The matrix below has not been re-run on DeepSeek.

These runs predate numbered citations, so the briefings in [`out/`](out/) show the older inline style
(`**-22.6%** [calc:usage.STREAM.yoy_pct]`).

## Summary across rounds

There were three rounds, with fixes in between:

| | Run 1 | Run 2 | Run 3 (final) | Fake model, for comparison |
|---|---|---|---|---|
| numbers (independent scan) | 11/11 | 11/11 | 11/11 | 11/11 |
| citations | 11/11 | 11/11 | 11/11 | 11/11 |
| sections | 11/11 | 11/11 | 11/11 | 11/11 |
| must_cite / headline (did it surface the key signals?) | 11/11 | 11/11 | 11/11 | 5/11 |
| gaps | 3/3 | 3/3 | 3/3 | 3/3 |
| bullets removed by the verifier | 11 | 6 | 6 | – |
| semantic flags | ~35 | 31 | 24 | – |

Run 3 changed only the semantic check (it now gets `as_of`), so its other calls came from the cache. A full
uncached run takes about 13 minutes and uses about 325k input and 184k output tokens, roughly $0.10 at API list
prices. That is an estimate, since the calls were billed to a Claude plan.

**About the fake-model column.** The fake model ([`llm/fake.py`](../../../src/client_intel/llm/fake.py),
`LLM_PROVIDER=fake`) is the offline stand-in used by the tests. It calls no model: it returns fixed, valid JSON
for each LLM step, and its writer just lists a few facts per section as `{{fact_id}}` placeholders. So it
passes the structural checks (numbers, citations, sections, gaps) by construction, and those passes say nothing
about writing quality. The useful comparison is must_cite / headline: picking facts by name surfaces the key
signal in only 5 of 11 cases, so Haiku's 11/11 reflects real judgement. Removals and flags are blank because
the fake writer never writes a number the verifier could remove, and its semantic check always returns no
flags.

## Final run, per case

| Case | Client | Trigger | numbers | citations | sections | must_cite | headline | gaps | Removed | Flagged | Tokens in/out | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ✅ | ✅ | – | 0 | 0 | 33,818 / 20,035 | 18.7 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 1 | 32,367 / 16,035 | 18.1 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 5 | 30,425 / 18,078 | 17.3 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 0 | 29,010 / 14,327 | 17.4 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 0 | 1 | 25,402 / 14,615 | 14.4 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 1 | 24,353 / 11,759 | 15.8 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 2 | 29,176 / 15,867 | 18.4 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 0 | 1 | 30,464 / 17,502 | 20.1 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 1 | 4 | 24,044 / 13,220 | 19.0 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 4 | 32,554 / 20,286 | 23.0 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 5 | 34,690 / 20,959 | 23.2 |

"–" means the check doesn't apply to that case. Totals: 6 removals, 24 flags.

## What the first real runs broke

Each item was fixed. All but the `as_of` fix got a regression test. Details are in [`docs/BUILD_LOG.md`](../../../docs/BUILD_LOG.md).

- **Bare fact ids.** The writer cited bare fact ids, and the verifier removed 6 of 23 bullets in the Brenmoor
  briefing, including the streaming contradiction. The verifier now normalises real ids; invented ids still
  fail.
- **Contradiction fallback ran too early.** The code fallback for contradictions ran before verification, so
  the briefing said "No conflicts found" after the real conflict bullets had been removed.
- **Notes missing from evidence.** Note rows weren't evidence on upsell runs, so correct note citations were
  rejected. Notes are now always evidence.
- **No `as_of`.** The planner, and later the semantic check, treated day counts as stale because their payloads
  didn't include `as_of`. The model knows today's real date (December 2026), so it "corrected" the briefing;
  three flags said a deadline 31 days away had already passed.

## Failure analysis of the final run

### 6 removals

Five are bullets with no citation at all, usually a reasoning sentence. One typed a number instead of using a
placeholder. In each case the verifier applied its rule correctly; the cost is a lost sentence, never a wrong
number.

| Case | Section | Reason | Bullet (start) |
|---|---|---|---|
| R3 | Where things stand | no citation | "Without a signed renewal the contract simply ends at term end…" |
| R3 | Usage and support | number not from a fact (90) | "Service is healthy. Tickets are {{support.tickets_change_pct}} on the window before…" |
| C003-renewal | Recommended next steps | no citation | "Anchor the uplift on INTEGRITY and FAN_INSIGHTS…" |
| C003-renewal | Renewal position | no citation | "The notice deadline has passed and the contract does not auto-renew…" |
| C007-at_risk | Risk assessment | no citation | "No competitor mentions or open tickets appear in the record…" |
| C004-upsell | Growth signals in usage | no citation | "There is no volume upsell case yet…" |

### 24 flags

All flags are advisory: the bullet stays in the briefing and is marked for the rep. They fall into four groups.

**Real writer errors caught.** These are exactly what the check is for.
- R2: says STATS_ARCHIVE has the least headroom "of the three", but STREAM is at 133%.
- R3: says INTEGRITY's +3.0% year-on-year change "does not show growth".
- R5: claims overage on Live Match Data Feed and Integrity Monitoring, which are under their allowance
  (LIVE_DATA is at 94%).
- R4: attributes the 6-day average close time (all tickets in 90 days) to one STREAM ticket.
- R2: presents a rep's action from the meeting note ("look at a larger allowance") as a customer request.
- C004-upsell: "nothing has been billed" is stated from an estimated €0 overage, not billing records.

**Cross-product comparisons.** The writer made a claim about several products but cited only one product's
fact.
- R3: STREAM is "the only line over included volume".
- R5: "growth across every held product", with only WIDGETS and ODDS_LIVE shown.
- C005-meeting_prep: March "unknown across all four products", citing only LIVE_DATA.
- C007-renewal: utilisation "unknown on the other two lines", citing only LIVE_DATA.
- C004-upsell: "stayed within included volume over the last year", with only 2 months of data and some months'
  included volume unknown.

**White-space reasons not visible to the checker.** The writer correctly says a product is "often bought with"
a held product, or that a prerequisite is held. That comes from the whitespace tool, but the writer cites
`product:X`, whose row text is only the name, so the checker can't see the reasoning. This is an
evidence-presentation gap, not a writer error.
- C004-upsell (2): WIDGETS "often bought alongside LIVE_DATA"; LIVE_DATA is ODDS_LIVE's prerequisite.
- R2 (2): WIDGETS relates to held products; no Broadcaster fit, no peer adoption, prerequisite already held.
- R5 (2): pairing with ODDS_LIVE and WIDGETS, no missing prerequisite, no lost sale; no peer holds either
  product.

**Pedantic, or a citation gap rather than a wrong claim.**
- R5: "no CSAT responses in the recent window" is true (the count is 0), but the writer didn't cite that count.
- R3 (2): "nothing has been drafted", citing only the count of drafted-but-unsigned contracts (0).
- R3: buffering "scored lower on satisfaction", citing tickets that carry no satisfaction data.
- R4: the evidence gives only the age of the latest meeting note, not that it is the only one.
- C007-at_risk: "service issues are not the source of the lapse" rests on one ticket's resolution time.
- C001-renewal: "no overage on live streaming", citing utilisation and year-on-year change but no overage
  figure.

### What a reader should take from it

The numbers are safe by construction: 11/11 runs pass the independent number scan. The remaining risk is in
qualitative framing, which the flags make visible rather than prevent. Two of the flag groups point to fixes
already listed under Known limitations in the README: ranking facts computed by code for cross-product
comparisons, and a `whitespace:<product>` citation that carries the scored reasons.

## Not covered

- **Variance.** Each case ran once, and reruns hit the cache.
- **Other providers and models.** Only Haiku, through the CLI.
- **A real-model sweep.** The 100-run sweep (all 25 clients × 4 triggers) used the offline fake model only.
  Through the CLI it would take about two hours.
- **Human review of usefulness** beyond my own reading of the briefings.

## How to re-run

```bash
cp .env.example .env    # set one key
uv run brief-eval --run <name>   # writes eval/runs/<name>/: results.md, results.json, out/<case>/
```

The CLI provider used for these results has been removed, so a re-run goes through an API adapter and needs a
key.
