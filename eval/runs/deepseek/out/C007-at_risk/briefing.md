# Varrow Racing Authority — at risk briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 20 statements checked, 18 passed, 2 removed, 1 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?

## Headline
- Risk is high, but it is a paperwork and legal-review problem rather than a dissatisfaction problem: no signed contract is in force and the last one ended **32 days** [1] ago.
- Product health is sound — LIVE_DATA usage is **+16.9%** [2] year on year, there are **0** [3] open tickets and **0** [4] P1s in the last year — so push the signature, don't rebuild the relationship.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [5] |
| Country / owner | FR · Tomas Ferreira [5] |
| Customer since | 2021-10-01 [5] |
| Contract in force | **none** (in force: no) [6] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [7] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [8][9] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [10][11] |

## Risk assessment
- Strongest signal: contract lapsed. The last signed contract ended **2026-09-30** [7] and no signed contract is in force today (**no** [6]).
- Second signal: renewal overdue. O-0005 sits in Negotiation at **-32 days** [12] to its expected close, and the unsigned contract has been past its start date for **31 days** [13]. [10][9]
- Commercial gap is small: the proposed ARR is **+5.8%** [11] (**€11,000** [14]) above the last signed ARR, so there is no pricing fight to win.
- Weak signals: support is quiet (**0** [4] P1s in the last year, **0** [3] open tickets), CSAT averages **4.33** [15] over the last year, and no competitor is mentioned in the notes.
- Notes say renewal terms were agreed commercially and their legal team is reviewing the data-rights clause — treat that as subjective and confirm it, since the note is **52 days** [16] old. [17]

## Usage trend
- LIVE_DATA is growing: **+16.9%** [2] year on year, with **9,504 API calls (thousands)** [18] in the recent window versus **8,131 API calls (thousands)** [19] in the same months last year.
- STATS_ARCHIVE is broadly flat to slightly up: **+3.4%** [20] year on year.
- INTEGRITY is the only declining product: **-6.0%** [21] year on year, though it is up **+17.6%** [22] on the previous window, so read the trend with care. ⚠ *Claims INTEGRITY is 'the only declining product', but the evidence only covers INTEGRITY — it does not show other products' directions.*

## Support & relationship
- Support load is minimal: **1** [23] ticket in the last **90 days** [24] (an access ticket), **0** [3] open, and average close time of **3 days** [25].
- No escalations: **0** [4] P1s and **0** [26] P2s in the last year.
- CSAT is positive but thinly evidenced: **4.33** [15] average across **3** [27] responses in the last year, with only **1** [28] response in the recent window.
- Relationship tone in the only note is collaborative — their side wants uninterrupted service while legal reviews; the last conversation was **52 days** [16] ago, so re-establish contact. [17]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Today: confirm internally whether an interim service arrangement was put in place after **2026-09-30** [7] — the note assigns that action to you and there is still no signed contract in force. [17]
- Call their head of data and legal counsel to confirm the data-rights clause status on K-0045 and get a signature date, since the pending contract is **31 days** [13] past its start date. [9][10]
- Once legal clears, move O-0005 from Negotiation to closed-won at **€200,000** [10] and confirm the new term runs from the K-0045 start date. [9]
- Log a note after the call so the record is not **52 days** [16] old at the next review. [17]

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today [7][9]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [29]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [30]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [31]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [5][7]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [10]

## Verification notes
20 statements checked, 18 passed, 2 removed, 1 flagged.
- Removed from *Headline*: "The renewal is stalled, not lost: the €200,000 opportunity is still in Negotiation and already {{opp.O-0005.days_to_expected_close}} past its expected close, while the pending contract's start date is {{contract.pending.days_past_start}} in the past." — number(s) not from a fact: €200,000
- Removed from *Usage trend*: "Utilisation cannot be stated for any product because included volume is unknown while no contract line covers usage; usage is still being recorded on all three products without a contract." — no citation
- ⚠ Flagged in *Usage trend* (not removed): Claims INTEGRITY is 'the only declining product', but the evidence only covers INTEGRITY — it does not show other products' directions.

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 2 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 3 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 4 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C007 |
| 5 | `client:C007` |  | Client record |  |
| 6 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 7 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 8 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 9 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 10 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 11 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 12 | `calc:opp.O-0005.days_to_expected_close` | -32 days | Days until expected close (negative = overdue) | opp:O-0005 |
| 13 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 14 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |
| 15 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 16 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 17 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 18 | `calc:usage.LIVE_DATA.recent_units` | 9,504 API calls (thousands) | LIVE_DATA: units used 2026-08 to 2026-10 | usage:U-00495, usage:U-00498, usage:U-00501 |
| 19 | `calc:usage.LIVE_DATA.last_year_units` | 8,131 API calls (thousands) | LIVE_DATA: units used 2025-08 to 2025-10 | usage:U-00459, usage:U-00462, usage:U-00465 |
| 20 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 21 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 22 | `calc:usage.INTEGRITY.vs_prev_pct` | +17.6% | INTEGRITY: change vs previous 3 months (seasonal, use with care) | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 23 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0276 |
| 24 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C007 |
| 25 | `calc:support.avg_resolution_days_recent` | 3 days | Average days to close, tickets opened in the last 90 days | ticket:T-0276 |
| 26 | `calc:support.p2_12m` | 0 | P2 tickets in the last 12 months | client:C007 |
| 27 | `calc:support.csat_n_12m` | 3 | CSAT responses, last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 28 | `calc:support.csat_n_recent` | 1 | CSAT responses, last 90 days | ticket:T-0276 |
| 29 | `usage:U-00500` |  | Monthly usage row |  |
| 30 | `usage:U-00501` |  | Monthly usage row |  |
| 31 | `usage:U-00502` |  | Monthly usage row |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
