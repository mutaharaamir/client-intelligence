# Brenmoor Football League — renewal briefing
*As of 2026-11-01 · client C003 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 14 passed, 7 removed, 1 flagged · data confidence: High (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- Contract ends **2026-12-31** [1] with no auto-renewal, and the notice deadline passed **30 days** [2] ago — you must get a signed renewal before the end date or the account lapses.
- No support or relationship red flags: **0** [3] open tickets, no P1s, CSAT steady — the real risk is the missed notice deadline and the STREAM downsell narrative.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [4] |
| Country / owner | NL · Tomas Ferreira [4] |
| Customer since | 2020-08-01 [4] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [1] |
| Current ARR | €235,000 [1] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (**passed** 30 days ago) [1][5][2] |
| Products on contract | 4 [6] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [7][8] |

## Renewal position
- The current contract (**K-0005** [1]) runs to **2026-12-31** [1]; it does not auto-renew, so if nothing is signed by then the account lapses.
- The notice deadline was **2026-10-02** [5] and has already passed by **30 days** [2] — there is no contractual window left, only **60 days** [9] to the end date.
- Current ARR is **€235,000** [1]; the proposal is **€258,500** [7], but there is no signed contract in draft (**0** [10] pending).

## Usage vs contract
- STATS_ARCHIVE (**79%** [11] utilisation, **+6.2%** [12] growth) and FAN_INSIGHTS (**72%** [13] utilisation, **+8.0%** [14] growth) are both solidly used but below included volume, so no overage supports an uplift on either.

## Relationship & support
- Support volume is low and falling: **1** [15] tickets in the last **90 days** [16] versus **4** [17] the window before (**-75.0%** [18]), with **0** [3] currently open and **0** [19] P1s.
- CSAT is steady at **4.14** [20] over the last year, though the recent figure rests on **1** [21] response.
- Notes say the commercial director is delighted and the renewal is basically agreed at around +10%, but the most recent note is **44 days** [22] old — treat it as a snapshot from a friendly lunch, not a commitment. [23]

## Check before you go
- A meeting note says "streaming usage is "up massively" since they moved all second-division matches onto our streams this season", but the data shows **-22.6%** [24]. Check which is right before relying on it. [23]

## Recommended next steps
- Call the client today to confirm they will sign before **2026-12-31** [1] and to agree a signature date; there is no auto-renewal and the notice deadline is gone.
- Re-base the renewal proposal on the three growing lines (INTEGRITY **87%** [25], STATS_ARCHIVE **79%** [11], FAN_INSIGHTS **72%** [13] utilisation), where an uplift is defensible, rather than across the board.
- Chase the client board approval now: the opportunity's expected close is **2026-12-15** [7], after the contract end, so the current timeline leaves no room for slippage. ⚠
- Get a fresh meeting on the calendar this week — the last note is **44 days** [22] old and predates the point where the notice deadline passed. [23]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `contracts:K-0005` |  | renewal contract, status active, 2024-01-01 to 2026-12-31, auto-renew N, signed 2023-11-27 |  |
| 2 | `calc:contract.days_since_notice_deadline` | 30 days | Days since the notice deadline passed | contracts:K-0005 |
| 3 | `calc:support.open_count` | 0 | Tickets currently open | client:C003 |
| 4 | `client:C003` |  | Client record |  |
| 5 | `calc:contract.notice_deadline` | 2026-10-02 | Notice deadline (end date minus notice period) | contracts:K-0005 |
| 6 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0005, line:L-00015, line:L-00016 +2 more |
| 7 | `opp:O-0003` |  | renewal opportunity stage Proposal, expected close 2026-12-15: Awaiting client board approval |  |
| 8 | `calc:contract.renewal_opp.vs_current_arr_pct` | +10.0% | Proposed renewal ARR vs current ARR | opp:O-0003, contracts:K-0005 |
| 9 | `calc:contract.days_to_end` | 60 days | Days until contract end | contracts:K-0005 |
| 10 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0005 |
| 11 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 79% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00255, usage:U-00259, usage:U-00263 |
| 12 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +6.2% | STATS_ARCHIVE: change vs same months last year | usage:U-00255, usage:U-00259, usage:U-00263 +3 more |
| 13 | `calc:usage.FAN_INSIGHTS.utilisation_recent` | 72% | FAN_INSIGHTS: used / included volume, 2026-08 to 2026-10 | usage:U-00253, usage:U-00257, usage:U-00261 |
| 14 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +8.0% | FAN_INSIGHTS: change vs same months last year | usage:U-00253, usage:U-00257, usage:U-00261 +3 more |
| 15 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0258 |
| 16 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C003 |
| 17 | `calc:support.tickets_previous` | 4 | Tickets opened in the 90 days before that | ticket:T-0222, ticket:T-0229, ticket:T-0233 +1 more |
| 18 | `calc:support.tickets_change_pct` | -75.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0258, ticket:T-0222, ticket:T-0229 +2 more |
| 19 | `calc:support.p1_recent` | 0 | P1 tickets in the last 90 days | client:C003 |
| 20 | `calc:support.csat_avg_12m` | 4.14 | Average CSAT (1-5), last 12 months | ticket:T-0142, ticket:T-0191, ticket:T-0213 +4 more |
| 21 | `calc:support.csat_n_recent` | 1 | CSAT responses, last 90 days | ticket:T-0258 |
| 22 | `calc:notes.latest_age_days` | 44 days | Days since most recent meeting note | note:N-006 |
| 23 | `note:N-006` |  | Meeting note: Relationship lunch (2026-09-18) |  |
| 24 | `calc:usage.STREAM.yoy_pct` | -22.6% | STREAM: change vs same months last year | usage:U-00256, usage:U-00260, usage:U-00264 +3 more |
| 25 | `calc:usage.INTEGRITY.utilisation_recent` | 87% | INTEGRITY: used / included volume, 2026-08 to 2026-10 | usage:U-00254, usage:U-00258, usage:U-00262 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
