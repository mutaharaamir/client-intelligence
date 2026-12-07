# Varrow Racing Authority — renewal briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 17 statements checked, 15 passed, 2 removed, 1 flagged (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- The account is out of contract: the last signed agreement ended **2026-09-30** [1], and the pending renewal has been unsigned for **31 days** [2] past its start date. Get the signature or an interim letter in place first. [3]
- The blocker is administrative, not satisfaction: no open tickets, no P1/P2 in a year, CSAT **4.33** [4] across **3** [5] responses. The note from **2026-09-10** [6] says terms are commercially agreed and stuck in legal review of the data-rights clause.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [7] |
| Country / owner | FR · Tomas Ferreira [7] |
| Customer since | 2021-10-01 [7] |
| Contract in force | **none** (in force: no) [8] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [1] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [9][3] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [10][11] |

## Renewal position
- No signed contract is in force. The last one, K-0011, expired **2026-09-30** [1] at **€189,000** [1], and it is now **32 days** [12] since then.
- The renewal paper K-0045 is drafted for **€200,000** [3] (**+5.8%** [13] on the last signed ARR), running from **2026-10-01** [3], but its start date passed **31 days** [2] without signature.
- The renewal opportunity O-0005 sits in **Negotiation** [10], **32 days** [14] past its **2026-09-30** [10] close date. Its recorded next step is legal review of the data-rights clause.

## Usage vs contract
- LIVE_DATA is the line that justifies price: **+16.9%** [15] year on year, with **0** [16] months above included volume and **€0** [17] overage in the last year.
- STATS_ARCHIVE is stable at **+3.4%** [18] year on year, with no overage. INTEGRITY is the soft spot: **-6.0%** [19] year on year and only **€90** [20] overage across **1** [21] month above included volume.

## Relationship & support
- Support is quiet: **0** [22] open tickets, no P1 or P2 in the last year, and CSAT of **4.33** [4] over **3** [5] responses.
- Only **1** [23] ticket in the last **90 days** [24], an access request, closed in **3 days** [25] on average.
- The most recent note, **52 days** [26] old, says commercial terms are agreed and their legal team is reviewing the data-rights clause. They asked for uninterrupted service after the old end date. [6]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Today: confirm with legal and finance whether an interim service letter or extension is in place covering usage since **2026-09-30** [1]. If not, get one issued, since the note records their request for uninterrupted service. [6]
- Before the call, ask the Varrow legal contact for a date to close the data-rights clause review, the only outstanding item on O-0005. [10][6]
- Prepare the value case around LIVE_DATA (**+16.9%** [15] year on year) and STATS_ARCHIVE (**+3.4%** [18]), and be ready to discuss a lower INTEGRITY commitment (**-6.0%** [19] year on year) if challenged on the **€11,000** [27] increase.
- Update O-0005's close date and next step immediately after the call, since it is **32 days** [14] overdue and the only open opportunity. [10]

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |
| White space | Low | history truncated; no contract in force; usage without contract |

- **high** · no contract in force: No signed contract covers today [1][3]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [28]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [29]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [30]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [7][1]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [10]

## Appendix: also worth a look
- STREAM and FAN_INSIGHTS both score **3.6** [31]: **+80.0%** [32] of League/Federation peers hold each, and neither is in the current product set. A modest attachment conversation after signature could be worth opening. [33][34] ⚠ *Evidence only covers STREAM's score and peer share; nothing supports FAN_INSIGHTS having a 3.6 score or 80% peer share, nor that both are absent from the product set.*

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 2 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 3 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 4 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 5 | `calc:support.csat_n_12m` | 3 | CSAT responses, last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 6 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 7 | `client:C007` |  | Client record |  |
| 8 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 9 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 10 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 11 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 12 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 13 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 14 | `calc:opp.O-0005.days_past_expected_close` | 32 days | Days since the expected close date passed (still open) | opp:O-0005 |
| 15 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 16 | `calc:usage.LIVE_DATA.months_over_included_12m` | 0 | LIVE_DATA: months above included volume (last 12 months) | usage:U-00468, usage:U-00471, usage:U-00474 +9 more |
| 17 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €0 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C007 |
| 18 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 19 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 20 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €90 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00470 |
| 21 | `calc:usage.INTEGRITY.months_over_included_12m` | 1 | INTEGRITY: months above included volume (last 12 months) | usage:U-00467, usage:U-00470, usage:U-00473 +9 more |
| 22 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 23 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0276 |
| 24 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C007 |
| 25 | `calc:support.avg_resolution_days_recent` | 3 days | Average days to close, tickets opened in the last 90 days | ticket:T-0276 |
| 26 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 27 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |
| 28 | `usage:U-00500` |  | Monthly usage row |  |
| 29 | `usage:U-00501` |  | Monthly usage row |  |
| 30 | `usage:U-00502` |  | Monthly usage row |  |
| 31 | `calc:whitespace.STREAM.score` | 3.6 | STREAM: white-space fit score (see method) | product:STREAM |
| 32 | `calc:whitespace.STREAM.peer_share_pct` | +80.0% | STREAM: share of other League/Federation clients holding it | product:STREAM, client:C003, client:C011 +3 more |
| 33 | `product:STREAM` |  | Product: Live Streaming |  |
| 34 | `product:FAN_INSIGHTS` |  | Product: Fan Engagement Analytics |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
