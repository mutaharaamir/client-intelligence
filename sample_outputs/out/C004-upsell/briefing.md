# Quillon Esports — upsell briefing
*As of 2026-11-01 · client C004 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 21 passed, 0 removed, 2 flagged · data confidence: Medium (details in verification.md)*

> **Rep's question:** Where can we grow this account (more volume or new products)?

## Headline
- Growth case rests on segment peers only: sell WIDGETS first, then STATS_ARCHIVE — every other Fantasy & Gaming client holds both, and no other product has a peer or demand signal. [1][2]
- No volume expansion to sell into: LIVE_DATA has never gone over included volume and the latest month sits well under the monthly allowance, with no overage revenue. [3][4][5][6]
- Nothing blocks an approach — no open tickets, no P1s, no open opportunities — but there is also no proof of value yet: zero tickets, zero CSAT responses, no notes. [7][8][9][10][11]

## Account snapshot
| | |
|---|---|
| Segment / tier | Fantasy & Gaming · Growth [12] |
| Country / owner | ES · Elif Aydin [12] |
| Customer since | 2026-09-01 [12] |
| Contract in force | K-0006, 2026-09-01 to 2027-08-31 [13] |
| Current ARR | €48,000 [13] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2027-08-01 (273 days away) [13][14][15] |
| Products on contract | 1 [16] |

## Growth signals in usage
- No overage to mine: LIVE_DATA has stayed within included volume for every month on record, and estimated overage revenue is zero. [3][4]
- Latest-month usage is far below the included allowance, so there is no case for a higher volume tier or larger allowance now. [5][6]
- Year-on-year and prior-window trends are not computable — the account has only a couple of months of usage data — so do not present any usage growth story to the client. [17][18][19]
- The current contract is single-product: LIVE_DATA only, at **€48,000** [13] ARR, running to **2027-08-31** [13]. [16]

## New products (white space)
- Lead with WIDGETS: it has the strongest evidence — segment fit, held by every other Fantasy & Gaming peer, and it is often bought alongside the LIVE_DATA they already hold. Indicative entry price **€30,000** [1]. [20][21]
- Second pitch STATS_ARCHIVE: same segment fit and full peer adoption, cheaper entry at **€20,000** [2], but no related-product hook into LIVE_DATA. [22][23]
- Best sequencing is WIDGETS first and STATS_ARCHIVE as the follow-on — pitching both at once stacks roughly **€30,000** [1] plus **€20,000** [2] of new list value onto a client signed only recently. [12]
- Pitch nothing else: ODDS_LIVE, ODDS_PRE, STREAM, FAN_INSIGHTS and INTEGRITY are not typically sold to this segment, no peer holds them, and there are no demand tickets. For ODDS_LIVE the LIVE_DATA prerequisite is met, but that is the only positive signal. [24][25][26][27][28][29][30] ⚠
- No prerequisite gaps for either lead product and no lost opportunities in the last year to overcome. [1][2][31] ⚠

## Pipeline & blockers
- Nothing in the pipeline: no open opportunities, so any expansion has to be created from scratch. The only logged deal, O-0004, is the LIVE_DATA new business already closed won. [10][31]
- No support blockers: no open tickets, no P1 or P2 tickets in the last year, and no tickets about products not held. [7][8][32][33]
- The real blocker is unproven value, not friction: the client has raised no tickets, returned no CSAT responses and there are no meeting notes, so there is no documented win to build the expansion story on. [34][9][11]
- Contract timing is relaxed: notice deadline is **2027-08-01** [14], so there is room to run a usage-and-value conversation before any renewal pressure. [15]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Before pitching anything, agree a short value review with the client to establish what LIVE_DATA is delivering — there are no tickets, CSAT scores or notes to fall back on. [34][9][11]
- Build the WIDGETS pitch around the peer argument: both other Fantasy & Gaming clients hold it and it pairs with LIVE_DATA they already run. [35][21][1]
- Hold STATS_ARCHIVE as the second conversation at roughly **€20,000** [2] entry, and do not lead with it — it has no hook into the current contract.
- Drop any volume or tier upsell from the deck: usage is under the included allowance and overage revenue is zero. [5][6][4]
- Log any expansion interest as a new opportunity — nothing is currently open, so there is no pipeline to convert. [10]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `product:WIDGETS` |  | Product: Match Visualisation Widgets |  |
| 2 | `product:STATS_ARCHIVE` |  | Product: Historical Stats Archive |  |
| 3 | `calc:usage.LIVE_DATA.months_over_included_12m` | 0 | LIVE_DATA: months above included volume (last 12 months) | usage:U-00265, usage:U-00266 |
| 4 | `calc:usage.LIVE_DATA.est_overage_eur_12m` | €0 | LIVE_DATA: estimated overage charges, last 12 months (excess units x contract overage rate) | client:C004 |
| 5 | `calc:usage.LIVE_DATA.latest_units` | 800 API calls (thousands) | LIVE_DATA: units used in latest month | usage:U-00266 |
| 6 | `line:L-00019` |  | Contract line |  |
| 7 | `calc:support.open_count` | 0 | Tickets currently open | client:C004 |
| 8 | `calc:support.p1_12m` | 0 | P1 tickets in the last 12 months | client:C004 |
| 9 | `calc:support.csat_n_12m` | 0 | CSAT responses, last 12 months | client:C004 |
| 10 | `calc:opp.open_count` | 0 | Open opportunities | client:C004 |
| 11 | `calc:notes.count` | 0 | Meeting notes on record | client:C004 |
| 12 | `client:C004` |  | Client record |  |
| 13 | `contracts:K-0006` |  | new contract, status active, 2026-09-01 to 2027-08-31, auto-renew Y, signed 2026-08-09 |  |
| 14 | `calc:contract.notice_deadline` | 2027-08-01 | Notice deadline (end date minus notice period) | contracts:K-0006 |
| 15 | `calc:contract.days_to_notice_deadline` | 273 days | Days until notice deadline | contracts:K-0006 |
| 16 | `calc:contract.products_held_count` | 1 | Products on the contract in force | contracts:K-0006, line:L-00019 |
| 17 | `calc:usage.LIVE_DATA.months_of_data` | 2 | LIVE_DATA: months of usage data | usage:U-00265, usage:U-00266 |
| 18 | `calc:usage.LIVE_DATA.yoy_pct` | unknown | LIVE_DATA: change vs same months last year | usage:U-00265, usage:U-00266 |
| 19 | `calc:usage.LIVE_DATA.vs_prev_pct` | unknown | LIVE_DATA: change vs previous 3 months (seasonal, use with care) | usage:U-00265, usage:U-00266 |
| 20 | `calc:whitespace.WIDGETS.score` | 5 | WIDGETS: white-space fit score (see method) | product:WIDGETS |
| 21 | `calc:whitespace.WIDGETS.peer_share_pct` | +100.0% | WIDGETS: share of other Fantasy & Gaming clients holding it | product:WIDGETS, client:C006, client:C019 |
| 22 | `calc:whitespace.STATS_ARCHIVE.score` | 4 | STATS_ARCHIVE: white-space fit score (see method) | product:STATS_ARCHIVE |
| 23 | `calc:whitespace.STATS_ARCHIVE.peer_share_pct` | +100.0% | STATS_ARCHIVE: share of other Fantasy & Gaming clients holding it | product:STATS_ARCHIVE, client:C006, client:C019 |
| 24 | `product:ODDS_LIVE` |  | Product: In-play Odds Feed |  |
| 25 | `calc:whitespace.ODDS_LIVE.peer_share_pct` | +0.0% | ODDS_LIVE: share of other Fantasy & Gaming clients holding it | product:ODDS_LIVE, client:C006, client:C019 |
| 26 | `product:ODDS_PRE` |  | Product: Pre-match Odds Feed |  |
| 27 | `product:STREAM` |  | Product: Live Streaming |  |
| 28 | `product:FAN_INSIGHTS` |  | Product: Fan Engagement Analytics |  |
| 29 | `product:INTEGRITY` |  | Product: Integrity Monitoring |  |
| 30 | `calc:whitespace.ODDS_LIVE.demand_tickets` | 0 | ODDS_LIVE: support tickets about it from this client | client:C004 |
| 31 | `opp:O-0004` |  | new_business opportunity LIVE_DATA stage Closed Won, expected close 2026-08-20: Signed |  |
| 32 | `calc:support.p2_12m` | 0 | P2 tickets in the last 12 months | client:C004 |
| 33 | `calc:support.tickets_all_time` | 0 | Tickets on record (all time) | client:C004 |
| 34 | `calc:support.tickets_12m` | 0 | Tickets opened in the last 12 months | client:C004 |
| 35 | `calc:whitespace.WIDGETS.peer_count` | 2 | WIDGETS: other Fantasy & Gaming clients holding it | product:WIDGETS, client:C006, client:C019 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
