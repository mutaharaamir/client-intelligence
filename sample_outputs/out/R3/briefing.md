# Brenmoor Football League — meeting prep briefing
*As of 2026-11-01 · client C003 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 19 statements checked, 18 passed, 1 removed, 5 flagged · data confidence: High (details in verification.md)*

> **Rep's question:** I am meeting the client soon. What do I need to know?  
> **Rep's context:** Lunch with their commercial director to close the renewal.

## Headline
- Verdict: renewal is time-critical and the client's own words on streaming don't match the data. Contract ends in **60 days** [1] with no auto-renew, the notice deadline passed **30 days** [2] ago, and the renewal opportunity is still at Proposal. [3]
- Notes from the last meeting say STREAM usage is "up massively"; the data says the opposite — STREAM usage is **-22.6%** [4] versus the same months last year. Expect that to come up, and don't repeat the note's framing. [5]
- The renewal ask is **+10.0%** [6] over current ARR (**€258,500** [7] vs **€235,000** [3]). The commercial director will push on price; the notes say it is "basically agreed" pending their board. [5]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [8] |
| Country / owner | NL · Tomas Ferreira [8] |
| Customer since | 2020-08-01 [8] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [3] |
| Current ARR | €235,000 [3] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (**passed** 30 days ago) [3][9][2] |
| Products on contract | 4 [10] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [7][6] |

## Where things stand
- Contract K-0005 ends **2026-12-31** [3]; days to end are **60 days** [1]. It does not auto-renew and the notice deadline was **2026-10-02** [9], which passed **30 days** [2] ago.
- One open opportunity: the renewal at **Proposal** [7], proposed at **€258,500** [7] (**+10.0%** [6]), expected close **2026-12-15** [7] — **44 days** [11] out. Next step per CRM: awaiting client board approval.
- Nothing is drafted or pending signature — **0** [12] contracts not signed — so the renewal paperwork still has to move after the board decision. [3] ⚠

## Usage and support
- STREAM is the outlier: **-22.6%** [4] year on year, at **72%** [13] utilisation, and the only line that went over included volume (**1** [14] month in the last year, **€1,045** [15] in overage). That is the ground the price conversation should stand on. ⚠
- The other three products are steady: INTEGRITY **+3.0%** [16] at **87%** [17], STATS_ARCHIVE **+6.2%** [18] at **79%** [19], FAN_INSIGHTS **+8.0%** [20] at **72%** [21]. No overage on any of them. ⚠
- Support is quiet: **1** [22] ticket in the last **90 days** [23], **0** [24] open, no P1s in the last year. Average CSAT over the last year is **4.14** [25] on **7** [26] responses. ⚠
- The recent tickets that could surface: a STATS_ARCHIVE feed outage and STREAM mobile buffering on second-division matches, both closed with CSAT **4** [27] where given. [28][29]

## What they told us
- The latest note is **44 days** [30] old. It records the commercial director saying streaming usage is "up massively" since moving second-division matches onto our streams — the usage data contradicts this. It also records renewal "basically agreed" around the proposed uplift, pending board approval. [5]
- The older note (**2026-09-18** [5] vs the April one) is marked dated; it covers integrity alert volumes and two escalations to the league disciplinary panel. Treat it as background, not current commitments. [31] ⚠
- Commitment outstanding from the last meeting: Tomas to send renewal paperwork. That has not resulted in a drafted contract yet. [5][3]

## Check before you go
- A meeting note says "streaming usage is "up massively" since they moved all second-division matches onto our streams this season", but the data shows **-22.6%** [4]. Check which is right before relying on it. [5]

## Recommended next steps
- At lunch, lead with the cliff: contract ends **2026-12-31** [3] and notice lapsed **30 days** [2] ago. Get a verbal commitment to board timing so the renewal can close before **2026-12-15** [7].
- Be ready to defend the **+10.0%** [6] uplift: cite INTEGRITY, STATS_ARCHIVE and FAN_INSIGHTS growth and the STREAM overage, and flag the contract lines by annual fee if asked for a breakdown.
- Ask the commercial director directly whether the "up massively" comment referred to something other than our STREAM hours, and correct the note after the meeting if not. [5]
- Send the renewal paperwork as promised in the September note, and push the opportunity out of Proposal once board approval is confirmed. [5][7]

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_to_end` | 60 days | Days until contract end | contracts:K-0005 |
| 2 | `calc:contract.days_since_notice_deadline` | 30 days | Days since the notice deadline passed | contracts:K-0005 |
| 3 | `contracts:K-0005` |  | renewal contract, status active, 2024-01-01 to 2026-12-31, auto-renew N, signed 2023-11-27 |  |
| 4 | `calc:usage.STREAM.yoy_pct` | -22.6% | STREAM: change vs same months last year | usage:U-00256, usage:U-00260, usage:U-00264 +3 more |
| 5 | `note:N-006` |  | Meeting note: Relationship lunch (2026-09-18) |  |
| 6 | `calc:contract.renewal_opp.vs_current_arr_pct` | +10.0% | Proposed renewal ARR vs current ARR | opp:O-0003, contracts:K-0005 |
| 7 | `opp:O-0003` |  | renewal opportunity stage Proposal, expected close 2026-12-15: Awaiting client board approval |  |
| 8 | `client:C003` |  | Client record |  |
| 9 | `calc:contract.notice_deadline` | 2026-10-02 | Notice deadline (end date minus notice period) | contracts:K-0005 |
| 10 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0005, line:L-00015, line:L-00016 +2 more |
| 11 | `calc:opp.O-0003.days_to_expected_close` | 44 days | Days until expected close | opp:O-0003 |
| 12 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0005 |
| 13 | `calc:usage.STREAM.utilisation_recent` | 72% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 14 | `calc:usage.STREAM.months_over_included_12m` | 1 | STREAM: months above included volume (last 12 months) | usage:U-00220, usage:U-00224, usage:U-00228 +9 more |
| 15 | `calc:usage.STREAM.est_overage_eur_12m` | €1,045 | STREAM: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00224 |
| 16 | `calc:usage.INTEGRITY.yoy_pct` | +3.0% | INTEGRITY: change vs same months last year | usage:U-00254, usage:U-00258, usage:U-00262 +3 more |
| 17 | `calc:usage.INTEGRITY.utilisation_recent` | 87% | INTEGRITY: used / included volume, 2026-08 to 2026-10 | usage:U-00254, usage:U-00258, usage:U-00262 |
| 18 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +6.2% | STATS_ARCHIVE: change vs same months last year | usage:U-00255, usage:U-00259, usage:U-00263 +3 more |
| 19 | `calc:usage.STATS_ARCHIVE.utilisation_recent` | 79% | STATS_ARCHIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00255, usage:U-00259, usage:U-00263 |
| 20 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +8.0% | FAN_INSIGHTS: change vs same months last year | usage:U-00253, usage:U-00257, usage:U-00261 +3 more |
| 21 | `calc:usage.FAN_INSIGHTS.utilisation_recent` | 72% | FAN_INSIGHTS: used / included volume, 2026-08 to 2026-10 | usage:U-00253, usage:U-00257, usage:U-00261 |
| 22 | `calc:support.tickets_recent` | 1 | Tickets opened in the last 90 days | ticket:T-0258 |
| 23 | `calc:support.window_days` | 90 days | Support comparison window (days) | client:C003 |
| 24 | `calc:support.open_count` | 0 | Tickets currently open | client:C003 |
| 25 | `calc:support.csat_avg_12m` | 4.14 | Average CSAT (1-5), last 12 months | ticket:T-0142, ticket:T-0191, ticket:T-0213 +4 more |
| 26 | `calc:support.csat_n_12m` | 7 | CSAT responses, last 12 months | ticket:T-0142, ticket:T-0191, ticket:T-0213 +4 more |
| 27 | `calc:support.csat_avg_recent` | 4 | Average CSAT (1-5), last 90 days | ticket:T-0258 |
| 28 | `ticket:T-0243` |  | P2 Outage ticket on STATS_ARCHIVE, opened 2026-07-19, closed: Feed unavailable for 20 minutes |  |
| 29 | `ticket:T-0222` |  | P2 Outage ticket on STREAM, opened 2026-05-14, closed: Stream buffering on mobile app for second-division matches |  |
| 30 | `calc:notes.latest_age_days` | 44 days | Days since most recent meeting note | note:N-006 |
| 31 | `note:N-007` |  | Meeting note: Integrity review (2026-04-02) |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
