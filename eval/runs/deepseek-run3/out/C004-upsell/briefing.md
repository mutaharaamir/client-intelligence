# Quillon Esports — upsell briefing
*As of 2026-11-01 · client C004 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 20 statements checked, 17 passed, 3 removed, 2 flagged (details in verification.md)*

> **Rep's question:** Where can we grow this account (more volume or new products)?

## Headline
- Only one evidence-backed growth path: cross-sell WIDGETS and STATS_ARCHIVE — both are standard for this segment and every other Fantasy & Gaming client holds both. [1][2] ⚠ *Evidence only lists the two product records; it does not support that they are 'standard for this segment' or that 'every other Fantasy & Gaming client holds both'.*

## Account snapshot
| | |
|---|---|
| Segment / tier | Fantasy & Gaming · Growth [3] |
| Country / owner | ES · Elif Aydin [3] |
| Customer since | 2026-09-01 [3] |
| Contract in force | K-0006, 2026-09-01 to 2027-08-31 [4] |
| Current ARR | €48,000 [4] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2027-08-01 (273 days away) [4][5][6] |
| Products on contract | 1 [7] |

## Growth signals in usage
- No volume-upsell case: LIVE_DATA used **800 API calls (thousands)** [8] in its latest month against **2,000** [9] included per month.
- They have never exceeded included volume in the last year (**0** [10] months) and overage spend was **€0** [11].
- Any growth claim from usage is unproven: only **2** [12] months of data exist, so year-on-year and prior-window change are **unknown** [13] and **unknown** [14] respectively.
- Do not pitch a tier change on current numbers; the current line alone is **€48,000** [9] of the **€48,000** [4] ARR.

## New products (white space)
- WIDGETS is the strongest pitch: typically sold to this segment (**yes** [1]), held by **+100.0%** [15] of segment peers, no missing prerequisites, and it sits next to the LIVE_DATA they already buy. Indicative entry price **€30,000** [1]. ⚠ *Renders peer adoption as '+100.0%', which reads as growth, when the fact is a share of peers holding the product (100%).*
- STATS_ARCHIVE is the second pitch: segment fit (**yes** [2]), **+100.0%** [16] peer adoption, no prerequisites, cheaper entry at **€20,000** [2].
- Skip the rest for now: ODDS_LIVE has prerequisites met but no segment fit and no peer adoption, and ODDS_PRE, STREAM and FAN_INSIGHTS score at the bottom with no peer adoption and no demand tickets. [17]
- There is no inbound demand to lean on — zero tickets about any product they don't hold — so the case is peer precedent, not their stated interest. [1][2]

## Pipeline & blockers
- No open opportunities to build on (**0** [18]); the only recent deal was the LIVE_DATA new business win closed **2026-08-20** [19].
- Support is clean and gives no blocker: **0** [20] open tickets, **0** [21] in the last year, no P1 or P2, and no CSAT signal either way.
- No lost deals in the last year, so nothing to re-open or rebut. [19]
- Contract runs to **2027-08-31** [4] on auto-renew with a **30 days** [4] notice period, so there is room to bundle a cross-sell into the next renewal rather than a separate deal.

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Before the call, check whether the two segment peers actually use WIDGETS the way Quillon would; the adoption signal is only from two accounts. [1][2]
- Lead with WIDGETS paired to LIVE_DATA, at an indicative **€30,000** [1] entry; bring STATS_ARCHIVE as the cheaper add-on at **€20,000** [2].
- Ask what they plan to build on the LIVE_DATA feed over the next six months — that is the only way to test fit, since there is no usage trend to read from **2** [12] months of data.
- If they hesitate, aim to have a proposal in place well before the notice deadline of **2027-08-01** [5] so the cross-sell can ride the renewal rather than wait a year. [4]

## Data gaps & confidence
**Overall confidence: Medium** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Medium | short history |
| Contract | High | no issues found |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | Unknown | no meeting notes on record |
| White space | High | no issues found |

- **warn** · short history: LIVE_DATA: only 2 months of usage; year-on-year trend not available 
- **info** · no notes: no meeting notes on record; relationship context unknown 

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `product:WIDGETS` |  | Product: Match Visualisation Widgets |  |
| 2 | `product:STATS_ARCHIVE` |  | Product: Historical Stats Archive |  |
| 3 | `client:C004` |  | Client record |  |
| 4 | `contracts:K-0006` |  | new contract, status active, 2026-09-01 to 2027-08-31, auto-renew Y, signed 2026-08-09 |  |
| 5 | `calc:contract.notice_deadline` | 2027-08-01 | Notice deadline (end date minus notice period) | contracts:K-0006 |
| 6 | `calc:contract.days_to_notice_deadline` | 273 days | Days until notice deadline | contracts:K-0006 |
| 7 | `calc:contract.products_held_count` | 1 | Products on the contract in force | contracts:K-0006, line:L-00019 |
| 8 | `calc:usage.LIVE_DATA.latest_units` | 800 API calls (thousands) | LIVE_DATA: units used in latest month | usage:U-00266 |
| 9 | `line:L-00019` |  | Contract line |  |
| 10 | `calc:usage.LIVE_DATA.months_over_included_12m` | 0 | LIVE_DATA: months above included volume (last 12 months) | usage:U-00265, usage:U-00266 |
| 11 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €0 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C004 |
| 12 | `calc:usage.LIVE_DATA.months_of_data` | 2 | LIVE_DATA: months of usage data | usage:U-00265, usage:U-00266 |
| 13 | `calc:usage.LIVE_DATA.yoy_pct` | unknown | LIVE_DATA: change vs same months last year | usage:U-00265, usage:U-00266 |
| 14 | `calc:usage.LIVE_DATA.vs_prev_pct` | unknown | LIVE_DATA: change vs previous 3 months (seasonal, use with care) | usage:U-00265, usage:U-00266 |
| 15 | `calc:whitespace.WIDGETS.peer_share_pct` | +100.0% | WIDGETS: share of other Fantasy & Gaming clients holding it | product:WIDGETS, client:C006, client:C019 |
| 16 | `calc:whitespace.STATS_ARCHIVE.peer_share_pct` | +100.0% | STATS_ARCHIVE: share of other Fantasy & Gaming clients holding it | product:STATS_ARCHIVE, client:C006, client:C019 |
| 17 | `product:ODDS_LIVE` |  | Product: In-play Odds Feed |  |
| 18 | `calc:opp.open_count` | 0 | Open opportunities | client:C004 |
| 19 | `opp:O-0004` |  | new_business opportunity LIVE_DATA stage Closed Won, expected close 2026-08-20: Signed |  |
| 20 | `calc:support.open_count` | 0 | Tickets currently open | client:C004 |
| 21 | `calc:support.tickets_12m` | 0 | Tickets opened in the last 12 months | client:C004 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
