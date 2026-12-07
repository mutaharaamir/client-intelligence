# Marrowfield Sports Network — meeting prep briefing
*As of 2026-11-01 · client C005 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 18 statements checked, 17 passed, 1 removed, 1 flagged*

> **Rep's question:** I am meeting the client soon. What do I need to know?

## Headline
- The renewal is effectively already decided: the contract auto-renews, and the notice deadline passed **-31 days** [1] ago, with only **29 days** [2] left. Confirm intent and reset terms rather than treating this as a catch-up.
- WIDGETS is the one live commercial thread: **97%** [3] utilisation, **2** [4] months over included volume in the last year, and the only overage on the account at **€510** [5].
- Everything else is quiet: no open tickets, no open opportunities, and last renewal grew ARR only **+4.3%** [6]. Your notes are **165 days** [7] old, so don't rely on them for tone.

## Account snapshot
| | |
|---|---|
| Segment / tier | Broadcaster · Core [8] |
| Country / owner | IT · Grace Okafor [8] |
| Customer since | 2019-11-01 [8] |
| Contract in force | K-0008, 2025-12-01 to 2026-11-30 [9] |
| Current ARR | €363,000 [9] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-10-01 (-31 days away) [9][10][1] |
| Products on contract | 4 [11] |

## Where things stand
- Contract **K-0008** [9] runs to **2026-11-30** [9], **29 days** [2] out, on auto-renew with a **60 days** [9] notice period. The notice deadline was **2026-10-01** [10] — already gone, so renewal happens unless both sides agree otherwise.
- Current ARR is **€363,000** [9] across **4** [11] products; the last renewal moved it only **+4.3%** [6] from **€348,000** [12].
- There are **0** [13] open opportunities and **0** [14] drafted contracts, so any expansion has to be created in this conversation — nothing is in the pipeline.

## Usage and support
- WIDGETS is at **97%** [3] of included volume, was over included volume in **2** [4] months of the last year, and generated **€510** [5] in overage. That is your capacity argument.
- The other three lines have headroom: LIVE_DATA **70%** [15] (**+6.8%** [16] year on year), STREAM **79%** [17] (**+3.9%** [18]), STATS_ARCHIVE **70%** [19] (**-5.9%** [20], the only line down). None produced overage.

## What they told us
- The only meeting note is **165 days** [7] old (account check-in, **2026-05-20** [21]). It records two things: a missing March usage statement they had to chase, and Widgets performing well on their site.
- The Widgets claim holds up — usage is up **+5.5%** [22] year on year — which supports the case for more capacity rather than a discount. [21]
- The portal statement complaint is still a plausible thing for them to raise; there is no ticket on file for it now that the account shows no open tickets. [21]

## Check before you go
- Notes say they raised a support ticket about the missing March usage statement, but the account shows no open tickets and nothing on file matches it — ask whether that got resolved and whether they still have trouble finding statements in the portal. [21][23]

## Recommended next steps
- Open with renewal intent. The notice deadline passed on **2026-10-01** [10] and the contract ends **2026-11-30** [9], so agree with them what the next term looks like before it auto-renews.
- Bring a WIDGETS capacity proposal: they are at **97%** [3] utilisation against **44** [24] included per month. Propose a higher included volume instead of leaving them on overage.
- Do not lead with discount. Last renewal added only **+4.3%** [6] of ARR; anchor any concession to increased WIDGETS commitment.
- After the meeting, log a fresh note — the current one is **165 days** [7] old and the next rep will have nothing current to work from. [21]

## Data gaps & confidence
**Overall confidence: Medium** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Medium | missing month |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **warn** · missing month: LIVE_DATA: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: STATS_ARCHIVE: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: STREAM: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: WIDGETS: no usage rows for 2026-03 (unknown, not zero) 
- **info** · history truncated: customer since 2019-11-01 but earliest contract on file starts 2023-12-01; earlier contract history not available [8][12]

## Verification notes
18 statements checked, 17 passed, 1 removed, 1 flagged.
- Removed from *Usage and support*: "Support is clean: {{support.open_count}} open tickets, {{support.p1_recent}} P1 and {{support.p2_recent}} P2 in the last {{support.window_days}}, CSAT averaging {{support.csat_avg_12m}} over the last year. The one P1 on record was a LIVE_DATA outage in March, closed at CSAT 5." — number(s) not from a fact: 5
- ⚠ Flagged in *Also worth a look* (not removed): The cited note says only that they could not find their March usage statement in the portal; it does not show March usage data is missing for all four products.

## Appendix: also worth a look
- March usage data is missing for all four products, which fits their note about not finding the March statement. If they raise billing for that month, say it's being checked rather than reconstructing it in the room. [21] ⚠ *The cited note says only that they could not find their March usage statement in the portal; it does not show March usage data is missing for all four products.*

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_to_notice_deadline` | -31 days | Days until notice deadline | contracts:K-0008 |
| 2 | `calc:contract.days_to_end` | 29 days | Days until contract end | contracts:K-0008 |
| 3 | `calc:usage.WIDGETS.utilisation_recent` | 97% | WIDGETS: used / included volume, 2026-08 to 2026-10 | usage:U-00350, usage:U-00354, usage:U-00358 |
| 4 | `calc:usage.WIDGETS.months_over_included_12m` | 2 | WIDGETS: months above included volume (last 12 months) | usage:U-00318, usage:U-00322, usage:U-00326 +8 more |
| 5 | `calc:usage.WIDGETS.est_overage_eur_12m` | €510 | WIDGETS: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00322, usage:U-00358 |
| 6 | `calc:contract.arr_change_pct_last_renewal` | +4.3% | ARR change at last renewal (current vs previous contract) | contracts:K-0008, contracts:K-0007 |
| 7 | `calc:notes.latest_age_days` | 165 days | Days since most recent meeting note | note:N-010 |
| 8 | `client:C005` |  | Client record |  |
| 9 | `contracts:K-0008` |  | renewal contract, status active, 2025-12-01 to 2026-11-30, auto-renew Y, signed 2025-11-22 |  |
| 10 | `calc:contract.notice_deadline` | 2026-10-01 | Notice deadline (end date minus notice period) | contracts:K-0008 |
| 11 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0008, line:L-00024, line:L-00025 +2 more |
| 12 | `contracts:K-0007` |  | renewal contract, status expired, 2023-12-01 to 2025-11-30, auto-renew Y, signed 2023-11-11 |  |
| 13 | `calc:opp.open_count` | 0 | Open opportunities | client:C005 |
| 14 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0007, contracts:K-0008 |
| 15 | `calc:usage.LIVE_DATA.utilisation_recent` | 70% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00347, usage:U-00351, usage:U-00355 |
| 16 | `calc:usage.LIVE_DATA.yoy_pct` | +6.8% | LIVE_DATA: change vs same months last year | usage:U-00347, usage:U-00351, usage:U-00355 +3 more |
| 17 | `calc:usage.STREAM.utilisation_recent` | 79% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00349, usage:U-00353, usage:U-00357 |
| 18 | `calc:usage.STREAM.yoy_pct` | +3.9% | STREAM: change vs same months last year | usage:U-00349, usage:U-00353, usage:U-00357 +3 more |
| 19 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 70% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00348, usage:U-00352, usage:U-00356 |
| 20 | `calc:usage.STATS_ARCHIVE.yoy_pct` | -5.9% | STATS_ARCHIVE: change vs same months last year | usage:U-00348, usage:U-00352, usage:U-00356 +3 more |
| 21 | `note:N-010` |  | Meeting note: Account check-in (2026-05-20) |  |
| 22 | `calc:usage.WIDGETS.yoy_pct` | +5.5% | WIDGETS: change vs same months last year | usage:U-00350, usage:U-00354, usage:U-00358 +3 more |
| 23 | `calc:support.open_count` | 0 | Tickets currently open | client:C005 |
| 24 | `line:L-00026` |  | Contract line |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
