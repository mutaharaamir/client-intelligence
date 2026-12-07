# Varrow Racing Authority — at risk briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 17 passed, 4 removed, 1 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?

## Headline
- Risk is high — but it is a paperwork risk, not a churn risk. There is no signed contract in force, the last one ended **32 days** [1] ago, and the renewal at **€200,000** [2] has passed its start date by **31 days** [3] while still in Negotiation.
- Usage and support are healthy: LIVE_DATA is up **+16.9%** [4] year on year, there are no open tickets and no P1s in the last year — do not burn the call on satisfaction.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [5] |
| Country / owner | FR · Tomas Ferreira [5] |
| Customer since | 2021-10-01 [5] |
| Contract in force | **none** (in force: no) [6] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [7] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [8][2] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [9][10] |

## Risk assessment
- Contract has lapsed: no signed agreement is in force, and the last signed contract (**K-0011** [7]) ended **2026-09-30** [7].
- The replacement paper is sitting unsigned: one contract at **€200,000** [2] (**+5.8%** [11] vs the last signed ARR) started **2026-10-01** [2] and is now **31 days** [3] past start without signature.
- The linked renewal opportunity is **-32 days** [12] past its expected close date and still in **Negotiation** [9]; its stated next step is legal review of the data-rights clause.
- Notes say commercial terms were agreed and their legal team was reviewing the data-rights clause, and that they wanted uninterrupted service after the contract end — that is now happening de facto, without a contract. [13]

## Usage trend
- LIVE_DATA is the strong product: **+16.9%** [4] year on year in the recent window on **9,504 API calls (thousands)** [14].
- STATS_ARCHIVE is modestly up at **+3.4%** [15] year on year.
- INTEGRITY is the only decliner at **-6.0%** [16] year on year, and that is mild — overage over the last year is negligible at **€90** [17].

## Support & relationship
- No P1s or P2s in the last year (**0** [18] and **0** [19]), and average close time on recent tickets was **3 days** [20].
- CSAT sits at **4.33** [21] over the last year on **3** [22] responses; the recent single response of **4** [23] is not reliable on its own.
- Relationship tone in notes is cooperative, not defensive — their legal team is the blocker, not the business sponsor. [13]
- The most recent meeting note is **52 days** [24] old, so you are working from a position that predates the contract expiry — confirm the legal status live on the call. [13]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Open the call by confirming in writing that service continues under the expiring terms pending signature, and get their legal team's date for the data-rights clause review — the contract start slipped **31 days** [3] with no named owner on their side. [2][9]
- Push the **€200,000** [2] renewal to signature: it is **+5.8%** [11] vs the last signed ARR and the opportunity is **-32 days** [12] past close — ask for a signature date this week. [9]
- Raise the unbilled exposure directly: all three products have recorded usage with no contract line covering the latest month, so agree backdating to **2026-10-01** [2] before signature. ⚠ *Evidence only cites the pending contract start date; it does not show that all three products have recorded usage with no covering contract line.*
- Re-engage with a fresh note after the call — the last meeting record is **52 days** [24] old and predates the expiry. [13]

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today [7][2]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [25]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [26]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [27]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [5][7]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [9]

## Verification notes
21 statements checked, 17 passed, 4 removed, 1 flagged.
- Removed from *Headline*: "All three products are still being used with no contract covering the latest month, so the account is unbilled and exposed; closing the pending signature is the whole job today." — no citation
- Removed from *Risk assessment*: "No competitor mention, no P1/P2 and no open tickets appear anywhere in the record, so there is no evidence of a competitive or service-driven threat — the risk is commercial/administrative only." — no citation
- Removed from *Usage trend*: "Utilisation cannot be quoted for any product because included volume is unknown for the months with no signed contract line; do not put a utilisation figure in front of the client." — no citation
- Removed from *Support & relationship*: "Support is quiet: {{support.tickets_recent}} ticket opened in the last 90 days, the only one an access issue, and {{support.open_count}} open today." — number(s) not from a fact: 90
- ⚠ Flagged in *Recommended next steps* (not removed): Evidence only cites the pending contract start date; it does not show that all three products have recorded usage with no covering contract line.

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 2 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 3 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 4 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 5 | `client:C007` |  | Client record |  |
| 6 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 7 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 8 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 9 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 10 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 11 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 12 | `calc:opp.O-0005.days_to_expected_close` | -32 days | Days until expected close (negative = overdue) | opp:O-0005 |
| 13 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 14 | `calc:usage.LIVE_DATA.recent_units` | 9,504 API calls (thousands) | LIVE_DATA: units used 2026-08 to 2026-10 | usage:U-00495, usage:U-00498, usage:U-00501 |
| 15 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 16 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 17 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €90 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00470 |
| 18 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C007 |
| 19 | `calc:support.p2_12m` | 0 | P2 tickets in the last 12 months | client:C007 |
| 20 | `calc:support.avg_resolution_days_recent` | 3 days | Average days to close, tickets opened in the last 90 days | ticket:T-0276 |
| 21 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 22 | `calc:support.csat_n_12m` | 3 | CSAT responses, last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 23 | `calc:support.csat_avg_recent` | 4 | Average CSAT (1-5), last 90 days | ticket:T-0276 |
| 24 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 25 | `usage:U-00500` |  | Monthly usage row |  |
| 26 | `usage:U-00501` |  | Monthly usage row |  |
| 27 | `usage:U-00502` |  | Monthly usage row |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
