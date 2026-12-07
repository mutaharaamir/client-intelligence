# Eval results: DeepSeek (`deepseek-chat`) via the API

The case matrix in [`eval/cases.yaml`](../../cases.yaml), run through a live API: the 5 sample requests plus 6
edge cases, 11 runs in total. Raw output is in [`results.md`](results.md) and [`results.json`](results.json).
The 11 briefings are in [`out/`](out/), each with a `verification.md` listing what the verifier removed or
flagged. The checks are described in the README's [Evaluation](../../../README.md#evaluation) section. For the
earlier Haiku run, see [`../haiku/`](../haiku/).

## Setup

- **Provider:** DeepSeek's OpenAI-compatible API through the existing `openai` adapter in
  [`llm/client.py`](../../../src/client_intel/llm/client.py). No code change was needed, only `.env`:
  `OPENAI_API_KEY=<deepseek key>`, `LLM_BASE_URL=https://api.deepseek.com`, `LLM_MODEL=deepseek-chat`.
- **Command:** `uv run brief-eval --run deepseek --no-cache`, so every call went to the API.
- **What this tests that Haiku didn't:** the real SDK adapter path, and the whole pipeline on a second model.
  It is also the first eval with numbered citations (`[n]` markers and a Sources table).
- **Two runs.** Run 1 exposed a prompt gap, which was fixed before run 2. Run 1 is kept in
  [`../deepseek-run1/`](../deepseek-run1/) for comparison; this folder is run 2.
- **Cost:** shown blank because `config/providers.yaml` has no DeepSeek prices. Each case used about 14–22k
  input and 2–3.4k output tokens over 4 LLM calls, and took 12–22 s; the whole matrix took about 2.5 minutes.

## Summary

| | DeepSeek run 1 | DeepSeek run 2 (final) | Haiku (final) | Fake model |
|---|---|---|---|---|
| numbers (independent scan) | 11/11 | 11/11 | 11/11 | 11/11 |
| citations | 11/11 | 11/11 | 11/11 | 11/11 |
| sections | 11/11 | 11/11 | 11/11 | 11/11 |
| must_cite / headline (did it surface the key signals?) | 10/11 | 11/11 | 11/11 | 5/11 |
| gaps | 3/3 | 3/3 | 3/3 | 3/3 |
| bullets removed by the verifier | 25 | 18 | 6 | – |
| … of which the writer typed "90" (days) | 12 | 0 | 1 | – |
| semantic flags | 14 | 18 | 24 | – |
| output tokens per case | ~2.4k | ~2.6k | ~17k | – |

The fake-model column is the offline stand-in used by the tests; see the note in the
[Haiku write-up](../haiku/README.md#summary-across-rounds) for how to read it.

## What run 1 found, and the fix

- **The writer typed the support window as "last 90 days".** The writer may never type a digit; numbers come
  from `{{fact_id}}` placeholders. So the verifier removed each of those bullets, 12 of the 25 removals, mostly
  in the support sections. The prompt already said never to write "90 days" but offered no alternative, even
  though a `support.window_days` fact existed.
- **R1 failed its headline check** for the same kind of reason: the bullet "Risk level: HIGH" had no citation,
  so it was removed, and the headline lost its verdict.
- **Fix:** one line in [`prompts/writer.md`](../../../prompts/writer.md): to state the support window's length,
  use `{{support.window_days}}`.
- **Result in run 2:** "90" removals 12 → 0, R1 passes, 11/11 overall. The other removals and flags moved around
  between runs; that is run-to-run variance, not the fix (see below).

## Final run, per case

| Case | Client | Trigger | numbers | citations | sections | must_cite | headline | gaps | Removed | Flagged | Tokens in/out | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ✅ | ✅ | – | 3 | 0 | 21,194 / 3,383 | 21.8 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 3 | 20,130 / 2,724 | 16.0 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 1 | 19,415 / 2,553 | 14.5 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 1 | 20,163 / 3,109 | 14.8 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 3 | 1 | 15,140 / 2,093 | 12.8 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 1 | 14,393 / 1,990 | 12.7 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 0 | 18,748 / 2,483 | 13.1 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 1 | 1 | 16,656 / 2,114 | 12.9 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 2 | 6 | 14,841 / 2,134 | 12.3 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 2 | 20,151 / 2,536 | 14.8 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 2 | 21,553 / 2,639 | 13.6 |

"–" means the check doesn't apply to that case. Totals: 18 removals, 18 flags. Briefings are 860–985 words
before the Sources table (Haiku: 990–1,400).

## Failure analysis of the final run

### 18 removals

In every case the verifier applied its rule correctly; the cost is a lost sentence, never a wrong number.

**Typed numbers (10).** The writer wrote a digit instead of using a placeholder.
- **"12" for the 12-month window (3, all in R1).** For example, "well below the 12-month average of
  {{support.csat_avg_12m}}". This is the same habit as "90 days", and there is no window placeholder for it yet.
- **Figures copied from a record (5):** "€200,000" twice (C007, the renewal amount), "+10%" (C003, from a note),
  "+5.8%" (C007-renewal), "2023" (R5, a contract start year). Each of these exists as a fact or record value
  the writer should have cited with a placeholder.
- **Small counts (2):** "4" (C003-renewal, CSAT "around 4") and "5" (C005-meeting_prep).

**No citation (8).** Usually a reasoning or summary sentence: "no line is running over included volume",
"utilisation cannot be quoted because no contract line covers usage" (both C007 cases), "don't lead with a
higher LIVE_DATA tier" (C004), "no recent lost deals" (R5). Haiku had the same pattern (5 of its 6 removals).

### 18 flags

All flags are advisory: the bullet stays in the briefing, marked ⚠, and is listed in `verification.md`.

**Real writer errors caught (6).**
- R3: swaps the CSAT figures ("a CSAT 1 response rated 4"; the evidence is 1 response averaging 4).
- C001-renewal: calls 85% utilisation "over-used" and "nearly exhausted".
- C001-renewal: frames 58% utilisation as a downsell risk alongside "5 months above included volume", mixing
  under-use and overage.
- R2: attributes the embeddable-visualisation request to the head of digital; the note says the product manager.
- C004-upsell: compares 800 API calls (in thousands) with a 2,000-unit allowance without showing they are the
  same unit.
- C007-renewal: says the one ticket was an access case closed in exactly 3 days; the evidence has only an
  average resolution time.

**White-space reasons not visible to the checker (6).** Four in C004-upsell, two in R5. As with Haiku, the
writer cites `product:X`, whose row text is only the name, so the checker can't see the whitespace tool's
segment-fit, peer and "often bought with" reasoning.

**Claims about all products from one product's fact (2).** C007-at_risk: INTEGRITY is "the only declining
product". C005-meeting_prep: March usage missing "for all four products", citing a note.

**Pedantic or wrong (4).**
- C001-renewal: the flag's own text ends "framing ok — no flag". The checker flagged a statement while saying
  it shouldn't. This is noise from the semantic check, which uses the same small model.
- C003-renewal: says the integrity note isn't "explicitly flagged as dated", but the note is marked dated.
- C004-upsell: LIVE_DATA is "the only product on the contract", which is true but not shown by the citation.
- R2: a pipeline bullet whose cited note doesn't cover all of its points.

### Contradictions between notes and data

- **R3: caught in both runs.** "Check before you go" flags the note's "up massively" against STREAM at −22.6%.
- **R4: caught in run 1, missed in run 2.** The note says "Record summer season for streaming", and STREAM is
  −1.0% year on year. In run 1 the extractor read the claim as direction "up", so the comparator marked it
  contradicted. In run 2 the extractor returned no direction for the same quote, so the comparator could only
  mark it "uncheckable", and the briefing says "No conflicts found". Haiku caught it. The code was right both
  times; the miss is variance in the extractor, an LLM step, and it shows that a superlative like "record"
  isn't reliably read as a direction. A possible fix is a line in the extractor prompt that words like
  "record", "massively" or "best ever" imply direction "up".
- **R5: correctly no conflict.** The rep's "growing fast" is true, and the briefing doesn't invent a
  contradiction.

### What a reader should take from it

- **The safety design held on a second model.** DeepSeek makes far more slips than Haiku (18 removals against
  6), and not one unsupported number reached a briefing. Every slip was removed or flagged.
- **The cost of a weaker writer is lost content, not wrong content.** In run 1 that meant whole support
  sections disappearing. One prompt line fixed the main cause.
- **The weakest link is now the extractor.** The checks downstream are deterministic, but they can only check
  claims the extractor gives them in a usable form. R4's miss is the clearest example.
- **DeepSeek writes shorter briefings** (about 2.6k output tokens against Haiku's 17k, and 860–985 words against
  990–1,400), with fewer but similar flags.

## Not covered

- **Variance, measured properly.** Two runs aren't enough to measure it, but they show it is real: removals and
  flags moved between runs, and R4's contradiction was caught once and missed once.
- **Cost.** DeepSeek prices aren't in `providers.yaml`.
- **A real-model sweep.** Only the 11 cases ran; the 100-run sweep is still fake-model only.
- **The `anthropic` adapter.** Still not run against a live API.

## How to re-run

```bash
cp .env.example .env    # OPENAI_API_KEY=<deepseek key>, LLM_BASE_URL=https://api.deepseek.com, LLM_MODEL=deepseek-chat
uv run brief-eval --run deepseek --no-cache
```
