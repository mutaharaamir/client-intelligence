# Marrowfield Sports Network — meeting prep briefing
*As of 2026-11-01 · client C005 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 20 statements checked, 17 passed, 3 removed, 3 flagged (details in verification.md)*

> **Rep's question:** I am meeting the client soon. What do I need to know?

## Headline
- Renewal is the meeting: contract **K-0008** [1] ends in **29 days** [2] and auto-renews, and the **60 days** [1] notice deadline passed **31 days** [3] ago, so the client can no longer give notice — lead with renewal status and get a decision now.
- Nothing in the data suggests a fight: usage is up or near-flat on all four lines, support is quiet with no open tickets, and the last renewal grew ARR **+4.3%** [4] — ask for same-or-better. [5] ⚠ *Claims usage is up or near-flat on all four lines and support is quiet with no open tickets, but the cited evidence only supports the ARR change and one expired contract record.*
- One live pricing issue: WIDGETS is at **97%** [6] of included volume with **2** [7] months above included and roughly **€510** [8] of estimated overage over the last year — expect them to raise it.

## Account snapshot
| | |
|---|---|
| Segment / tier | Broadcaster · Core [9] |
| Country / owner | IT · Grace Okafor [9] |
| Customer since | 2019-11-01 [9] |
| Contract in force | K-0008, 2025-12-01 to 2026-11-30 [1] |
| Current ARR | €363,000 [1] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-10-01 (**passed** 31 days ago) [1][10][3] |
| Products on contract | 4 [11] |

## Where things stand
- Contract **K-0008** [1] runs **2025-12-01** [1] to **2026-11-30** [1], term **12** [1], ARR **€363,000** [1], and it auto-renews unless notice is given.
- The **60 days** [1] notice deadline was **2026-10-01** [10], so renewal is effectively locked in — the conversation is about terms, not whether they stay.
- Last renewal went from **€348,000** [5] to **€363,000** [1], a **+4.3%** [4] uplift — use that as the anchor rather than opening with a concession.

## Usage and support
- Year on year: LIVE_DATA **+6.8%** [12], STREAM **+3.9%** [13], WIDGETS **+5.5%** [14], STATS_ARCHIVE **-5.9%** [15] — three lines growing, archive slightly down and the one to ask about.
- Utilisation is comfortable on three lines — LIVE_DATA **70%** [16], STREAM **79%** [17], STATS_ARCHIVE **70%** [18] — with no months over included volume and no overage on any of them. ⚠ *Asserts no months over included volume and no overage on all three lines, but the evidence only gives utilisation percentages, not overage or months-over data.*
- Support is quiet: **1** [19] ticket in the last **90 days** [20], **0** [21] open, no P1 or P2 in the recent window, and CSAT **4.17** [22] over the last year. ⚠ *States no P1 or P2 in the recent window, but the cited evidence provides no ticket-priority data.*

## What they told us
- The most recent note is **165 days** [23] old (**2026-05-20** [24]), so treat it as background, not current state — nothing has been logged since.
- Notes say WIDGETS were performing well on their website; the data agrees — **+5.5%** [14] year on year — but the same note missed that they are now running at **97%** [6] utilisation. [24]
- Notes say they could not find their March usage statement in the portal and Grace was to chase it; there are **0** [21] open tickets now, so confirm it was resolved before they raise it again. [24]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Open with renewal: confirm they intend to continue and agree terms before **2026-11-30** [1], since the notice window closed on **2026-10-01** [10].
- Bring a WIDGETS upsell: with **2** [7] months above included and about **€510** [8] in estimated overage, propose a higher allowance instead of letting them pay overage. [25]
- Ask what is behind the STATS_ARCHIVE decline of **-5.9%** [15] — whether it is a workflow change or a tool they have replaced — before the renewal terms are set.
- Ask whether the missing March usage statement from the last note was ever delivered, and confirm portal access is working. [24]
- Use the last renewal uplift of **+4.3%** [4] as your pricing anchor and ask for at least the same this time. [5]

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
- **info** · history truncated: customer since 2019-11-01 but earliest contract on file starts 2023-12-01; earlier contract history not available [9][5]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `contracts:K-0008` |  | renewal contract, status active, 2025-12-01 to 2026-11-30, auto-renew Y, signed 2025-11-22 |  |
| 2 | `calc:contract.days_to_end` | 29 days | Days until contract end | contracts:K-0008 |
| 3 | `calc:contract.days_since_notice_deadline` | 31 days | Days since the notice deadline passed | contracts:K-0008 |
| 4 | `calc:contract.arr_change_pct_last_renewal` | +4.3% | ARR change at last renewal (current vs previous contract) | contracts:K-0008, contracts:K-0007 |
| 5 | `contracts:K-0007` |  | renewal contract, status expired, 2023-12-01 to 2025-11-30, auto-renew Y, signed 2023-11-11 |  |
| 6 | `calc:usage.WIDGETS.utilisation_recent` | 97% | WIDGETS: used / included volume, 2026-08 to 2026-10 | usage:U-00350, usage:U-00354, usage:U-00358 |
| 7 | `calc:usage.WIDGETS.months_over_included_12m` | 2 | WIDGETS: months above included volume (last 12 months) | usage:U-00318, usage:U-00322, usage:U-00326 +8 more |
| 8 | `calc:usage.WIDGETS.est_overage_eur_12m` | €510 | WIDGETS: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00322, usage:U-00358 |
| 9 | `client:C005` |  | Client record |  |
| 10 | `calc:contract.notice_deadline` | 2026-10-01 | Notice deadline (end date minus notice period) | contracts:K-0008 |
| 11 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0008, line:L-00024, line:L-00025 +2 more |
| 12 | `calc:usage.LIVE_DATA.yoy_pct` | +6.8% | LIVE_DATA: change vs same months last year | usage:U-00347, usage:U-00351, usage:U-00355 +3 more |
| 13 | `calc:usage.STREAM.yoy_pct` | +3.9% | STREAM: change vs same months last year | usage:U-00349, usage:U-00353, usage:U-00357 +3 more |
| 14 | `calc:usage.WIDGETS.yoy_pct` | +5.5% | WIDGETS: change vs same months last year | usage:U-00350, usage:U-00354, usage:U-00358 +3 more |
| 15 | `calc:usage.STATS_ARCHIVE.yoy_pct` | -5.9% | STATS_ARCHIVE: change vs same months last year | usage:U-00348, usage:U-00352, usage:U-00356 +3 more |
| 16 | `calc:usage.LIVE_DATA.utilisation_recent` | 70% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00347, usage:U-00351, usage:U-00355 |
| 17 | `calc:usage.STREAM.utilisation_recent` | 79% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00349, usage:U-00353, usage:U-00357 |
| 18 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 70% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00348, usage:U-00352, usage:U-00356 |
| 19 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0267 |
| 20 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C005 |
| 21 | `calc:support.open_count` | 0 | Tickets currently open | client:C005 |
| 22 | `calc:support.csat_avg_12m` | 4.17 | Average CSAT (1-5), last 12 months | ticket:T-0167, ticket:T-0181, ticket:T-0194 +3 more |
| 23 | `calc:notes.latest_age_days` | 165 days | Days since most recent meeting note | note:N-010 |
| 24 | `note:N-010` |  | Meeting note: Account check-in (2026-05-20) |  |
| 25 | `line:L-00026` |  | Contract line |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
