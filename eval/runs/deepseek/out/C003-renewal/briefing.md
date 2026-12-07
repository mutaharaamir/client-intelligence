# Brenmoor Football League — renewal briefing
*As of 2026-11-01 · client C003 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 19 passed, 2 removed, 1 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- The notice deadline has already passed and the contract does not auto-renew, so the client lapses on the end date unless a renewal is signed — the calendar is the real risk, not the price. [1][2][3][4]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [5] |
| Country / owner | NL · Tomas Ferreira [5] |
| Customer since | 2020-08-01 [5] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [3] |
| Current ARR | €235,000 [3] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (-30 days away) [3][1][2] |
| Products on contract | 4 [6] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [7][8] |

## Renewal position
- A signed contract is in force, but it ends on the end date in **60 days** [4], and it does not auto-renew. [9][3]
- The notice deadline was **2026-10-02** [1], which is **-30 days** [2] — already gone. The only way to avoid a lapse is to get a signed renewal before the end date. [3]
- The open renewal opportunity proposes **€258,500** [7], **+10.0%** [8] on current ARR of **€235,000** [3] (an increase of **€23,500** [10]). It is at **Proposal** [7] stage, with expected close on **2026-12-15** [7] (**44 days** [11]).
- No other contracts are drafted — **0** [12] pending — and there is only **1** [13] open opportunity, so the renewal is the single pipeline item.

## Usage vs contract
- STREAM is the problem line: usage fell **-22.6%** [14] year on year on the **€110,000** [15] line, at **72%** [16] utilisation, with only **1** [17] month(s) over included volume in the last year.
- STATS_ARCHIVE (**79%** [18] utilisation, **+6.2%** [19] year on year) and INTEGRITY (**87%** [20], **+3.0%** [21]), plus FAN_INSIGHTS (**72%** [22], **+8.0%** [23]) — all within included volume.
- Across all four lines there is essentially no overage: the only material charge is **€1,045** [24] on STREAM, and the other three lines generated **€0** [25], **€0** [26] and **€0** [27] respectively.
- So no line justifies an uplift on volume. The risk on STREAM is a downsell request, while the others are steady but below the proposed increase. [8][14][16]

## Relationship & support
- Support has been quiet: **1** [28] ticket(s) in the last **90 days** [29], down **-75.0%** [30] on the previous window, with **0** [31] open and **0** [32] P1s in a year.
- CSAT is steady: **4.14** [33] over the last year from **7** [34] responses. Treat the recent **4** [35] figure with caution — only **1** [36] response.
- Notes from the relationship lunch say the renewal is "basically agreed" at around +10% pending their board, and that integrity alerts are valued — but the same note says streaming usage is "up massively", which the data contradicts (see check below). [37]
- The most recent note is **44 days** [38] old, so the "agreed" status may have moved on. The earlier integrity note is explicitly flagged as dated. [37][39] ⚠ *Evidence does not show the earlier integrity note being 'explicitly flagged as dated'; this is an unsupported claim.*

## Check before you go
- The relationship-lunch note claims streaming usage is "up massively" since moving second-division matches, but STREAM is **-22.6%** [14] year on year. Clarify this with the client before using it as a positive — they may be comparing to a different baseline, or the note may be wrong. [37]

## Recommended next steps
- Confirm in writing whether the client intends to renew, given the notice deadline passed on **2026-10-02** [1] and the contract does not auto-renew. Frame it as avoiding a lapse on **2026-12-31** [3] (**60 days** [4]).
- Before the call, reconcile the note's "up massively" claim with the **-22.6%** [14] STREAM trend and decide how to handle a probable downsell request on the **€110,000** [15] line. [37]
- Rework the **+10.0%** [8] proposal: no line is over included volume and there is almost no overage, so be ready to defend or adjust the **€258,500** [7] figure. [40][41]
- Chase the board approval the opportunity is waiting on, and keep the paperwork moving toward the **2026-12-15** [7] expected close (**44 days** [11]).
- Use the quiet support record as a positive: **-75.0%** [30] fewer tickets and no P1s in the last year. [32]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2020-08-01 but earliest contract on file starts 2024-01-01; earlier contract history not available [5][3]

## Verification notes
21 statements checked, 19 passed, 2 removed, 1 flagged.
- Removed from *Headline*: "The proposed +10% uplift is not supported by usage: no product is over its included volume, and STREAM — the largest line — fell sharply year on year, the strongest downsell argument." — number(s) not from a fact: +10%
- Removed from *Headline*: "Service is not the risk: ticket volume is down sharply, there are no open tickets and no P1s, and CSAT is holding around 4." — number(s) not from a fact: 4
- ⚠ Flagged in *Relationship & support* (not removed): Evidence does not show the earlier integrity note being 'explicitly flagged as dated'; this is an unsupported claim.

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.notice_deadline` | 2026-10-02 | Notice deadline (end date minus notice period) | contracts:K-0005 |
| 2 | `calc:contract.days_to_notice_deadline` | -30 days | Days until notice deadline | contracts:K-0005 |
| 3 | `contracts:K-0005` |  | renewal contract, status active, 2024-01-01 to 2026-12-31, auto-renew N, signed 2023-11-27 |  |
| 4 | `calc:contract.days_to_end` | 60 days | Days until contract end | contracts:K-0005 |
| 5 | `client:C003` |  | Client record |  |
| 6 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0005, line:L-00015, line:L-00016 +2 more |
| 7 | `opp:O-0003` |  | renewal opportunity stage Proposal, expected close 2026-12-15: Awaiting client board approval |  |
| 8 | `calc:contract.renewal_opp.vs_current_arr_pct` | +10.0% | Proposed renewal ARR vs current ARR | opp:O-0003, contracts:K-0005 |
| 9 | `calc:contract.in_force` | yes | A signed contract is in force today | contracts:K-0005 |
| 10 | `calc:contract.renewal_opp.vs_current_arr_eur` | €23,500 | Proposed renewal ARR minus current ARR | opp:O-0003, contracts:K-0005 |
| 11 | `calc:opp.O-0003.days_to_expected_close` | 44 days | Days until expected close (negative = overdue) | opp:O-0003 |
| 12 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0005 |
| 13 | `calc:opp.open_count` | 1 | Open opportunities | opp:O-0003 |
| 14 | `calc:usage.STREAM.yoy_pct` | -22.6% | STREAM: change vs same months last year | usage:U-00256, usage:U-00260, usage:U-00264 +3 more |
| 15 | `line:L-00015` |  | Contract line |  |
| 16 | `calc:usage.STREAM.utilisation_recent` | 72% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 17 | `calc:usage.STREAM.months_over_included_12m` | 1 | STREAM: months above included volume (last 12 months) | usage:U-00220, usage:U-00224, usage:U-00228 +9 more |
| 18 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 79% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00255, usage:U-00259, usage:U-00263 |
| 19 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +6.2% | STATS_ARCHIVE: change vs same months last year | usage:U-00255, usage:U-00259, usage:U-00263 +3 more |
| 20 | `calc:usage.INTEGRITY.utilisation_recent` | 87% | INTEGRITY: used / included volume, 2026-08 to 2026-10 | usage:U-00254, usage:U-00258, usage:U-00262 |
| 21 | `calc:usage.INTEGRITY.yoy_pct` | +3.0% | INTEGRITY: change vs same months last year | usage:U-00254, usage:U-00258, usage:U-00262 +3 more |
| 22 | `calc:usage.FAN_INSIGHTS.utilisation_recent` | 72% | FAN_INSIGHTS: used / included volume, 2026-08 to 2026-10 | usage:U-00253, usage:U-00257, usage:U-00261 |
| 23 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +8.0% | FAN_INSIGHTS: change vs same months last year | usage:U-00253, usage:U-00257, usage:U-00261 +3 more |
| 24 | `calc:usage.STREAM.est_overage_eur_12m` | €1,045 | STREAM: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00224 |
| 25 | `calc:usage.STATS_ARCHIVE.est_overage_eur_12m` | €0 | STATS_ARCHIVE: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C003 |
| 26 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €0 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C003 |
| 27 | `calc:usage.FAN_INSIGHTS.est_overage_eur_12m` | €0 | FAN_INSIGHTS: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C003 |
| 28 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0258 |
| 29 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C003 |
| 30 | `calc:support.tickets_change_pct` | -75.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0258, ticket:T-0222, ticket:T-0229 +2 more |
| 31 | `calc:support.open_count` | 0 | Tickets currently open | client:C003 |
| 32 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C003 |
| 33 | `calc:support.csat_avg_12m` | 4.14 | Average CSAT (1-5), last 12 months | ticket:T-0142, ticket:T-0191, ticket:T-0213 +4 more |
| 34 | `calc:support.csat_n_12m` | 7 | CSAT responses, last 12 months | ticket:T-0142, ticket:T-0191, ticket:T-0213 +4 more |
| 35 | `calc:support.csat_avg_recent` | 4 | Average CSAT (1-5), last 90 days | ticket:T-0258 |
| 36 | `calc:support.csat_n_recent` | 1 | CSAT responses, last 90 days | ticket:T-0258 |
| 37 | `note:N-006` |  | Meeting note: Relationship lunch (2026-09-18) |  |
| 38 | `calc:notes.latest_age_days` | 44 days | Days since most recent meeting note | note:N-006 |
| 39 | `note:N-007` |  | Meeting note: Integrity review (2026-04-02) |  |
| 40 | `calc:usage.INTEGRITY.months_over_included_12m` | 0 | INTEGRITY: months above included volume (last 12 months) | usage:U-00218, usage:U-00222, usage:U-00226 +9 more |
| 41 | `calc:usage.STATS_ARCHIVE.months_over_included_12m` | 0 | STATS_ARCHIVE: months above included volume (last 12 months) | usage:U-00219, usage:U-00223, usage:U-00227 +9 more |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
