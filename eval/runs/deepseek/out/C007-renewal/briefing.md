# Varrow Racing Authority — renewal briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 22 statements checked, 19 passed, 3 removed, 1 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- The proposed amount is **+5.8%** [1] (**€11,000** [2]) over the last signed ARR, and usage backs it on the core feed but not across the board. [3]
- Two things block it: the renewal opportunity has been in Negotiation **-32 days** [4] past its expected close, and notes say their legal team is still on the data-rights clause. [5][6]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [7] |
| Country / owner | FR · Tomas Ferreira [7] |
| Customer since | 2021-10-01 [7] |
| Contract in force | **none** (in force: no) [8] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [3] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [9][10] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [5][1] |

## Renewal position
- No signed contract covers today: **no** [8], the last one (**K-0011** [3]) ended **2026-09-30** [3], **32 days** [11] ago.
- There is one draft contract (**1** [9]), K-0045, at **€200,000** [10] ARR, start **2026-10-01** [10], unsigned. That is **+5.8%** [12] versus the last signed ARR of **€189,000** [3].
- Neither contract auto-renews, so there is no fallback if K-0045 is not signed — service is running on nothing but the verbal interim arrangement in the notes. [3][10][6]
- The open renewal O-0005 (**€200,000** [5]) is in **Negotiation** [5], expected close was **2026-09-30** [5] (**-32 days** [4]). It is the only open opportunity on the account.

## Usage vs contract
- LIVE_DATA is the line that earns the uplift: usage is up **+16.9%** [13] versus the same months last year, and **+24.8%** [14] on the previous window.
- STATS_ARCHIVE is modest growth only, **+3.4%** [15] year on year — it does not add much to the story.
- INTEGRITY is the soft spot: down **-6.0%** [16] year on year. Expect questions if you push an increase that leans on that line.

## Relationship & support
- Support load is light: **1** [17] ticket in the last **90 days** [18], **4** [19] in the last year, no P1 or P2, and **0** [20] open.
- CSAT is a healthy **4.33** [21] over the last year; the recent figure is one response (**4** [22]) and should not be presented as a trend.
- The only recent ticket was an access case, closed in **3 days** [23] — nothing there signals dissatisfaction. ⚠ *The evidence only gives an average resolution time, not that the ticket was an access case or that it closed in exactly 3 days.*
- Notes say (**2026-09-10** [6], **52 days** [24] old): commercial terms agreed, legal reviewing the data-rights clause, service to continue uninterrupted. The only recorded action — confirm the interim arrangement internally — is unconfirmed.

## Check before you go
- Notes say terms were agreed commercially and only the data-rights clause is outstanding — but nothing has been signed in **31 days** [25]. Ask: is legal actually close, or has the clause stalled quietly? [6][10]
- The note records an action to confirm an interim arrangement internally after **2026-09-30** [3]. Confirm whether that was actually done — usage has continued with no contract line behind it. [6]

## Recommended next steps
- Get a date this week for signature of K-0045. Chase their legal contact on the data-rights clause and get a firm return date on the mark-up. [10][5]
- Re-date O-0005 out of **2026-09-30** [5] to the realistic legal sign-off date, or close it, so the pipeline stops misreporting the deal.
- Confirm in writing that the interim arrangement covers all three products, since usage is being recorded with no contract line for any of them — and escalate internally that billing is running unpapered. [6][3]
- Hold the **€200,000** [5] ask but lead with LIVE_DATA growth (**+16.9%** [13]); have a defensible answer ready for INTEGRITY (**-6.0%** [16]) if they push back on the increase.

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today [3][10]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [26]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [27]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [28]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [7][3]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [5]

## Verification notes
22 statements checked, 19 passed, 3 removed, 1 flagged.
- Removed from *Headline*: "Varrow is out of contract: the last signed deal ended {{contract.last_contract_end_date}}, and the €200,000 renewal has now sat unsigned {{contract.pending.days_past_start}} past its start date. Getting a signature is the whole call — price can wait." — number(s) not from a fact: €200,000
- Removed from *Usage vs contract*: "No line is running over included volume — LIVE_DATA had {{usage.LIVE_DATA.months_over_included_12m}} months over and STATS_ARCHIVE {{usage.STATS_ARCHIVE.months_over_included_12m}}, so there is essentially no overage revenue (INTEGRITY's estimated overage is {{usage.INTEGRITY.est_overage_eur_12m}}). The +5.8% has to be argued on growth, not on excess consumption." — number(s) not from a fact: +5.8%
- Removed from *Usage vs contract*: "Utilisation cannot be quoted: included volume is unknown for the recent window across all three products because no signed contract line covered those months." — no citation
- ⚠ Flagged in *Relationship & support* (not removed): The evidence only gives an average resolution time, not that the ticket was an access case or that it closed in exactly 3 days.

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 2 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |
| 3 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 4 | `calc:opp.O-0005.days_to_expected_close` | -32 days | Days until expected close (negative = overdue) | opp:O-0005 |
| 5 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 6 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 7 | `client:C007` |  | Client record |  |
| 8 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 9 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 10 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 11 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 12 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 13 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 14 | `calc:usage.LIVE_DATA.vs_prev_pct` | +24.8% | LIVE_DATA: change vs previous 3 months (seasonal, use with care) | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 15 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 16 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 17 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0276 |
| 18 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C007 |
| 19 | `calc:support.tickets_12m` | 4 | Tickets opened in the last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0195 +1 more |
| 20 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 21 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 22 | `calc:support.csat_avg_recent` | 4 | Average CSAT (1-5), last 90 days | ticket:T-0276 |
| 23 | `calc:support.avg_resolution_days_recent` | 3 days | Average days to close, tickets opened in the last 90 days | ticket:T-0276 |
| 24 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 25 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 26 | `usage:U-00500` |  | Monthly usage row |  |
| 27 | `usage:U-00501` |  | Monthly usage row |  |
| 28 | `usage:U-00502` |  | Monthly usage row |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
