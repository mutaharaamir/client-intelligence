# Halden Bet — at risk briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 23 statements checked, 23 passed, 0 removed, 2 flagged · data confidence: High (details in verification.md)*

> **Rep's question:** Is this account at risk, why, and what should I do?  
> **Rep's context:** Usage feels down and they have been complaining. How worried should I be?

## Headline
- Risk is high. Usage in the two biggest live products is down sharply year on year, support experience has collapsed, and the renewal in negotiation is priced well below current ARR while the auto-renew notice deadline is only **31 days** [1] away. ⚠
- What must happen: get a signed renewal or a priced reduced-scope option agreed before **2026-12-02** [2], or the contract auto-renews at current terms and the customer escalates. [3]

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [4] |
| Country / owner | GB · Maya Lindgren [4] |
| Customer since | 2021-02-01 [4] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [3] |
| Current ARR | €752,000 [3] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [3][2][1] |
| Products on contract | 4 [5] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [6][7] |

## Risk assessment
- Hard data: the open renewal opportunity sits in **Negotiation** [6] at **€541,500** [6], which is **-28.0%** [7] versus current ARR of **€752,000** [3].
- Hard data: contract K-0002 auto-renews unless notice is given; notice deadline is **2026-12-02** [2] (**31 days** [1] away) and the opportunity's expected close is **2027-01-15** [6], **75 days** [8] later. [3]
- Hard data: support experience has deteriorated badly — tickets opened in the last **90 days** [9] rose **+250.0%** [10] versus the window before, with **4** [11] P1s, and average CSAT is **1.25** [12].
- Notes say: the head of trading is trialling another in-play odds supplier for two leagues since the summer, and procurement wants pricing for a reduced in-play scope due to budget pressure. Treat as real but unverified. [13]

## Usage trend
- ODDS_LIVE is the largest decline: **-40.0%** [14] year on year, at **58%** [15] of included volume in the recent window.
- LIVE_DATA is close behind at **-36.3%** [16] year on year, at **59%** [17] utilisation — both big live products are running well below contracted volume.
- STREAM is down **-9.7%** [18] and ODDS_PRE is roughly flat at **-1.2%** [19], with ODDS_PRE the most fully used at **85%** [20].
- The cut in live volume matches the competitor trial and reduced in-play scope ask, so this looks like substitution rather than a general market dip. [13] ⚠

## Support & relationship
- Ticket volume in the last **90 days** [9] is **7** [21] versus **2** [22] in the prior window (**+250.0%** [10]).
- The last **90 days** [9] include **4** [11] P1s, with **4** [23] latency tickets and **1** [24] outage ticket; **2** [25] tickets are still open. [26][27]
- CSAT is **1.25** [12] on **4** [28] responses in the last **90 days** [9] — the worst signal in the account.
- Both open tickets are product-critical: a P1 in-play latency spike on ODDS_LIVE and a P2 on missing corner and card events in LIVE_DATA. [26][27]
- Notes say the tone went noticeably cooler in the June service call and the customer asked for a written explanation and service credits; the most recent note is dated **2026-10-07** [13], **25 days** [29] old. [30]

## Check before you go
- The service call note says complaints were about in-play price delays in June — but ticket volume actually rose **+250.0%** [10] versus the prior window (**7** [21] vs **2** [22]). Did you under-read the service problem last quarter? [30]
- Your read that usage feels down is only partly right: LIVE_DATA at **-36.3%** [16] and ODDS_LIVE at **-40.0%** [14] are down hard, but ODDS_PRE is **-1.2%** [19] and STREAM is **-9.7%** [18] — don't over-generalise the decline.
- The latest note (**2026-10-07** [13]) is **25 days** [29] old — has the competitor trial, procurement's reduced-scope ask or the open P1 escalated since?

## Recommended next steps
- Before **2026-12-02** [2]: send procurement a priced reduced in-play scope option against the **€541,500** [6] proposal and get written agreement on whether they intend to serve notice. [3][13]
- Today: escalate the open P1 in-play latency ticket and the open LIVE_DATA data-accuracy ticket to support leadership and give the customer named owners and a fix date. [26][27]
- This week: reconcile the **-€210,500** [31] gap between current ARR and the proposed renewal, and decide with your manager what concession (scope, credits, term) you can offer to close before **2027-01-15** [6].
- Within days: book a session with the head of trading to size the competitor trial and what would win back the two leagues, using the live volume decline (**-40.0%** [14] ODDS_LIVE, **-36.3%** [16] LIVE_DATA) as the framing. [13]
- Before the call: check whether the SLA credit terms requested in June were ever paid or answered, and bring a remediation summary. [30]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0002 |
| 2 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0002 |
| 3 | `contracts:K-0002` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew Y, signed 2025-01-07 |  |
| 4 | `client:C001` |  | Client record |  |
| 5 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0002, line:L-00005, line:L-00006 +2 more |
| 6 | `opp:O-0001` |  | renewal opportunity stage Negotiation, expected close 2027-01-15: Client asked for pricing on reduced in-play scope |  |
| 7 | `calc:contract.renewal_opp.vs_current_arr_pct` | -28.0% | Proposed renewal ARR vs current ARR | opp:O-0001, contracts:K-0002 |
| 8 | `calc:opp.O-0001.days_to_expected_close` | 75 days | Days until expected close | opp:O-0001 |
| 9 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C001 |
| 10 | `calc:support.tickets_change_pct` | +250.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0249, ticket:T-0255, ticket:T-0259 +6 more |
| 11 | `calc:support.p1_recent` | 4 | P1 tickets in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0269 +1 more |
| 12 | `calc:support.csat_avg_recent` | 1.25 | Average CSAT (1-5), last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 13 | `note:N-003` |  | Meeting note: Renewal pre-discussion (2026-10-07) |  |
| 14 | `calc:usage.ODDS_LIVE.yoy_pct` | -40.0% | ODDS_LIVE: change vs same months last year | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 15 | `calc:usage.ODDS_LIVE.utilisation_recent` | 58% | ODDS_LIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 16 | `calc:usage.LIVE_DATA.yoy_pct` | -36.3% | LIVE_DATA: change vs same months last year | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 17 | `calc:usage.LIVE_DATA.utilisation_recent` | 59% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 18 | `calc:usage.STREAM.yoy_pct` | -9.7% | STREAM: change vs same months last year | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 19 | `calc:usage.ODDS_PRE.yoy_pct` | -1.2% | ODDS_PRE: change vs same months last year | usage:U-00087, usage:U-00091, usage:U-00095 +3 more |
| 20 | `calc:usage.ODDS_PRE.utilisation_recent` | 85% | ODDS_PRE: used / included volume, 2026-08 to 2026-10 | usage:U-00087, usage:U-00091, usage:U-00095 |
| 21 | `calc:support.tickets_recent` | 7 | Tickets opened in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +4 more |
| 22 | `calc:support.tickets_previous` | 2 | Tickets opened in the 90 days before that | ticket:T-0237, ticket:T-0242 |
| 23 | `calc:support.category.latency_recent` | 4 | Latency tickets in the last 90 days | ticket:T-0249, ticket:T-0269, ticket:T-0273 +1 more |
| 24 | `calc:support.category.outage_recent` | 1 | Outage tickets in the last 90 days | ticket:T-0255 |
| 25 | `calc:support.open_count` | 2 | Tickets currently open | ticket:T-0279, ticket:T-0284 |
| 26 | `ticket:T-0284` |  | P1 Latency ticket on ODDS_LIVE, opened 2026-10-21, open: In-play latency spike during evening fixtures |  |
| 27 | `ticket:T-0279` |  | P2 Data accuracy ticket on LIVE_DATA, opened 2026-10-12, open: Missing corner and card events in live feed |  |
| 28 | `calc:support.csat_n_recent` | 4 | CSAT responses, last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 29 | `calc:notes.latest_age_days` | 25 days | Days since most recent meeting note | note:N-003 |
| 30 | `note:N-002` |  | Meeting note: Service call (2026-06-12) |  |
| 31 | `calc:contract.renewal_opp.vs_current_arr_eur` | -€210,500 | Proposed renewal ARR minus current ARR | opp:O-0001, contracts:K-0002 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
