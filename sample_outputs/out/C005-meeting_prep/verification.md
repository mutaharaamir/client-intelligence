# Verification report: Marrowfield Sports Network — meeting prep
*As of 2026-11-01 · client C005 · companion to briefing.md*

## Checks on the briefing
Removed statements never reach the briefing. Flagged statements stay in it, marked ⚠; the reasons are below.

20 statements checked, 19 passed, 1 removed, 1 flagged.

- Removed from *Usage and support*: "Support is quiet: {{support.tickets_recent}} ticket opened in the last {{support.window_days}}, {{support.open_count}} open, {{support.p1_recent}} P1 and {{support.p2_recent}} P2 in that window. But {{support.category.feature_request_recent}} of those is a feature request, and CSAT rests on {{support.csat_n_recent}} response ({{support.csat_avg_recent}}/5) — treat the score as thin, not as proof of satisfaction." — number(s) not from a fact: 5
- ⚠ Flagged in *Headline* (not removed): The cited contract record shows one contract with a term ending 2026-11-30, but the statement claims the notice deadline passed 31 days ago, whereas the cited fact shows the deadline was 2026-10-01 and the statement's own numbers say the term ends in 29 days; the 'don't renegotiate price' directive conflicts with the auto-renewal having already been triggered, which is a judgement call, but the notice deadline framing is correct — however the statement's claim that renewal 'is effectively locked' is not supported because the cited record shows the contract is active and auto-renews, yet the evidence does not establish that notice was not given.

## Data gaps & confidence
**Overall confidence: Medium** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Medium | missing month |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **warn** · missing month: LIVE_DATA: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: STATS_ARCHIVE: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: STREAM: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: WIDGETS: no usage rows for 2026-03 (unknown, not zero) 
- **info** · history truncated: customer since 2019-11-01 but earliest contract on file starts 2023-12-01; earlier contract history not available `client:C005` `contracts:K-0007`
