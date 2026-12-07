# Varrow Racing Authority — renewal briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 18 statements checked, 16 passed, 2 removed, 0 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- You have no signed contract in force — the last one ended **32 days** [1] ago and the drafted renewal (**€200,000** [2] ARR) has been unsigned **31 days** [3] past its start date. Get it signed now. [4]
- The **+5.8%** [5] uplift (**€11,000** [6]) is defensible on LIVE_DATA, which is up **+16.9%** [7] year on year, with STATS_ARCHIVE mildly up at **+3.4%** [8].
- Main derailers: the data-rights clause stuck in their legal review (notes from **2026-09-10** [9]), and INTEGRITY down **-6.0%** [10] year on year — expect it to come up as a downsell argument.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [11] |
| Country / owner | FR · Tomas Ferreira [11] |
| Customer since | 2021-10-01 [11] |
| Contract in force | **none** (in force: no) [12] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [4] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [13][2] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [14][5] |

## Renewal position
- No signed contract is in force. K-0011 at **€189,000** [4] ARR expired **2026-09-30** [4], **32 days** [1] ago.
- The replacement, K-0045, is drafted at **€200,000** [2] ARR and still unsigned **31 days** [3] past its **2026-10-01** [2] start date. It does not auto-renew, so nothing rolls over on its own.
- The renewal opportunity is still at **Negotiation** [14] and is **-32 days** [15] past its expected close date; next step on record is their legal review of the data-rights clause.
- The unsigned deal is **+5.8%** [16] versus the last signed ARR — **+5.8%** [16] on paper, **€11,000** [6] in absolute terms. [2]

## Usage vs contract
- LIVE_DATA is the case for the uplift: **+16.9%** [7] year on year, and up **+24.8%** [17] versus the prior three months (seasonal, treat with care).
- STATS_ARCHIVE is broadly flat but positive at **+3.4%** [8] year on year.
- INTEGRITY is the soft line: **-6.0%** [10] year on year, though up **+17.6%** [18] on the prior three months. It went over its included volume in **1** [19] month(s) in the last year, for roughly **€90** [20] in overage — so no big usage-based case for a price rise there.

## Relationship & support
- Support is quiet: **0** [21] open tickets, no P1 or P2 in the last year, CSAT averaging **4.33** [22] over the last year.
- Notes say the commercial terms were agreed and their legal team is reviewing the data-rights clause; they asked for service to continue past **2026-09-30** [4] while that finishes. That note is **52 days** [23] old — confirm the legal status yourself before the call. [9]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Get K-0045 signed today. It is **31 days** [3] past its start date and you are **32 days** [1] into a lapse. [2][4]
- Confirm the interim arrangement note N-009 refers to — get written sign-off internally so service after **2026-09-30** [4] is covered while their legal review completes. [9]
- Ask their legal counsel for a firm date on the data-rights clause review and update the opportunity from **Negotiation** [14] accordingly.
- Bring the LIVE_DATA numbers (**+16.9%** [7] year on year) as the justification for the **€11,000** [6] increase, and be ready on INTEGRITY at **-6.0%** [10].

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today [4][2]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [24]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [25]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [26]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [11][4]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [14]

## Verification notes
18 statements checked, 16 passed, 2 removed, 0 flagged.
- Removed from *Usage vs contract*: "Utilisation can't be quoted: included volume is unknown for recent months because no signed contract line covered them." — no citation
- Removed from *Relationship & support*: "Recent activity is light — {{support.tickets_recent}} ticket in the last 90 days, an access issue, closed in {{support.avg_resolution_days_recent}} on average." — number(s) not from a fact: 90

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 2 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 3 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 4 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 5 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 6 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |
| 7 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 8 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 9 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 10 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 11 | `client:C007` |  | Client record |  |
| 12 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 13 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 14 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 15 | `calc:opp.O-0005.days_to_expected_close` | -32 days | Days until expected close (negative = overdue) | opp:O-0005 |
| 16 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 17 | `calc:usage.LIVE_DATA.vs_prev_pct` | +24.8% | LIVE_DATA: change vs previous 3 months (seasonal, use with care) | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 18 | `calc:usage.INTEGRITY.vs_prev_pct` | +17.6% | INTEGRITY: change vs previous 3 months (seasonal, use with care) | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 19 | `calc:usage.INTEGRITY.months_over_included_12m` | 1 | INTEGRITY: months above included volume (last 12 months) | usage:U-00467, usage:U-00470, usage:U-00473 +9 more |
| 20 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €90 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00470 |
| 21 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 22 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 23 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 24 | `usage:U-00500` |  | Monthly usage row |  |
| 25 | `usage:U-00501` |  | Monthly usage row |  |
| 26 | `usage:U-00502` |  | Monthly usage row |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
