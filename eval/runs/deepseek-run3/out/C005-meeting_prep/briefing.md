# Marrowfield Sports Network — meeting prep briefing
*As of 2026-11-01 · client C005 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 3 statements checked, 3 passed, 0 removed, 2 flagged, 3 required section(s) missing (details in verification.md)*

> **Rep's question:** I am meeting the client soon. What do I need to know?

## Headline
- Renewal is effectively already decided by the clock: the contract auto-renews unless notice is given, the notice deadline passed **31 days** [1] ago, and there is no drafted renewal (**0** [2]). Open the meeting on term and sizing, not on whether to renew.
- WIDGETS is the commercial story: **97%** [3] utilisation, **2** [4] months over included volume and **€510** [5] overage accruing against **44** [6] included per month. ⚠ *The text says overage is 'accruing' and frames 97% utilisation with €510 overage, but the evidence is historical overage over the last 12 months, not accruing overage against the 44 included per month.*
- Everything else is steady: usage up modestly across LIVE_DATA, STREAM and WIDGETS, STATS_ARCHIVE slightly down, no open tickets or opportunities. Our only meeting note is **165 days** [7] old, so treat it as background, not current. ⚠ *Claims about usage direction (up modestly, STATS_ARCHIVE slightly down, no open tickets/opportunities) are not supported by the cited evidence, which only includes the meeting-note age.*

## Account snapshot
| | |
|---|---|
| Segment / tier | Broadcaster · Core [8] |
| Country / owner | IT · Grace Okafor [8] |
| Customer since | 2019-11-01 [8] |
| Contract in force | K-0008, 2025-12-01 to 2026-11-30 [9] |
| Current ARR | €363,000 [9] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-10-01 (**passed** 31 days ago) [9][10][1] |
| Products on contract | 4 [11] |

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps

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

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_since_notice_deadline` | 31 days | Days since the notice deadline passed | contracts:K-0008 |
| 2 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0007, contracts:K-0008 |
| 3 | `calc:usage.WIDGETS.utilisation_recent` | 97% | WIDGETS: used / included volume, 2026-08 to 2026-10 | usage:U-00350, usage:U-00354, usage:U-00358 |
| 4 | `calc:usage.WIDGETS.months_over_included_12m` | 2 | WIDGETS: months above included volume (last 12 months) | usage:U-00318, usage:U-00322, usage:U-00326 +8 more |
| 5 | `calc:usage.WIDGETS.est_overage_eur_12m` | €510 | WIDGETS: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00322, usage:U-00358 |
| 6 | `line:L-00026` |  | Contract line |  |
| 7 | `calc:notes.latest_age_days` | 165 days | Days since most recent meeting note | note:N-010 |
| 8 | `client:C005` |  | Client record |  |
| 9 | `contracts:K-0008` |  | renewal contract, status active, 2025-12-01 to 2026-11-30, auto-renew Y, signed 2025-11-22 |  |
| 10 | `calc:contract.notice_deadline` | 2026-10-01 | Notice deadline (end date minus notice period) | contracts:K-0008 |
| 11 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0008, line:L-00024, line:L-00025 +2 more |
| 12 | `contracts:K-0007` |  | renewal contract, status expired, 2023-12-01 to 2025-11-30, auto-renew Y, signed 2023-11-11 |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
