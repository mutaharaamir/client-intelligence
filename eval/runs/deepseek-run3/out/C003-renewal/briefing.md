# Brenmoor Football League — renewal briefing
*As of 2026-11-01 · client C003 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 18 statements checked, 16 passed, 2 removed, 1 flagged (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- The notice deadline has already passed, and the contract does not auto-renew, so the renewal must be signed before the end date or coverage lapses. [1][2][3][4][5]
- The proposed renewal ARR is above current ARR and the opportunity is still at Proposal stage with the client's board, expected to close only shortly before the contract end date. [6][7][8]
- The price is defensible on three growing lines, but STREAM usage fell sharply year on year and is the only line that has attracted overage, so the uplift on that fee is the weak point. [9][10][11][12][13][14][15]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [16] |
| Country / owner | NL · Tomas Ferreira [16] |
| Customer since | 2020-08-01 [16] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [5] |
| Current ARR | €235,000 [5] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (**passed** 30 days ago) [5][1][3] |
| Products on contract | 4 [17] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [6][7] |

## Renewal position
- The current contract is in force and runs until **2026-12-31** [5]; the notice deadline passed on **2026-10-02** [1], **30 days** [3] ago, with **60 days** [4] left to end date. [18]
- There is no auto-renewal, so a signed renewal must be in place before the end date or coverage stops. [5]
- The open renewal opportunity proposes new ARR of **€258,500** [6], which is **+10.0%** [7] above current ARR of **€235,000** [5].
- That opportunity is still at **Proposal** [6] stage and the next step is client board approval, with expected close on **2026-12-15** [6] (**44 days** [8] away).

## Usage vs contract
- The other three lines are growing modestly with no overage: FAN_INSIGHTS **+8.0%** [13], STATS_ARCHIVE **+6.2%** [14] and INTEGRITY **+3.0%** [15] year on year. [19][20][21]
- Utilisation is moderate across the board: STREAM and FAN_INSIGHTS at **72%** [10], STATS_ARCHIVE at **79%** [22] and INTEGRITY at **87%** [23], so the price is roughly supported on volume except for the STREAM decline. [24]

## Relationship & support
- Ticket volume has fallen: **1** [25] opened in the last **90 days** [26], versus **4** [27] in the previous window (**-75.0%** [28]).
- Notes from the most recent meeting say the client is happy and refer to the renewal being basically agreed at around +10%, pending their board. [29][7] ⚠ *Presents the note's claim that the client is happy and renewal basically agreed as data, when it is only the note author's account and contradicts the -22.6% STREAM usage evidence.*

## Check before you go
- Note N-006 says streaming usage is "up massively" since second-division matches moved onto our streams, but STREAM usage is **-22.6%** [9] year on year — ask the client what changed on streaming before you lean on that claim. [29]

## Recommended next steps
- Get the renewal paperwork to the client and chase board approval now, so it is signed before the **2026-12-31** [5] end date rather than the **2026-12-15** [6] opportunity close. [29]
- Challenge the STREAM decline on the call: usage is **-22.6%** [9] year on year at **72%** [10] utilisation, so be ready to hold the **€110,000** [12] fee flat or trade it for the uplift elsewhere.
- Use the growing lines to support the uplift: FAN_INSIGHTS **+8.0%** [13], STATS_ARCHIVE **+6.2%** [14] and INTEGRITY **+3.0%** [15] year on year, all with no overage.
- Confirm the board is actually lined up to approve the **+10.0%** [7] uplift, since the opportunity is still at **Proposal** [6] stage.

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2020-08-01 but earliest contract on file starts 2024-01-01; earlier contract history not available [16][5]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.notice_deadline` | 2026-10-02 | Notice deadline (end date minus notice period) | contracts:K-0005 |
| 2 | `calc:contract.notice_deadline_passed` | yes | Notice deadline has already passed | contracts:K-0005 |
| 3 | `calc:contract.days_since_notice_deadline` | 30 days | Days since the notice deadline passed | contracts:K-0005 |
| 4 | `calc:contract.days_to_end` | 60 days | Days until contract end | contracts:K-0005 |
| 5 | `contracts:K-0005` |  | renewal contract, status active, 2024-01-01 to 2026-12-31, auto-renew N, signed 2023-11-27 |  |
| 6 | `opp:O-0003` |  | renewal opportunity stage Proposal, expected close 2026-12-15: Awaiting client board approval |  |
| 7 | `calc:contract.renewal_opp.vs_current_arr_pct` | +10.0% | Proposed renewal ARR vs current ARR | opp:O-0003, contracts:K-0005 |
| 8 | `calc:opp.O-0003.days_to_expected_close` | 44 days | Days until expected close | opp:O-0003 |
| 9 | `calc:usage.STREAM.yoy_pct` | -22.6% | STREAM: change vs same months last year | usage:U-00256, usage:U-00260, usage:U-00264 +3 more |
| 10 | `calc:usage.STREAM.utilisation_recent` | 72% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 11 | `calc:usage.STREAM.est_overage_eur_12m` | €1,045 | STREAM: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00224 |
| 12 | `line:L-00015` |  | Contract line |  |
| 13 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +8.0% | FAN_INSIGHTS: change vs same months last year | usage:U-00253, usage:U-00257, usage:U-00261 +3 more |
| 14 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +6.2% | STATS_ARCHIVE: change vs same months last year | usage:U-00255, usage:U-00259, usage:U-00263 +3 more |
| 15 | `calc:usage.INTEGRITY.yoy_pct` | +3.0% | INTEGRITY: change vs same months last year | usage:U-00254, usage:U-00258, usage:U-00262 +3 more |
| 16 | `client:C003` |  | Client record |  |
| 17 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0005, line:L-00015, line:L-00016 +2 more |
| 18 | `calc:contract.in_force` | yes | A signed contract is in force today | contracts:K-0005 |
| 19 | `calc:usage.FAN_INSIGHTS.est_overage_eur_12m` | €0 | FAN_INSIGHTS: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C003 |
| 20 | `calc:usage.STATS_ARCHIVE.est_overage_eur_12m` | €0 | STATS_ARCHIVE: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C003 |
| 21 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €0 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C003 |
| 22 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 79% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00255, usage:U-00259, usage:U-00263 |
| 23 | `calc:usage.INTEGRITY.utilisation_recent` | 87% | INTEGRITY: used / included volume, 2026-08 to 2026-10 | usage:U-00254, usage:U-00258, usage:U-00262 |
| 24 | `calc:usage.FAN_INSIGHTS.utilisation_recent` | 72% | FAN_INSIGHTS: used / included volume, 2026-08 to 2026-10 | usage:U-00253, usage:U-00257, usage:U-00261 |
| 25 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0258 |
| 26 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C003 |
| 27 | `calc:support.tickets_previous` | 4 | Tickets opened in the 90 days before that | ticket:T-0222, ticket:T-0229, ticket:T-0233 +1 more |
| 28 | `calc:support.tickets_change_pct` | -75.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0258, ticket:T-0222, ticket:T-0229 +2 more |
| 29 | `note:N-006` |  | Meeting note: Relationship lunch (2026-09-18) |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
