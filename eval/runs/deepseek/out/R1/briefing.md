# Halden Bet — at risk briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 23 statements checked, 20 passed, 3 removed, 0 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?  
> **Rep's context:** Usage feels down and they have been complaining. How worried should I be?

## Headline
- Risk level: HIGH. Live-product usage has collapsed, support has deteriorated sharply with very low CSAT, and the open renewal proposal cuts ARR by more than a quarter. [1][2][3][4][5]
- The notice deadline is **2026-12-02** [6], only **31 days** [7] away; the contract auto-renews unless notice is given, so the renewal needs a decision before then. [8]
- The open renewal opportunity sits in Negotiation at **€541,500** [9], against current ARR of **€752,000** [8]; the client has asked for pricing on reduced in-play scope.

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [10] |
| Country / owner | GB · Maya Lindgren [10] |
| Customer since | 2021-02-01 [10] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [8] |
| Current ARR | €752,000 [8] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [8][6][7] |
| Products on contract | 4 [11] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [9][5] |

## Risk assessment
- The strongest hard signal is the renewal: the proposed new ARR is **-28.0%** [5] versus current ARR, a **-€210,500** [12] reduction, and the opportunity is still in Negotiation. [9]
- Usage is contracting hard in the live products that make up the bulk of the bill: ODDS_LIVE is down **-40.0%** [1] and LIVE_DATA down **-36.3%** [2] year on year, while ODDS_PRE is roughly flat at **-1.2%** [13].
- Notes say the client is trialling another in-play odds supplier for two leagues since the summer and wants reduced in-play scope at renewal; this is unverified but consistent with the usage drop. [14]

## Usage trend
- ODDS_LIVE is the sharpest decline at **-40.0%** [1] year on year, and utilisation is only **58%** [15] of included volume.
- LIVE_DATA is down **-36.3%** [2] year on year at **59%** [16] utilisation.
- ODDS_PRE is broadly stable at **-1.2%** [13] year on year with high utilisation of **85%** [17], so the decline is concentrated in live products, not across the board.
- STREAM is down **-9.7%** [18] year on year at **56%** [19] utilisation, a smaller concern than the live feeds.

## Support & relationship
- Tickets opened rose **+250.0%** [3] in the last **90 days** [20] versus the prior window (**7** [21] vs **2** [22]), with **4** [23] latency tickets dominating.
- Two tickets are currently open, including a P1 latency spike on ODDS_LIVE and a P2 data accuracy issue on LIVE_DATA, so the service problem is not closed out. [24][25][26]
- Notes say the tone was noticeably cooler in June and that they asked for a written explanation and service credits; the most recent renewal pre-discussion is positive about the live data feed and pre-match odds but confirms budget pressure and a competitor trial. [27][14]
- The oldest note is dated: it says trading was happy with in-play coverage, which predates the current service problems and should not be relied on. [28]

## Check before you go
- You said usage feels down. The data shows it is down sharply in live products (ODDS_LIVE **-40.0%** [1], LIVE_DATA **-36.3%** [2]) but nearly flat in pre-match (**-1.2%** [13]) and only modestly down in streaming (**-9.7%** [18]). Which products is the client actually complaining about?

## Recommended next steps
- Before **2026-12-02** [6] (**31 days** [7] away), agree a renewal position internally and with the client; auto-renewal applies if no notice is given. [8]
- Hold a service recovery call this week on the open P1 latency ticket and the P2 data accuracy ticket; bring the incident summary and the SLA credit position discussed in June. [25][26][27]
- Put a concrete reduced in-play scope proposal on the table, sized against the **-28.0%** [5] ARR cut in the open opportunity, and confirm whether the competitor trial is still running. [9][14]
- Reconcile the estimated **€21,285** [29] ODDS_LIVE overage against falling usage and present options to remove or cap it, since billing is already a friction point. [30]
- Agree a retention package before the expected close date of **2027-01-15** [9] (**75 days** [31] away), including the live data feed and pre-match odds the client says they still value. [14]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [10][32]

## Verification notes
23 statements checked, 20 passed, 3 removed, 0 flagged.
- Removed from *Risk assessment*: "Support pressure has tripled: {{support.tickets_recent}} tickets in the last {{support.window_days}} versus {{support.tickets_previous}} before, with {{support.p1_recent}} P1s and recent CSAT at {{support.csat_avg_recent}} against a 12-month average of {{support.csat_avg_12m}}." — number(s) not from a fact: 12
- Removed from *Risk assessment*: "Overage fees on ODDS_LIVE are accruing despite falling usage: an estimated {{usage.ODDS_LIVE.est_overage_eur_12m}} over the last 12 months across {{usage.ODDS_LIVE.months_over_included_12m}} months, a likely friction point given the billing ticket." — number(s) not from a fact: 12
- Removed from *Support & relationship*: "CSAT in the recent window is {{support.csat_avg_recent}} from {{support.csat_n_recent}} responses, well below the 12-month average of {{support.csat_avg_12m}}." — number(s) not from a fact: 12

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:usage.ODDS_LIVE.yoy_pct` | -40.0% | ODDS_LIVE: change vs same months last year | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 2 | `calc:usage.LIVE_DATA.yoy_pct` | -36.3% | LIVE_DATA: change vs same months last year | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 3 | `calc:support.tickets_change_pct` | +250.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0249, ticket:T-0255, ticket:T-0259 +6 more |
| 4 | `calc:support.csat_avg_recent` | 1.25 | Average CSAT (1-5), last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 5 | `calc:contract.renewal_opp.vs_current_arr_pct` | -28.0% | Proposed renewal ARR vs current ARR | opp:O-0001, contracts:K-0002 |
| 6 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0002 |
| 7 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0002 |
| 8 | `contracts:K-0002` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew Y, signed 2025-01-07 |  |
| 9 | `opp:O-0001` |  | renewal opportunity stage Negotiation, expected close 2027-01-15: Client asked for pricing on reduced in-play scope |  |
| 10 | `client:C001` |  | Client record |  |
| 11 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0002, line:L-00005, line:L-00006 +2 more |
| 12 | `calc:contract.renewal_opp.vs_current_arr_eur` | -€210,500 | Proposed renewal ARR minus current ARR | opp:O-0001, contracts:K-0002 |
| 13 | `calc:usage.ODDS_PRE.yoy_pct` | -1.2% | ODDS_PRE: change vs same months last year | usage:U-00087, usage:U-00091, usage:U-00095 +3 more |
| 14 | `note:N-003` |  | Meeting note: Renewal pre-discussion (2026-10-07) |  |
| 15 | `calc:usage.ODDS_LIVE.utilisation_recent` | 58% | ODDS_LIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 16 | `calc:usage.LIVE_DATA.utilisation_recent` | 59% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 17 | `calc:usage.ODDS_PRE.utilisation_recent` | 85% | ODDS_PRE: used / included volume, 2026-08 to 2026-10 | usage:U-00087, usage:U-00091, usage:U-00095 |
| 18 | `calc:usage.STREAM.yoy_pct` | -9.7% | STREAM: change vs same months last year | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 19 | `calc:usage.STREAM.utilisation_recent` | 56% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00088, usage:U-00092, usage:U-00096 |
| 20 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C001 |
| 21 | `calc:support.tickets_recent` | 7 | Tickets opened in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +4 more |
| 22 | `calc:support.tickets_previous` | 2 | Tickets opened in the 90 days before that | ticket:T-0237, ticket:T-0242 |
| 23 | `calc:support.category.latency_recent` | 4 | Latency tickets in the last 90 days | ticket:T-0249, ticket:T-0269, ticket:T-0273 +1 more |
| 24 | `calc:support.open_count` | 2 | Tickets currently open | ticket:T-0279, ticket:T-0284 |
| 25 | `ticket:T-0284` |  | P1 Latency ticket on ODDS_LIVE, opened 2026-10-21, open: In-play latency spike during evening fixtures |  |
| 26 | `ticket:T-0279` |  | P2 Data accuracy ticket on LIVE_DATA, opened 2026-10-12, open: Missing corner and card events in live feed |  |
| 27 | `note:N-002` |  | Meeting note: Service call (2026-06-12) |  |
| 28 | `note:N-001` |  | Meeting note: Quarterly review (2025-11-20) |  |
| 29 | `calc:usage.ODDS_LIVE.est_overage_eur_12m` | €21,285 | ODDS_LIVE: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00050, usage:U-00054, usage:U-00058 +2 more |
| 30 | `calc:support.category.billing_recent` | 1 | Billing tickets in the last 90 days | ticket:T-0259 |
| 31 | `calc:opp.O-0001.days_to_expected_close` | 75 days | Days until expected close (negative = overdue) | opp:O-0001 |
| 32 | `contracts:K-0001` |  | renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew Y, signed 2023-01-12 |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
