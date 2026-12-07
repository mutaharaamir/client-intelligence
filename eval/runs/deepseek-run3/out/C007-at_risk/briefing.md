# Varrow Racing Authority — at risk briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 23 statements checked, 22 passed, 1 removed, 2 flagged (details in verification.md)*

> **Rep's question:** Is this account at risk, why, and what should I do?

## Headline
- Risk is HIGH. No signed contract is in force: the last one ended **32 days** [1] ago and the replacement has sat unsigned **31 days** [2] past its start date, while usage continues against nothing.
- This is a commercial/legal risk, not a satisfaction one — usage is up on LIVE_DATA (**+16.9%** [3]) and STATS_ARCHIVE (**+3.4%** [4]), there are **0** [5] open tickets and no P1s in the last year.
- The renewal opportunity is stuck in **Negotiation** [6] **32 days** [7] past its close date, at **€200,000** [6] (**+5.8%** [8] vs current ARR) — value is agreed, paper is not.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [9] |
| Country / owner | FR · Tomas Ferreira [9] |
| Customer since | 2021-10-01 [9] |
| Contract in force | **none** (in force: no) [10] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [11] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [12][13] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [6][8] |

## Risk assessment
- Strongest signal: contract lapsed. K-0011 ended **2026-09-30** [11] (**32 days** [1] ago) and K-0045 is still pending signature **31 days** [2] past its **2026-10-01** [13] start.
- The open renewal O-0005 is stalled in **Negotiation** [6] at **€200,000** [6], **32 days** [7] past its **2026-09-30** [6] close date; next step on record is legal review of the data-rights clause.
- No competitor mention appears anywhere in the notes or tickets — this reads as their legal process holding up signature, not a competitive threat. [14] ⚠ *Evidence is a single meeting note and cannot support the sweeping claim that "no competitor mention appears anywhere in the notes or tickets."*
- The renewal amount is above current ARR (**€11,000** [15] more, **+5.8%** [8]), so there is an uplift to protect — but it is also the only open opportunity, so losing it costs the whole account. [6]
- Relationship visibility is thin: the most recent meeting note is **52 days** [16] old, so no one has confirmed stakeholder sentiment since **2026-09-10** [14].

## Usage trend
- LIVE_DATA is growing strongly: **+16.9%** [3] year on year, **9,504 API calls (thousands)** [17] in the recent window versus **8,131 API calls (thousands)** [18] a year earlier.
- STATS_ARCHIVE is flat-to-up at **+3.4%** [4] year on year.
- INTEGRITY is the only decliner at **-6.0%** [19] year on year, but that is small and it is actually up **+17.6%** [20] on the prior window (seasonal, treat with care).
- No overage pressure anywhere: estimated overage for the last year is **€90** [21] on INTEGRITY and **€0** [22] on LIVE_DATA, with INTEGRITY over included volume in only **1** [23] month.

## Support & relationship
- Support is quiet and healthy: **1** [24] ticket in the last **90 days** [25] (versus **0** [26] in the window before), **0** [5] open, and **0** [27] P1s in the last year.
- CSAT is good: **4.33** [28] across **3** [29] responses over the last year, and **4** [30] in the recent window — though that recent figure rests on **1** [31] response, so don't over-read it.
- The one recent ticket was an access issue, closed in **3 days** [32] on average — nothing product-related to worry about. ⚠ *The cited fact only gives average resolution days; the claim that the ticket was an access issue is not supported by any cited evidence.*
- Notes say renewal terms were agreed commercially and their legal team is reviewing the data-rights clause, and that they asked for uninterrupted service after the contract end while review completes. Treat that as their stated intent, not as signed paper. [14]
- The note also records an action for us: confirm the interim arrangement internally. There is no evidence on file that this was closed out. [14]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Before the call, get the status of the data-rights clause review from their legal contact and the name of the person who can sign. The note is **52 days** [16] old and the deal is **32 days** [7] past close. [14][6]
- Close the loop on the interim arrangement the note left with us — confirm in writing what covers service since **2026-09-30** [11] and get a signature date for K-0045. [14][13]
- Bring a fallback: offer to sign K-0045 with the data-rights clause on a short standstill or side letter so the **€200,000** [13] and **+5.8%** [33] uplift lands now.
- Use the usage story as leverage, not defence: LIVE_DATA up **+16.9%** [3] and no overage charges means the renewal is priced fairly — raise the INTEGRITY question (**-6.0%** [19]) to check it isn't a quiet budget cut.
- Book a stakeholder meeting with their head of data within the next two weeks to re-establish sentiment; no note has been logged in **52 days** [16].

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today [11][13]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [34]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [35]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [36]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [9][11]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [6]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 2 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 3 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 4 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 5 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 6 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 7 | `calc:opp.O-0005.days_past_expected_close` | 32 days | Days since the expected close date passed (still open) | opp:O-0005 |
| 8 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 9 | `client:C007` |  | Client record |  |
| 10 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 11 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 12 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 13 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 14 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 15 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |
| 16 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 17 | `calc:usage.LIVE_DATA.recent_units` | 9,504 API calls (thousands) | LIVE_DATA: units used 2026-08 to 2026-10 | usage:U-00495, usage:U-00498, usage:U-00501 |
| 18 | `calc:usage.LIVE_DATA.last_year_units` | 8,131 API calls (thousands) | LIVE_DATA: units used 2025-08 to 2025-10 | usage:U-00459, usage:U-00462, usage:U-00465 |
| 19 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 20 | `calc:usage.INTEGRITY.vs_prev_pct` | +17.6% | INTEGRITY: change vs previous 3 months (seasonal, use with care) | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 21 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €90 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00470 |
| 22 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €0 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C007 |
| 23 | `calc:usage.INTEGRITY.months_over_included_12m` | 1 | INTEGRITY: months above included volume (last 12 months) | usage:U-00467, usage:U-00470, usage:U-00473 +9 more |
| 24 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0276 |
| 25 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C007 |
| 26 | `calc:support.tickets_previous` | 0 | Tickets opened in the 90 days before that | client:C007 |
| 27 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C007 |
| 28 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 29 | `calc:support.csat_n_12m` | 3 | CSAT responses, last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 30 | `calc:support.csat_avg_recent` | 4 | Average CSAT (1-5), last 90 days | ticket:T-0276 |
| 31 | `calc:support.csat_n_recent` | 1 | CSAT responses, last 90 days | ticket:T-0276 |
| 32 | `calc:support.avg_resolution_days_recent` | 3 days | Average days to close, tickets opened in the last 90 days | ticket:T-0276 |
| 33 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 34 | `usage:U-00500` |  | Monthly usage row |  |
| 35 | `usage:U-00501` |  | Monthly usage row |  |
| 36 | `usage:U-00502` |  | Monthly usage row |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
