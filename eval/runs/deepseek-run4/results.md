# Eval results (case matrix)

Provider: openai (deepseek-chat) via https://api.deepseek.com

| case | client | trigger | numbers | citations | sections | must_cite | headline | gaps | removed | flagged | tokens in/out | cost $ | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 3 | 3 | 16924/2134 |  | 16.55 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 4 | 21264/2578 |  | 16.84 |

## Failures and removals

- **C005-meeting_prep** verifier removed (Also worth a look): "One P1 on record in the last year: LIVE_DATA feed unavailable for {{support.window_days}} — actually a short outage in M" — number(s) not from a fact: 5
- **C005-meeting_prep** verifier removed (Where things stand): "No drafted-but-unsigned contracts and no open opportunities in the pipeline, so there is nothing in flight to point to f" — no citation
- **C005-meeting_prep** verifier removed (Usage and support): "WIDGETS is the exception at {{usage.WIDGETS.utilisation_recent}}, latest month at {{usage.WIDGETS.latest_units}} against" — number(s) not from a fact: 44
- **C005-meeting_prep** semantic flag (Headline): Claims usage is up or near-flat on all four lines and support is quiet with no open tickets, but the cited evidence only supports the ARR change and one expired contract record.
- **C005-meeting_prep** semantic flag (Usage and support): Asserts no months over included volume and no overage on all three lines, but the evidence only gives utilisation percentages, not overage or months-over data.
- **C005-meeting_prep** semantic flag (Usage and support): States no P1 or P2 in the recent window, but the cited evidence provides no ticket-priority data.
- **R2** semantic flag (Headline): 0 open opportunities does not support the claim that both deals must be opened from scratch; there is no evidence about previously opened opportunities.
- **R2** semantic flag (Growth signals in usage): 83% and 87% utilisation are normal levels, not 'heavily used' with no overage; the statement implies near-ceiling stress the evidence doesn't show.
- **R2** semantic flag (New products (white space)): The planning note says they asked about embeddable options rather than building their own, but does not confirm a 'buy rather than build' decision.
- **R2** semantic flag (Pipeline & blockers): CSAT 4.6 is the 90-day average, not the CSAT at which the outage ticket closed.
