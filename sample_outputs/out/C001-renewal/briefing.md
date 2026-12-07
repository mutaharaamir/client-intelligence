# Halden Bet — renewal briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 17 passed, 4 removed, 1 flagged · data confidence: High (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- Notice deadline is **2026-12-02** [1] — **31 days** [2] away — and the contract auto-renews, so renewal terms must be locked before then.
- Support is the biggest derailment risk: **7** [3] tickets in the last **90 days** [4] (vs **2** [5] prior), **4** [6] of them P1, and recent CSAT of **1.25** [7].

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [8] |
| Country / owner | GB · Maya Lindgren [8] |
| Customer since | 2021-02-01 [8] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [9] |
| Current ARR | €752,000 [9] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [9][1][2] |
| Products on contract | 4 [10] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [11][12] |

## Renewal position
- Contract K-0002 runs to **2027-01-31** [9], **91 days** [13] from today; notice period is **60 days** [9], so the notice deadline is **2026-12-02** [1].
- Auto-renew is on and the notice deadline has not passed, but the open renewal opportunity O-0001 is only in Negotiation and expected to close **2027-01-15** [11] — **75 days** [14] out, after the notice date.
- Proposed renewal ARR is **€541,500** [11], **-28.0%** [12] (**-€210,500** [15]) below the current **€752,000** [9].
- Last renewal grew ARR **+8.7%** [16] (from **€692,000** [17]); this renewal would reverse that and cut a quarter of revenue.

## Usage vs contract
- LIVE_DATA is down **-36.3%** [18] year on year at **59%** [19] utilisation, and ODDS_LIVE is down **-40.0%** [20] at **58%** [21] — the two lines that justify a reduced in-play scope ask.
- ODDS_PRE is steady (**-1.2%** [22] YoY) at **85%** [23] utilisation with no overage, and STREAM is down **-9.7%** [24] at **56%** [25] — neither line supports a cut on its own.
- Overage has effectively disappeared: LIVE_DATA generated an estimated **€228** [26] and ODDS_LIVE **€21,285** [27] over the last year — the pricing model is running at included volume, not above it. ⚠

## Relationship & support
- Tickets opened in the last **90 days** [4] jumped to **7** [3] from **2** [5] in the window before (**+250.0%** [28]), with **4** [6] P1s.
- CSAT averaged **1.25** [7] in the recent window across **4** [29] responses, down from **2.22** [30] over the last year.
- Notes from the renewal pre-discussion say procurement wants a reduced in-play scope and the head of trading is trialling another in-play supplier for two leagues — both point at ODDS_LIVE as the line under attack. [31]
- Earlier notes say the client asked for a written explanation and service credits after June in-play delays; check whether those credits were ever agreed, as it bears on the renewal ask. [32]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Confirm with the client in writing before **2026-12-02** [1] that they intend to renew and on what scope, so auto-renew doesn't lock in status quo by default.
- Reconcile the proposed **€541,500** [11] to product lines: cut ODDS_LIVE/LIVE_DATA scope to match the **-40.0%** [20] and **-36.3%** [18] declines, but hold or defend ODDS_PRE and STREAM.
- Check whether the SLA service credits the client asked for after June were ever issued; settle that before negotiating price. [32]
- Move opportunity O-0001's expected close forward from **2027-01-15** [11] so terms are agreed ahead of the **2026-12-02** [1] notice deadline.

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0002 |
| 2 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0002 |
| 3 | `calc:support.tickets_recent` | 7 | Tickets opened in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +4 more |
| 4 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C001 |
| 5 | `calc:support.tickets_previous` | 2 | Tickets opened in the 90 days before that | ticket:T-0237, ticket:T-0242 |
| 6 | `calc:support.p1_recent` | 4 | P1 tickets in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0269 +1 more |
| 7 | `calc:support.csat_avg_recent` | 1.25 | Average CSAT (1-5), last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 8 | `client:C001` |  | Client record |  |
| 9 | `contracts:K-0002` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew Y, signed 2025-01-07 |  |
| 10 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0002, line:L-00005, line:L-00006 +2 more |
| 11 | `opp:O-0001` |  | renewal opportunity stage Negotiation, expected close 2027-01-15: Client asked for pricing on reduced in-play scope |  |
| 12 | `calc:contract.renewal_opp.vs_current_arr_pct` | -28.0% | Proposed renewal ARR vs current ARR | opp:O-0001, contracts:K-0002 |
| 13 | `calc:contract.days_to_end` | 91 days | Days until contract end | contracts:K-0002 |
| 14 | `calc:opp.O-0001.days_to_expected_close` | 75 days | Days until expected close | opp:O-0001 |
| 15 | `calc:contract.renewal_opp.vs_current_arr_eur` | -€210,500 | Proposed renewal ARR minus current ARR | opp:O-0001, contracts:K-0002 |
| 16 | `calc:contract.arr_change_pct_last_renewal` | +8.7% | ARR change at last renewal (current vs previous contract) | contracts:K-0002, contracts:K-0001 |
| 17 | `contracts:K-0001` |  | renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew Y, signed 2023-01-12 |  |
| 18 | `calc:usage.LIVE_DATA.yoy_pct` | -36.3% | LIVE_DATA: change vs same months last year | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 19 | `calc:usage.LIVE_DATA.utilisation_recent` | 59% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 20 | `calc:usage.ODDS_LIVE.yoy_pct` | -40.0% | ODDS_LIVE: change vs same months last year | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 21 | `calc:usage.ODDS_LIVE.utilisation_recent` | 58% | ODDS_LIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 22 | `calc:usage.ODDS_PRE.yoy_pct` | -1.2% | ODDS_PRE: change vs same months last year | usage:U-00087, usage:U-00091, usage:U-00095 +3 more |
| 23 | `calc:usage.ODDS_PRE.utilisation_recent` | 85% | ODDS_PRE: used / included volume, 2026-08 to 2026-10 | usage:U-00087, usage:U-00091, usage:U-00095 |
| 24 | `calc:usage.STREAM.yoy_pct` | -9.7% | STREAM: change vs same months last year | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 25 | `calc:usage.STREAM.utilisation_recent` | 56% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00088, usage:U-00092, usage:U-00096 |
| 26 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €228 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00053 |
| 27 | `calc:usage.ODDS_LIVE.est_overage_eur_12m` | €21,285 | ODDS_LIVE: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00050, usage:U-00054, usage:U-00058 +2 more |
| 28 | `calc:support.tickets_change_pct` | +250.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0249, ticket:T-0255, ticket:T-0259 +6 more |
| 29 | `calc:support.csat_n_recent` | 4 | CSAT responses, last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 30 | `calc:support.csat_avg_12m` | 2.22 | Average CSAT (1-5), last 12 months | ticket:T-0151, ticket:T-0169, ticket:T-0203 +6 more |
| 31 | `note:N-003` |  | Meeting note: Renewal pre-discussion (2026-10-07) |  |
| 32 | `note:N-002` |  | Meeting note: Service call (2026-06-12) |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
