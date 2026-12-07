# Halden Bet — at risk briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 23 statements checked, 22 passed, 1 removed, 2 flagged (details in verification.md)*

> **Rep's question:** Is this account at risk, why, and what should I do?  
> **Rep's context:** Usage feels down and they have been complaining. How worried should I be?

## Headline
- Risk is high: the proposed renewal ARR is **-28.0%** [1] versus the current contract, there are **31 days** [2] until the notice deadline, and the two in-play products are down **-40.0%** [3] and **-36.3%** [4] year on year.
- Support experience has collapsed — tickets are up **+250.0%** [5] over the last **90 days** [6], with **4** [7] P1s and average CSAT of **1.25** [8] in the recent window.
- The deal is still winnable at a defensible number: pre-match odds usage is broadly flat and **85%** [9] utilised, and the client says they remain positive on pre-match odds and the live data feed. [10] ⚠ *85% utilisation is cited as evidence of 'broadly flat' pre-match usage, but 'broadly flat' is not supported by the cited fact, and the note's positivity is separate from the utilisation figure.*

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [11] |
| Country / owner | GB · Maya Lindgren [11] |
| Customer since | 2021-02-01 [11] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [12] |
| Current ARR | €752,000 [12] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [12][13][2] |
| Products on contract | 4 [14] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [15][1] |

## Risk assessment
- The renewal opportunity in Negotiation proposes **€541,500** [15], which is **-€210,500** [16] below current ARR of **€752,000** [12]. That is a material downgrade, not a routine renewal.
- The commercial clock is tight: notice deadline is **2026-12-02** [13] (**31 days** [2] away), the contract auto-renews with **60 days** [12] notice, and the opp is expected to close **2027-01-15** [15].
- Notes say the head of trading has been trialling another in-play odds supplier since the summer and procurement wants pricing for reduced in-play scope — the proposed **-28.0%** [1] cut is consistent with that. [10][15]
- Two tickets are still open: a P1 in-play latency spike and a P2 missing live event data, both unresolved in the recent window. [17][18]
- This is product-specific, not account-wide: pre-match odds is holding (**-1.2%** [19]) while in-play odds and live data are the erosion.

## Usage trend
- ODDS_LIVE is the deepest decline at **-40.0%** [3] year on year and **-8.8%** [20] versus the previous window, at **58%** [21] utilisation — they are buying less in-play.
- LIVE_DATA is down **-36.3%** [4] year on year and **-9.7%** [22] versus the previous window, at **59%** [23] utilisation, with only **€228** [24] in overage over the last year.
- ODDS_PRE is effectively flat at **-1.2%** [19] year on year, up **+24.2%** [25] versus the previous window, and is the one line running hot at **85%** [9] utilisation.
- STREAM is down modestly at **-9.7%** [26] year on year but up **+23.2%** [27] versus the previous window, at **56%** [28] utilisation — not the source of the risk.

## Support & relationship
- Tickets opened in the last **90 days** [6] rose to **7** [29] from **2** [30] in the window before (**+250.0%** [5]), and **4** [7] of those were P1.
- CSAT averaged **1.25** [8] over **4** [31] responses in the recent window, against **2.22** [32] across the last year — the complaints are being scored as failures, not grumbles.
- Notes say the tone in the June service call was noticeably cooler and they asked for incident summaries and service credits; the client confirms this is unresolved by the open P1 latency ticket. [33][17] ⚠ *The notes do not say the client confirms the issue is unresolved; that linkage to the open P1 ticket is not in the cited evidence.*

## Check before you go
- Your read that "usage feels down" is only partly right — it is down hard in ODDS_LIVE (**-40.0%** [3]) and LIVE_DATA (**-36.3%** [4]), but ODDS_PRE is essentially flat (**-1.2%** [19]) and STREAM only modestly down (**-9.7%** [26]). Pitch around in-play, not the whole account.

## Recommended next steps
- Before **2026-12-02** [13]: confirm in writing with procurement that the auto-renewal will be superseded by the renewal deal and that they will not serve notice — protect the **€752,000** [12] base. [10][15]
- Get the open P1 in-play latency ticket and the P2 missing-events ticket to closure with a written incident summary and SLA credit position, since notes say they asked for both. [17][18][33]
- Build a two-option renewal before the notice deadline: full scope at **€752,000** [12], and a reduced in-play scope priced defensibly against the **€541,500** [15] the client is pushing toward, using the ODDS_PRE strength (**85%** [9] utilisation) as the anchor. [10]
- Ask directly how far the competing in-play supplier trial has gone and which leagues it covers, and quantify what they would lose in coverage if they cut ODDS_LIVE — the decline (**-40.0%** [3]) suggests they are already shifting volume. [10]
- Do not counter-propose more than the discount implied by the **-28.0%** [1] gap without a firm signal: the **+8.7%** [34] uplift at last renewal is likely still a sore point with their finance team. [35][10]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [11][36]

## Appendix: also worth a look
- Notes from the June service call say they asked for service credits; none appear to have been applied or recorded — worth confirming before the renewal conversation so it does not come up as a surprise. [33]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.renewal_opp.vs_current_arr_pct` | -28.0% | Proposed renewal ARR vs current ARR | opp:O-0001, contracts:K-0002 |
| 2 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0002 |
| 3 | `calc:usage.ODDS_LIVE.yoy_pct` | -40.0% | ODDS_LIVE: change vs same months last year | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 4 | `calc:usage.LIVE_DATA.yoy_pct` | -36.3% | LIVE_DATA: change vs same months last year | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 5 | `calc:support.tickets_change_pct` | +250.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0249, ticket:T-0255, ticket:T-0259 +6 more |
| 6 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C001 |
| 7 | `calc:support.p1_recent` | 4 | P1 tickets in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0269 +1 more |
| 8 | `calc:support.csat_avg_recent` | 1.25 | Average CSAT (1-5), last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 9 | `calc:usage.ODDS_PRE.utilisation_recent` | 85% | ODDS_PRE: used / included volume, 2026-08 to 2026-10 | usage:U-00087, usage:U-00091, usage:U-00095 |
| 10 | `note:N-003` |  | Meeting note: Renewal pre-discussion (2026-10-07) |  |
| 11 | `client:C001` |  | Client record |  |
| 12 | `contracts:K-0002` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew Y, signed 2025-01-07 |  |
| 13 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0002 |
| 14 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0002, line:L-00005, line:L-00006 +2 more |
| 15 | `opp:O-0001` |  | renewal opportunity stage Negotiation, expected close 2027-01-15: Client asked for pricing on reduced in-play scope |  |
| 16 | `calc:contract.renewal_opp.vs_current_arr_eur` | -€210,500 | Proposed renewal ARR minus current ARR | opp:O-0001, contracts:K-0002 |
| 17 | `ticket:T-0284` |  | P1 Latency ticket on ODDS_LIVE, opened 2026-10-21, open: In-play latency spike during evening fixtures |  |
| 18 | `ticket:T-0279` |  | P2 Data accuracy ticket on LIVE_DATA, opened 2026-10-12, open: Missing corner and card events in live feed |  |
| 19 | `calc:usage.ODDS_PRE.yoy_pct` | -1.2% | ODDS_PRE: change vs same months last year | usage:U-00087, usage:U-00091, usage:U-00095 +3 more |
| 20 | `calc:usage.ODDS_LIVE.vs_prev_pct` | -8.8% | ODDS_LIVE: change vs previous 3 months (seasonal, use with care) | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 21 | `calc:usage.ODDS_LIVE.utilisation_recent` | 58% | ODDS_LIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 22 | `calc:usage.LIVE_DATA.vs_prev_pct` | -9.7% | LIVE_DATA: change vs previous 3 months (seasonal, use with care) | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 23 | `calc:usage.LIVE_DATA.utilisation_recent` | 59% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 24 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €228 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00053 |
| 25 | `calc:usage.ODDS_PRE.vs_prev_pct` | +24.2% | ODDS_PRE: change vs previous 3 months (seasonal, use with care) | usage:U-00087, usage:U-00091, usage:U-00095 +3 more |
| 26 | `calc:usage.STREAM.yoy_pct` | -9.7% | STREAM: change vs same months last year | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 27 | `calc:usage.STREAM.vs_prev_pct` | +23.2% | STREAM: change vs previous 3 months (seasonal, use with care) | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 28 | `calc:usage.STREAM.utilisation_recent` | 56% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00088, usage:U-00092, usage:U-00096 |
| 29 | `calc:support.tickets_recent` | 7 | Tickets opened in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +4 more |
| 30 | `calc:support.tickets_previous` | 2 | Tickets opened in the 90 days before that | ticket:T-0237, ticket:T-0242 |
| 31 | `calc:support.csat_n_recent` | 4 | CSAT responses, last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 32 | `calc:support.csat_avg_12m` | 2.22 | Average CSAT (1-5), last 12 months | ticket:T-0151, ticket:T-0169, ticket:T-0203 +6 more |
| 33 | `note:N-002` |  | Meeting note: Service call (2026-06-12) |  |
| 34 | `calc:contract.arr_change_pct_last_renewal` | +8.7% | ARR change at last renewal (current vs previous contract) | contracts:K-0002, contracts:K-0001 |
| 35 | `note:N-001` |  | Meeting note: Quarterly review (2025-11-20) |  |
| 36 | `contracts:K-0001` |  | renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew Y, signed 2023-01-12 |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
