# Oakhurst Cricket Board — renewal briefing
*As of 2026-11-01 · client C011 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 22 statements checked, 19 passed, 3 removed, 6 flagged · data confidence: High (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?  
> **Rep's context:** Renewal proposal goes out this month.

## Headline
- The notice deadline is **2026-12-02** [1] — **31 days** [2] away — and the contract does not auto-renew, so the renewal must be agreed and signed by then or the account lapses. ⚠
- Propose the renewal as a deadline-driven, value-led package that adds the women's competition coverage, but be ready to defend or drop the increase — down-sell risk is real. [3]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [4] |
| Country / owner | GB · Maya Lindgren [4] |
| Customer since | 2022-02-01 [4] |
| Contract in force | K-0019, 2025-02-01 to 2027-01-31 [5] |
| Current ARR | €164,500 [5] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-12-02 (31 days away) [5][1][2] |
| Products on contract | 4 [6] |
| Open renewal opportunity | €172,500 (Proposal), +4.9% vs current ARR [3][7] |

## Renewal position
- Contract **K-0019** [5] is active at **€164,500** [5], running to **2027-01-31** [5] with **91 days** [8]. The notice deadline is **2026-12-02** [1] (**31 days** [2] left).
- The open renewal opportunity is at **€172,500** [3] (**+4.9%** [7] vs current ARR, **€8,000** [9] more), stage **Proposal** [3], expected close **2027-01-15** [3].
- At the last renewal ARR moved **+4.1%** [10] — a modest step. The proposed increase is larger and has no usage support behind it. [11]

## Usage vs contract
- FAN_INSIGHTS is the only line growing: **+2.1%** [12] year on year, at **91%** [13] utilisation. It is closest to its cap, but still never exceeded it. ⚠
- STREAM is flat to slightly down at **-1.0%** [14], at **68%** [15] utilisation — the largest fee line at **€77,000** [16], so this is where the down-sell risk sits. ⚠
- INTEGRITY (**-4.9%** [17], **64%** [18] utilisation) and STATS_ARCHIVE (**-8.7%** [19], **63%** [20]) are both declining and well under included volume; STATS_ARCHIVE is the weakest.

## Relationship & support
- Support volume has picked up: **3** [21] tickets in the last **90 days** [22] vs **0** [23] in the window before. No P1s and none open now. ⚠
- Data accuracy is the dominant theme — **2** [24] of the recent tickets — plus one latency ticket. Average time to close is **6 days** [25]. [26] ⚠
- CSAT is too thin to rely on: only **2** [27] responses in the last year, averaging **4.5** [28], and none in the recent window.
- The notes say the client saw a record summer season for streaming and fan dashboards and wants women's competition added to the renewal scope. The streaming part does not match usage data — don't repeat it back as fact. [29]

## Check before you go
- The note from **2026-08-05** [29] says streaming had a record summer, but STREAM is **-1.0%** [14] year on year. Don't build the pitch on a streaming growth story — check what the client actually meant.
- The same note calls fan dashboards a record, but FAN_INSIGHTS is only **+2.1%** [12] year on year. It is the healthiest line, but "record" overstates it. [29]

## Recommended next steps
- Lock the proposal and get a signature before **2026-12-02** [1] — **31 days** [2] away. Without it the contract lapses, since there is no auto-renew. ⚠
- Price the women's competition addition into the **€172,500** [3] proposal and use it as the value story, rather than a flat usage-based uplift.
- Prepare a fallback: if the client pushes back on price, be ready to hold flat at **€164,500** [5] rather than risk losing STREAM (**€77,000** [16]) on a down-sell.
- Check the recent data-accuracy tickets with the client before the call — **2** [24] in the last **90 days** [22] — and address them in the renewal conversation. [26]
- Get a meeting booked with the digital director this month, ahead of the **2027-01-15** [3] opportunity close date, to confirm scope and timing. [29]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0019 |
| 2 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0019 |
| 3 | `opp:O-0010` |  | renewal opportunity stage Proposal, expected close 2027-01-15: Proposal includes added women's competition coverage |  |
| 4 | `client:C011` |  | Client record |  |
| 5 | `contracts:K-0019` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew N, signed 2025-01-22 |  |
| 6 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0019, line:L-00067, line:L-00068 +2 more |
| 7 | `calc:contract.renewal_opp.vs_current_arr_pct` | +4.9% | Proposed renewal ARR vs current ARR | opp:O-0010, contracts:K-0019 |
| 8 | `calc:contract.days_to_end` | 91 days | Days until contract end | contracts:K-0019 |
| 9 | `calc:contract.renewal_opp.vs_current_arr_eur` | €8,000 | Proposed renewal ARR minus current ARR | opp:O-0010, contracts:K-0019 |
| 10 | `calc:contract.arr_change_pct_last_renewal` | +4.1% | ARR change at last renewal (current vs previous contract) | contracts:K-0019, contracts:K-0018 |
| 11 | `contracts:K-0018` |  | renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew N, signed 2023-01-12 |  |
| 12 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +2.1% | FAN_INSIGHTS: change vs same months last year | usage:U-00899, usage:U-00903, usage:U-00907 +3 more |
| 13 | `calc:usage.FAN_INSIGHTS.utilisation_recent` | 91% | FAN_INSIGHTS: used / included volume, 2026-08 to 2026-10 | usage:U-00899, usage:U-00903, usage:U-00907 |
| 14 | `calc:usage.STREAM.yoy_pct` | -1.0% | STREAM: change vs same months last year | usage:U-00902, usage:U-00906, usage:U-00910 +3 more |
| 15 | `calc:usage.STREAM.utilisation_recent` | 68% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00902, usage:U-00906, usage:U-00910 |
| 16 | `line:L-00068` |  | Contract line |  |
| 17 | `calc:usage.INTEGRITY.yoy_pct` | -4.9% | INTEGRITY: change vs same months last year | usage:U-00900, usage:U-00904, usage:U-00908 +3 more |
| 18 | `calc:usage.INTEGRITY.utilisation_recent` | 64% | INTEGRITY: used / included volume, 2026-08 to 2026-10 | usage:U-00900, usage:U-00904, usage:U-00908 |
| 19 | `calc:usage.STATS_ARCHIVE.yoy_pct` | -8.7% | STATS_ARCHIVE: change vs same months last year | usage:U-00901, usage:U-00905, usage:U-00909 +3 more |
| 20 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 63% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00901, usage:U-00905, usage:U-00909 |
| 21 | `calc:support.tickets_recent` | 3 | Tickets opened in the last 90 days | ticket:T-0254, ticket:T-0262, ticket:T-0263 |
| 22 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C011 |
| 23 | `calc:support.tickets_previous` | 0 | Tickets opened in the 90 days before that | client:C011 |
| 24 | `calc:support.category.data_accuracy_recent` | 2 | Data accuracy tickets in the last 90 days | ticket:T-0254, ticket:T-0262 |
| 25 | `calc:support.avg_resolution_days_recent` | 6 days | Average days to close, tickets opened in the last 90 days | ticket:T-0254, ticket:T-0262, ticket:T-0263 |
| 26 | `ticket:T-0262` |  | P2 Data accuracy ticket on STREAM, opened 2026-09-04, closed: Score correction not propagated |  |
| 27 | `calc:support.csat_n_12m` | 2 | CSAT responses, last 12 months | ticket:T-0173, ticket:T-0204 |
| 28 | `calc:support.csat_avg_12m` | 4.5 | Average CSAT (1-5), last 12 months | ticket:T-0173, ticket:T-0204 |
| 29 | `note:N-012` |  | Meeting note: Season review (2026-08-05) |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
