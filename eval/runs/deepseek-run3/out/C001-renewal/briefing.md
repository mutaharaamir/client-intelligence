# Halden Bet — renewal briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 21 passed, 0 removed, 3 flagged (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- The auto-renewing contract ends **2027-01-31** [1], notice deadline **2026-12-02** [2] — only **31 days** [3] left, so any change must be agreed before then. The draft renewal of **€541,500** [4] (**-28.0%** [5] vs current) is not supported by usage: only one line (ODDS_PRE) is tight, two big lines are falling but not enough to justify a blanket cut.
- Support is the real derailment risk: P1 tickets **4** [6] in the last **90 days** [7], latency tickets **4** [8], **2** [9] still open, and CSAT **1.25** [10] — fix the service story before pushing price. [11][12]
- Propose a targeted re-scope: trim ODDS_LIVE and LIVE_DATA commitments to match falling usage, hold or grow ODDS_PRE (**85%** [13] utilised, no overage headroom), and do not sign **€541,500** [4] as-is. ⚠ *Calls 85% utilisation 'no overage headroom'; the evidence shows 85% utilisation, not overage or lack of headroom.*

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [14] |
| Country / owner | GB · Maya Lindgren [14] |
| Customer since | 2021-02-01 [14] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [1] |
| Current ARR | €752,000 [1] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [1][2][3] |
| Products on contract | 4 [15] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [4][5] |

## Renewal position
- Contract **K-0002** [1] is in force at **€752,000** [1] ARR, runs to **2027-01-31** [1], and auto-renews unless notice is given **60 days** [1] before end — notice deadline **2026-12-02** [2], **31 days** [3] away.
- The open renewal opportunity (**Negotiation** [4]) proposes **€541,500** [4], which is **-28.0%** [5] (**-€210,500** [16]) versus current ARR; next step is client asking for pricing on reduced in-play scope.
- Last renewal grew ARR by **+8.7%** [17] (previous contract **€692,000** [18]), so a **-28.0%** [5] cut now would reverse that trajectory sharply. [1]
- Expected close is **2027-01-15** [4] (**75 days** [19]), which is after the notice deadline — so the commercial shape must be agreed before **2026-12-02** [2] even if paperwork follows.

## Usage vs contract
- ODDS_PRE is the tight line: **85%** [13] utilised, zero months over included volume in the last year, and overage **€0** [20] — this line has no headroom and should not be cut. [21] ⚠ *Calls 85% utilisation 'no headroom' and asserts zero months over volume as data, but utilisation at 85% does not establish that and the note is interpretive.*
- ODDS_LIVE is genuinely down **-40.0%** [22] YoY at **58%** [23] utilisation, but still generated **€21,285** [24] overage across **5** [25] months — trim commitment, don't slash it to the bone. [26]
- LIVE_DATA is down **-36.3%** [27] YoY at **59%** [28] utilisation with negligible overage (**€228** [29]) — the weakest justification for keeping its current **€192,000** [30] fee.
- STREAM is down **-9.7%** [31] YoY at **56%** [32] utilisation with no overage — pre-match and streaming are the lines the client says it is happy with, so protect the value story there. [33][34]

## Relationship & support
- Support has deteriorated sharply: **7** [35] tickets in the last **90 days** [7] vs **2** [36] in the window before (**+250.0%** [37]), with CSAT at **1.25** [10] (vs **2.22** [38] over the year). [39]
- Latency is the recurring theme: **4** [8] latency tickets in the recent window, including repeat P1 issues on ODDS_LIVE and an outage — two tickets remain open (one P1 latency, one P2 data accuracy). [11][40][41][12] ⚠ *Describes 4 latency tickets as 'repeat P1 issues...and an outage'; of the cited tickets only two are P1 latency, one is a single P1 outage, and one is a P2 data accuracy ticket, overstating the latency/P1 pattern.*
- Notes say the client is trialling another in-play odds supplier for two leagues and procurement wants reduced in-play scope; treat that as the competitive threat driving the cut request. [34]
- The June service call note says traders suspended markets manually and asked for service credits — that remains unresolved in the record and will be raised again. [39]

## Check before you go
- Note N-001 (dated) says the client was positive about in-play coverage; does the recent support record — **4** [6] P1s and CSAT **1.25** [10] — mean that view has changed? [42]

## Recommended next steps
- Before **2026-12-02** [2] (**31 days** [3] away), agree in principle with procurement the shape of the renewal and confirm whether notice will be served or waived. [1][4]
- Prepare a re-scope proposal: reduce ODDS_LIVE and LIVE_DATA commitments to reflect **-40.0%** [22] and **-36.3%** [27] YoY declines, hold ODDS_PRE at or above current **1,280** [21] included units, and keep STREAM stable. [26][30][33]
- Escalate the two open tickets (P1 latency T-0284, P2 data accuracy T-0279) and provide a written service improvement plan before the renewal conversation — CSAT **1.25** [10] is a negotiating liability. [11][12]
- Respond to the client's request for service credits from the June call and confirm whether any credits are contractually owed under the SLA. [39]
- Quantify the competitor trial: which two leagues, what volume, and how much of ODDS_LIVE's **3,331 markets priced (thousands)** [43] recent volume is at risk — this determines how much of the cut is real versus negotiating posture. [34]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [14][18]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `contracts:K-0002` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew Y, signed 2025-01-07 |  |
| 2 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0002 |
| 3 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0002 |
| 4 | `opp:O-0001` |  | renewal opportunity stage Negotiation, expected close 2027-01-15: Client asked for pricing on reduced in-play scope |  |
| 5 | `calc:contract.renewal_opp.vs_current_arr_pct` | -28.0% | Proposed renewal ARR vs current ARR | opp:O-0001, contracts:K-0002 |
| 6 | `calc:support.p1_recent` | 4 | P1 tickets in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0269 +1 more |
| 7 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C001 |
| 8 | `calc:support.category.latency_recent` | 4 | Latency tickets in the last 90 days | ticket:T-0249, ticket:T-0269, ticket:T-0273 +1 more |
| 9 | `calc:support.open_count` | 2 | Tickets currently open | ticket:T-0279, ticket:T-0284 |
| 10 | `calc:support.csat_avg_recent` | 1.25 | Average CSAT (1-5), last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 11 | `ticket:T-0284` |  | P1 Latency ticket on ODDS_LIVE, opened 2026-10-21, open: In-play latency spike during evening fixtures |  |
| 12 | `ticket:T-0279` |  | P2 Data accuracy ticket on LIVE_DATA, opened 2026-10-12, open: Missing corner and card events in live feed |  |
| 13 | `calc:usage.ODDS_PRE.utilisation_recent` | 85% | ODDS_PRE: used / included volume, 2026-08 to 2026-10 | usage:U-00087, usage:U-00091, usage:U-00095 |
| 14 | `client:C001` |  | Client record |  |
| 15 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0002, line:L-00005, line:L-00006 +2 more |
| 16 | `calc:contract.renewal_opp.vs_current_arr_eur` | -€210,500 | Proposed renewal ARR minus current ARR | opp:O-0001, contracts:K-0002 |
| 17 | `calc:contract.arr_change_pct_last_renewal` | +8.7% | ARR change at last renewal (current vs previous contract) | contracts:K-0002, contracts:K-0001 |
| 18 | `contracts:K-0001` |  | renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew Y, signed 2023-01-12 |  |
| 19 | `calc:opp.O-0001.days_to_expected_close` | 75 days | Days until expected close | opp:O-0001 |
| 20 | `calc:usage.ODDS_PRE.est_overage_eur_12m` | €0 | ODDS_PRE: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C001 |
| 21 | `line:L-00006` |  | Contract line |  |
| 22 | `calc:usage.ODDS_LIVE.yoy_pct` | -40.0% | ODDS_LIVE: change vs same months last year | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 23 | `calc:usage.ODDS_LIVE.utilisation_recent` | 58% | ODDS_LIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 24 | `calc:usage.ODDS_LIVE.est_overage_eur_12m` | €21,285 | ODDS_LIVE: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00050, usage:U-00054, usage:U-00058 +2 more |
| 25 | `calc:usage.ODDS_LIVE.months_over_included_12m` | 5 | ODDS_LIVE: months above included volume (last 12 months) | usage:U-00050, usage:U-00054, usage:U-00058 +9 more |
| 26 | `line:L-00007` |  | Contract line |  |
| 27 | `calc:usage.LIVE_DATA.yoy_pct` | -36.3% | LIVE_DATA: change vs same months last year | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 28 | `calc:usage.LIVE_DATA.utilisation_recent` | 59% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 29 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €228 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00053 |
| 30 | `line:L-00005` |  | Contract line |  |
| 31 | `calc:usage.STREAM.yoy_pct` | -9.7% | STREAM: change vs same months last year | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 32 | `calc:usage.STREAM.utilisation_recent` | 56% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00088, usage:U-00092, usage:U-00096 |
| 33 | `line:L-00008` |  | Contract line |  |
| 34 | `note:N-003` |  | Meeting note: Renewal pre-discussion (2026-10-07) |  |
| 35 | `calc:support.tickets_recent` | 7 | Tickets opened in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +4 more |
| 36 | `calc:support.tickets_previous` | 2 | Tickets opened in the 90 days before that | ticket:T-0237, ticket:T-0242 |
| 37 | `calc:support.tickets_change_pct` | +250.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0249, ticket:T-0255, ticket:T-0259 +6 more |
| 38 | `calc:support.csat_avg_12m` | 2.22 | Average CSAT (1-5), last 12 months | ticket:T-0151, ticket:T-0169, ticket:T-0203 +6 more |
| 39 | `note:N-002` |  | Meeting note: Service call (2026-06-12) |  |
| 40 | `ticket:T-0269` |  | P1 Latency ticket on ODDS_LIVE, opened 2026-09-14, closed: Repeat: in-play latency above contractual threshold |  |
| 41 | `ticket:T-0255` |  | P1 Outage ticket on ODDS_LIVE, opened 2026-08-23, closed: In-play feed unavailable for 35 minutes |  |
| 42 | `note:N-001` |  | Meeting note: Quarterly review (2025-11-20) |  |
| 43 | `calc:usage.ODDS_LIVE.recent_units` | 3,331 markets priced (thousands) | ODDS_LIVE: units used 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
