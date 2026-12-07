# Varrow Racing Authority — renewal briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 19 statements checked, 19 passed, 0 removed, 0 flagged · data confidence: Low (details in verification.md)*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- There is no signed contract in force: the last contract ended **2026-09-30** [1], **32 days** [2] ago, and the pending renewal still needs a signature. [3]
- The unsigned renewal is **€200,000** [3], up **+5.8%** [4] (**€11,000** [5]) on the last contract, at stage **Negotiation** [6]; get it signed before pushing anything else.
- Usage supports the uplift only on LIVE_DATA (**+16.9%** [7]); INTEGRITY is down (**-6.0%** [8]) and STATS_ARCHIVE is flat (**+3.4%** [9]), so the price argument rests on the data feed.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [10] |
| Country / owner | FR · Tomas Ferreira [10] |
| Customer since | 2021-10-01 [10] |
| Contract in force | **none** (in force: no) [11] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [1] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [12][3] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [6][13] |

## Renewal position
- The last signed contract (K-0011, **€189,000** [1]) expired **2026-09-30** [1], **32 days** [2] ago, and there is no signed contract in force (**no** [11]).
- The pending contract K-0045 (**€200,000** [3]) should have started **2026-10-01** [3] and is **31 days** [14] past its start date unsigned; it does not auto-renew, so nothing rolls over automatically.
- The renewal opportunity O-0005 sits in **Negotiation** [6], expected close was **2026-09-30** [6] (**32 days** [15] ago). Its amount matches the pending contract at **€200,000** [6].
- Terms were agreed commercially as of the last note; the blocker is their legal team's review of the data-rights clause, not price. [16]

## Usage vs contract
- LIVE_DATA is the growth line: **+16.9%** [7] year on year, with no months above included volume (**0** [17]) and no overage bill (**€0** [18]).
- INTEGRITY is the soft line: **-6.0%** [8] year on year, with only **1** [19] month above included volume and trivial overage (**€90** [20]) — this is the downsell risk.
- STATS_ARCHIVE is stable at **+3.4%** [9] year on year with no overage (**€0** [21]); it neither justifies nor blocks an uplift.
- Utilisation of included volume is **unknown** [22] for LIVE_DATA, **unknown** [23] for INTEGRITY and **unknown** [24] for STATS_ARCHIVE — there is no signed line covering the recent period, so you cannot argue cap-hitting from data alone.

## Relationship & support
- Support is quiet: **1** [25] ticket in the last **90 days** [26], **0** [27] open, and no P1 or P2 in the last year (**0** [28], **0** [29]).
- CSAT averages **4.33** [30] over the last year, but on only **3** [31] responses — treat it as indicative, not a trend.
- The only relationship note is dated **2026-09-10** [16], **52 days** [32] ago, and confirms the customer wants uninterrupted service past the old end date while legal finishes — service quality is not the risk.

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Confirm internally what interim arrangement (if any) covers usage since **2026-09-30** [1] — the customer asked for continuity and the action in the note is still open. [16]
- Get a date from their legal counsel on the data-rights clause review, then chase the K-0045 signature — it is **31 days** [14] past its start date. [3]
- Update or close O-0005: expected close passed **32 days** [15] ago and it is still in **Negotiation** [6].
- Lead the price conversation with LIVE_DATA's **+16.9%** [7] growth to defend the **+5.8%** [4] increase, and have a response ready for INTEGRITY's **-6.0%** [8] decline. [3]
- Book a check-in: the last meeting note is **52 days** [32] old, so the relationship view is stale going into signing. [16]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 2 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 3 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 4 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 5 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |
| 6 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 7 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 8 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 9 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 10 | `client:C007` |  | Client record |  |
| 11 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 12 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 13 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 14 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 15 | `calc:opp.O-0005.days_past_expected_close` | 32 days | Days since the expected close date passed (still open) | opp:O-0005 |
| 16 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 17 | `calc:usage.LIVE_DATA.months_over_included_12m` | 0 | LIVE_DATA: months above included volume (last 12 months) | usage:U-00468, usage:U-00471, usage:U-00474 +9 more |
| 18 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €0 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C007 |
| 19 | `calc:usage.INTEGRITY.months_over_included_12m` | 1 | INTEGRITY: months above included volume (last 12 months) | usage:U-00467, usage:U-00470, usage:U-00473 +9 more |
| 20 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €90 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00470 |
| 21 | `calc:usage.STATS_ARCHIVE.est_overage_eur_12m` | €0 | STATS_ARCHIVE: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C007 |
| 22 | `calc:usage.LIVE_DATA.utilisation_recent` | unknown | LIVE_DATA: used / included volume, recent window | usage:U-00495, usage:U-00498, usage:U-00501 |
| 23 | `calc:usage.INTEGRITY.utilisation_recent` | unknown | INTEGRITY: used / included volume, recent window | usage:U-00494, usage:U-00497, usage:U-00500 |
| 24 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | unknown | STATS_ARCHIVE: used / included volume, recent window | usage:U-00496, usage:U-00499, usage:U-00502 |
| 25 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0276 |
| 26 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C007 |
| 27 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 28 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C007 |
| 29 | `calc:support.p2_12m` | 0 | P2 tickets in the last 12 months | client:C007 |
| 30 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 31 | `calc:support.csat_n_12m` | 3 | CSAT responses, last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 32 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
