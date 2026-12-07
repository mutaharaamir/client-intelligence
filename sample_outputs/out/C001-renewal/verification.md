# Verification report: Halden Bet — renewal
*As of 2026-11-01 · client C001 · companion to briefing.md*

## Checks on the briefing
Removed statements never reach the briefing. Flagged statements stay in it, marked ⚠; the reasons are below.

21 statements checked, 17 passed, 4 removed, 1 flagged.

- Removed from *Headline*: "The open renewal opportunity proposes €541,500, {{contract.renewal_opp.vs_current_arr_pct}} versus the {{contract.arr_eur}} in force — a downgrade the usage picture only partly supports." — number(s) not from a fact: €541,500
- Removed from *Recommended next steps*: "Get status and an ETA on the two open tickets — the ODDS_LIVE latency P1 ({{ticket:T-0284}}) and the LIVE_DATA data accuracy P2 ({{ticket:T-0279}}) — before any pricing conversation." — unknown fact id(s): ticket:T-0284, ticket:T-0279
- Removed from *Usage vs contract*: "There is no uplift case on current usage: all four lines sit below included volume in the recent window, so any increase must be argued on value, not volume." — no citation
- Removed from *Relationship & support*: "Two tickets are still open: a P1 in-play latency spike on ODDS_LIVE ({{ticket:T-0284}}) and a P2 missing corner/card events on LIVE_DATA ({{ticket:T-0279}})." — unknown fact id(s): ticket:T-0284, ticket:T-0279
- ⚠ Flagged in *Usage vs contract* (not removed): Calls €21,285 overage 'effectively disappeared' when the cited value shows substantial overage on ODDS_LIVE.

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available `client:C001` `contracts:K-0001`
