# Varrow Racing Authority — at risk briefing
*As of 2026-11-01 · client C007 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 18 passed, 3 removed, 1 flagged · data confidence: Low (details in verification.md)*

> **Rep's question:** Is this account at risk, why, and what should I do?

## Headline
- Risk level is high — but it is commercial/administrative, not satisfaction. No signed contract is in force (the last one ended **32 days** [1] ago), and the pending contract of **€200,000** [2] has sat unsigned **31 days** [3] past its start date. [4]
- The renewal opportunity is still in Negotiation **32 days** [5] after its expected close date. The blocker is a data-rights clause in their legal review, per the latest note. [6][7]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [8] |
| Country / owner | FR · Tomas Ferreira [8] |
| Customer since | 2021-10-01 [8] |
| Contract in force | **none** (in force: no) [9] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [4] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [10][2] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [6][11] |

## Risk assessment
- Strongest signal: no signed contract in force (**no** [9]), **32 days** [1] since K-0011 expired, and no auto-renew on it. [4]
- Second strongest: K-0045 is drafted at **€200,000** [2] (**+5.8%** [12] vs current ARR) but unsigned **31 days** [3] past its **2026-10-01** [2] start.
- The renewal opp O-0005 (**€200,000** [6]) is **32 days** [5] past its expected close, still in Negotiation; recorded next step is legal review of the data-rights clause.
- Weak signals: support is quiet — **0** [13] open tickets, **0** [14] P1s and **0** [15] P2s in the last year, CSAT averaging **4.33** [16].

## Usage trend
- LIVE_DATA is the growth engine: **+16.9%** [17] year on year, from **8,131 API calls (thousands)** [18] to **9,504 API calls (thousands)** [19].
- STATS_ARCHIVE is up modestly at **+3.4%** [20] (**399 queries (thousands)** [21]).
- INTEGRITY is the only decliner at **-6.0%** [22] (**640 matches monitored** [23] vs **681 matches monitored** [24]); overage is trivial at **€90** [25] for the year, so it isn't worth a fight.

## Support & relationship
- **1** [26] ticket in the last **90 days** [27], an access issue; average close time **3 days** [28].
- CSAT is thin but positive: **4.33** [16] across **3** [29] responses; the recent single score of **4** [30] is one response and not reliable.
- Relationship reads cooperative, not at risk: the note says terms were agreed commercially and their legal team is reviewing the data-rights clause — but that note is **52 days** [31] old, so treat it as possibly out of date. [7]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Call your legal counterpart today and get a firm date for finishing the data-rights review — the pending contract is already **31 days** [3] past start. [2][6]
- Confirm internally that interim service through the legal review is approved; the note records them asking for uninterrupted service after 30 September and your action to confirm this internally. [7]
- Update O-0005 in the CRM: move it out of Negotiation with a revised close date, since it is **32 days** [5] overdue. [6]
- Decide how to frame the **€11,000** [32] uplift against the fact that LIVE_DATA usage is up **+16.9%** [17] — use growth as the justification, not as a surprise in the paperwork.
- Log the call afterwards; the most recent meeting note is **52 days** [31] old. [7]

## Appendix: also worth a look
- All three products show usage in 2026-10 with no contract line covering that month — service is running uncovered, which is a revenue-recognition and goodwill exposure, not just a paperwork point. [2] ⚠

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_since_last_contract_end` | 32 days | Days since the last signed contract ended | contracts:K-0011 |
| 2 | `contracts:K-0045` |  | renewal contract, status pending_signature, 2026-10-01 to 2028-09-30, auto-renew N, signed None |  |
| 3 | `calc:contract.pending.days_past_start` | 31 days | Days the pending contract's start date has passed without signature | contracts:K-0045 |
| 4 | `contracts:K-0011` |  | renewal contract, status expired, 2024-10-01 to 2026-09-30, auto-renew N, signed 2024-08-25 |  |
| 5 | `calc:opp.O-0005.days_past_expected_close` | 32 days | Days since the expected close date passed (still open) | opp:O-0005 |
| 6 | `opp:O-0005` |  | renewal opportunity stage Negotiation, expected close 2026-09-30: Legal review of data-rights clause |  |
| 7 | `note:N-009` |  | Meeting note: Renewal negotiation (2026-09-10) |  |
| 8 | `client:C007` |  | Client record |  |
| 9 | `calc:contract.in_force` | no | A signed contract is in force today | contracts:K-0011, contracts:K-0045 |
| 10 | `calc:contract.pending_count` | 1 | Contracts drafted but not signed | contracts:K-0045 |
| 11 | `calc:contract.renewal_opp.vs_current_arr_pct` | +5.8% | Proposed renewal ARR vs current ARR | opp:O-0005, contracts:K-0011 |
| 12 | `calc:contract.pending.arr_change_pct` | +5.8% | Pending contract ARR vs last signed ARR | contracts:K-0045, contracts:K-0011 |
| 13 | `calc:support.open_count` | 0 | Tickets currently open | client:C007 |
| 14 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C007 |
| 15 | `calc:support.p2_12m` | 0 | P2 tickets in the last 12 months | client:C007 |
| 16 | `calc:support.csat_avg_12m` | 4.33 | Average CSAT (1-5), last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 17 | `calc:usage.LIVE_DATA.yoy_pct` | +16.9% | LIVE_DATA: change vs same months last year | usage:U-00495, usage:U-00498, usage:U-00501 +3 more |
| 18 | `calc:usage.LIVE_DATA.last_year_units` | 8,131 API calls (thousands) | LIVE_DATA: units used 2025-08 to 2025-10 | usage:U-00459, usage:U-00462, usage:U-00465 |
| 19 | `calc:usage.LIVE_DATA.recent_units` | 9,504 API calls (thousands) | LIVE_DATA: units used 2026-08 to 2026-10 | usage:U-00495, usage:U-00498, usage:U-00501 |
| 20 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +3.4% | STATS_ARCHIVE: change vs same months last year | usage:U-00496, usage:U-00499, usage:U-00502 +3 more |
| 21 | `calc:usage.STATS_ARCHIVE.recent_units` | 399 queries (thousands) | STATS_ARCHIVE: units used 2026-08 to 2026-10 | usage:U-00496, usage:U-00499, usage:U-00502 |
| 22 | `calc:usage.INTEGRITY.yoy_pct` | -6.0% | INTEGRITY: change vs same months last year | usage:U-00494, usage:U-00497, usage:U-00500 +3 more |
| 23 | `calc:usage.INTEGRITY.recent_units` | 640 matches monitored | INTEGRITY: units used 2026-08 to 2026-10 | usage:U-00494, usage:U-00497, usage:U-00500 |
| 24 | `calc:usage.INTEGRITY.last_year_units` | 681 matches monitored | INTEGRITY: units used 2025-08 to 2025-10 | usage:U-00458, usage:U-00461, usage:U-00464 |
| 25 | `calc:usage.INTEGRITY.est_overage_eur_12m` | €90 | INTEGRITY: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00470 |
| 26 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0276 |
| 27 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C007 |
| 28 | `calc:support.avg_resolution_days_recent` | 3 days | Average days to close, tickets opened in the last 90 days | ticket:T-0276 |
| 29 | `calc:support.csat_n_12m` | 3 | CSAT responses, last 12 months | ticket:T-0168, ticket:T-0179, ticket:T-0276 |
| 30 | `calc:support.csat_avg_recent` | 4 | Average CSAT (1-5), last 90 days | ticket:T-0276 |
| 31 | `calc:notes.latest_age_days` | 52 days | Days since most recent meeting note | note:N-009 |
| 32 | `calc:contract.renewal_opp.vs_current_arr_eur` | €11,000 | Proposed renewal ARR minus current ARR | opp:O-0005, contracts:K-0011 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
