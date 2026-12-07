# Marrowfield Sports Network — meeting prep briefing
*As of 2026-11-01 · client C005 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 20 statements checked, 19 passed, 1 removed, 1 flagged · data confidence: Medium (details in verification.md)*

> **Rep's question:** I am meeting the client soon. What do I need to know?

## Headline
- Renewal is effectively locked: the contract auto-renews unless notice is given, the notice deadline was **2026-10-01** [1] (**31 days** [2] ago), and the term ends in **29 days** [3]. Don't go in to renegotiate price — confirm the renewal and spend the meeting on WIDGETS headroom and their feature request. [4] ⚠
- WIDGETS is the live pressure point: **97%** [5] of included volume, **2** [6] months over entitlement and about **€510** [7] in estimated overage over the last year. Expect them to raise it.
- Support is quiet (**0** [8] open, **1** [9] ticket in the last **90 days** [10]), but the most recent note is **165 days** [11] old and there are **0** [12] open opportunities — nothing in the pipeline is being worked. [13]

## Account snapshot
| | |
|---|---|
| Segment / tier | Broadcaster · Core [14] |
| Country / owner | IT · Grace Okafor [14] |
| Customer since | 2019-11-01 [14] |
| Contract in force | K-0008, 2025-12-01 to 2026-11-30 [4] |
| Current ARR | €363,000 [4] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-10-01 (**passed** 31 days ago) [4][1][2] |
| Products on contract | 4 [15] |

## Where things stand
- Contract **K-0008** [4] runs to **2026-11-30** [4] at **€363,000** [4] ARR; it auto-renews unless notice is given, and the **60 days** [4] notice window closed on **2026-10-01** [1].
- Last renewal lifted ARR **+4.3%** [16] (**€348,000** [17] to **€363,000** [4]); no contract is drafted and unsigned (**0** [18] prepared), so there's no paper in flight.
- There are **0** [12] open opportunities and no deals closed in the last year on record, so any growth has to come from the existing four products.
- They hold all four products (**4** [15] on contract) and have been a customer for **7** [19] years — this is a base-retention conversation, not an acquisition one.

## Usage and support
- WIDGETS is at **97%** [5] of included volume, with **2** [6] months over entitlement and roughly **€510** [7] in estimated overage over the last year — the only line that could draw a billing conversation.
- The other three lines have headroom: LIVE_DATA **70%** [20], STREAM **79%** [21], STATS_ARCHIVE **70%** [22], all with **0** [23] months over included volume over the last year.
- Year on year, LIVE_DATA **+6.8%** [24], STREAM **+3.9%** [25] and WIDGETS **+5.5%** [26] are up; STATS_ARCHIVE is down **-5.9%** [27] — the only declining product.

## What they told us
- The only note on file is **165 days** [11] old (**2026-05-20** [13], "Account check-in" by **Grace Okafor** [14]): they couldn't find their March usage statement in the portal and a support ticket was raised; they said widgets were performing well on their website.
- The widget comment is borne out by the data — WIDGETS usage is up **+5.5%** [26] year on year — which fits with it being the line closest to its ceiling. [13]
- The note records an action for Grace to chase the missing statement; nothing in the ticket record confirms how it was resolved, so ask them directly whether the portal issue is fixed. [13]

## Check before you go
- The May note says they couldn't find their March usage statement and a ticket was raised — no ticket on that topic appears in the recent record, so ask whether it was resolved and whether the portal is now working for them. [13]

## Recommended next steps
- Before the meeting, confirm internally that the auto-renewal on **2026-11-30** [4] is being processed given the **2026-10-01** [1] notice deadline has passed — don't walk in without knowing the renewal status.
- Come prepared to discuss WIDGETS headroom: at **97%** [5] utilisation with **€510** [7] in estimated overage last year, propose an entitlement change or a watch on the next renewal — don't leave it as an unspoken surprise.
- Ask about the feature request behind the recent ticket (**1** [28] in the last **90 days** [10]) and take an owner and a date.
- Ask about STATS_ARCHIVE (**-5.9%** [27] year on year) and how they're using it — a declining product is the one most likely to get dropped at the following renewal.
- Chase the missing March statement personally and confirm the portal issue is closed, since the note's action item is **165 days** [11] old and nothing shows it was resolved. [13]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.notice_deadline` | 2026-10-01 | Notice deadline (end date minus notice period) | contracts:K-0008 |
| 2 | `calc:contract.days_since_notice_deadline` | 31 days | Days since the notice deadline passed | contracts:K-0008 |
| 3 | `calc:contract.days_to_end` | 29 days | Days until contract end | contracts:K-0008 |
| 4 | `contracts:K-0008` |  | renewal contract, status active, 2025-12-01 to 2026-11-30, auto-renew Y, signed 2025-11-22 |  |
| 5 | `calc:usage.WIDGETS.utilisation_recent` | 97% | WIDGETS: used / included volume, 2026-08 to 2026-10 | usage:U-00350, usage:U-00354, usage:U-00358 |
| 6 | `calc:usage.WIDGETS.months_over_included_12m` | 2 | WIDGETS: months above included volume (last 12 months) | usage:U-00318, usage:U-00322, usage:U-00326 +8 more |
| 7 | `calc:usage.WIDGETS.est_overage_eur_12m` | €510 | WIDGETS: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00322, usage:U-00358 |
| 8 | `calc:support.open_count` | 0 | Tickets currently open | client:C005 |
| 9 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0267 |
| 10 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C005 |
| 11 | `calc:notes.latest_age_days` | 165 days | Days since most recent meeting note | note:N-010 |
| 12 | `calc:opp.open_count` | 0 | Open opportunities | client:C005 |
| 13 | `note:N-010` |  | Meeting note: Account check-in (2026-05-20) |  |
| 14 | `client:C005` |  | Client record |  |
| 15 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0008, line:L-00024, line:L-00025 +2 more |
| 16 | `calc:contract.arr_change_pct_last_renewal` | +4.3% | ARR change at last renewal (current vs previous contract) | contracts:K-0008, contracts:K-0007 |
| 17 | `contracts:K-0007` |  | renewal contract, status expired, 2023-12-01 to 2025-11-30, auto-renew Y, signed 2023-11-11 |  |
| 18 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0007, contracts:K-0008 |
| 19 | `calc:profile.tenure_years` | 7 | Years as a customer | client:C005 |
| 20 | `calc:usage.LIVE_DATA.utilisation_recent` | 70% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00347, usage:U-00351, usage:U-00355 |
| 21 | `calc:usage.STREAM.utilisation_recent` | 79% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00349, usage:U-00353, usage:U-00357 |
| 22 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 70% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00348, usage:U-00352, usage:U-00356 |
| 23 | `calc:usage.LIVE_DATA.months_over_included_12m` | 0 | LIVE_DATA: months above included volume (last 12 months) | usage:U-00315, usage:U-00319, usage:U-00323 +8 more |
| 24 | `calc:usage.LIVE_DATA.yoy_pct` | +6.8% | LIVE_DATA: change vs same months last year | usage:U-00347, usage:U-00351, usage:U-00355 +3 more |
| 25 | `calc:usage.STREAM.yoy_pct` | +3.9% | STREAM: change vs same months last year | usage:U-00349, usage:U-00353, usage:U-00357 +3 more |
| 26 | `calc:usage.WIDGETS.yoy_pct` | +5.5% | WIDGETS: change vs same months last year | usage:U-00350, usage:U-00354, usage:U-00358 +3 more |
| 27 | `calc:usage.STATS_ARCHIVE.yoy_pct` | -5.9% | STATS_ARCHIVE: change vs same months last year | usage:U-00348, usage:U-00352, usage:U-00356 +3 more |
| 28 | `calc:support.category.feature_request_recent` | 1 | Feature request tickets in the last 90 days | ticket:T-0267 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
