# Brenmoor Football League — meeting prep briefing
*As of 2026-11-01 · client C003 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 23 statements checked, 19 passed, 4 removed, 3 flagged (details in verification.md)*

> **Rep's question:** I am meeting the client soon. What do I need to know?  
> **Rep's context:** Lunch with their commercial director to close the renewal.

## Headline
- Renewal is the whole meeting and it is on a hard clock: the contract ends in **60 days** [1], the notice deadline passed **30 days** [2] ago, and there is no auto-renew, so confirm today whether their board is signing. [3]
- The opportunity is still at Proposal, expected to close on **2026-12-15** [4] — only **44 days** [5] from today, with no buffer before expiry.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [6] |
| Country / owner | NL · Tomas Ferreira [6] |
| Customer since | 2020-08-01 [6] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [3] |
| Current ARR | €235,000 [3] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (**passed** 30 days ago) [3][7][2] |
| Products on contract | 4 [8] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [4][9] |

## Where things stand
- Contract K-0005 runs to **2026-12-31** [3] at **€235,000** [3] ARR, does not auto-renew, and carries a **90 days** [3] notice period that lapsed on **2026-10-02** [7].
- The single open opportunity is the renewal: **€258,500** [4] proposed ARR, stage Proposal, next step recorded as "Awaiting client board approval".
- That proposal is **+10.0%** [9] on current ARR (**€23,500** [10]), so the price discussion is real, not a formality. ⚠ *The €23,500 is the absolute uplift, not current ARR; the sentence calls it current ARR.*

## Usage and support
- STREAM is the problem line: **1,292 streamed hours** [11] streamed hours in the recent window versus **1,669 streamed hours** [12] in the same months last year, **-22.6%** [13].
- STREAM is still the biggest line in the deal at **€110,000** [14] a year with **600** [14] hours included, and utilisation sits at **72%** [15] — so the client can argue they are paying for headroom they no longer use.
- Everything else is flat to modestly up: STATS_ARCHIVE **+6.2%** [16], FAN_INSIGHTS **+8.0%** [17], INTEGRITY **+3.0%** [18], all within included volume and generating no meaningful overage.

## What they told us
- Same note says the renewal is "basically agreed" at around +10% pending their board; that matches the CRM figure of **+10.0%** [9], but nothing has been signed and the note is **44 days** [19] old. [20][4] ⚠ *The note says the client said streaming usage is 'up massively,' but the cited data shows STREAM down -22.6%, so framing the note as matching/consistent is unsupported.*
- The stated action in that note was for you to send renewal paperwork — check it actually went out before the meeting, because no drafted contract exists on file. [20]
- The earlier integrity note (N-007) is old and its claims about escalation and satisfaction are not checkable against our data; don't cite it as current evidence. [21]

## Check before you go
- The note says streaming usage is "up massively" — data shows STREAM **-22.6%** [13] year on year. Be ready for the client to repeat this; do you correct them or ask what they are seeing? [20]
- The note says the renewal is "basically agreed" at +10%, and the CRM agrees on price (**+10.0%** [9]), but the opportunity is still at Proposal with close on **2026-12-15** [4] — confirm "agreed" means board-approved, not verbally comfortable. [20]

## Recommended next steps
- Open by asking directly whether their board has signed or scheduled signature before **2026-12-31** [3], given the notice deadline passed on **2026-10-02** [7] and no auto-renew applies.
- Bring the STREAM numbers as a conversation, not a defence: **1,292 streamed hours** [11] hours this window against **1,669 streamed hours** [12] a year ago, and ask what changed with the second-division scheduling.
- Confirm the renewal paperwork from the last meeting's action actually reached them, and agree a firm close date inside **2026-12-15** [4] rather than leaving it to the board. [20]
- Decide your fallback on the **€23,500** [10] uplift before the lunch: either hold price and justify it on non-STREAM growth, or trade the streaming line for term or commitment. [4]
- After the meeting, update the opportunity stage and log the board's actual position — the current note is **44 days** [19] old and carries claims we cannot verify. [4][20]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2020-08-01 but earliest contract on file starts 2024-01-01; earlier contract history not available [6][3]

## Appendix: also worth a look
- STREAM generated **€1,045** [22] of estimated overage over the last year from a single month above included volume — minor money, but useful if they argue the streaming line is overpriced. ⚠ *The cited fact is estimated overage over the last 12 months, not from a single month above included volume.*

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_to_end` | 60 days | Days until contract end | contracts:K-0005 |
| 2 | `calc:contract.days_since_notice_deadline` | 30 days | Days since the notice deadline passed | contracts:K-0005 |
| 3 | `contracts:K-0005` |  | renewal contract, status active, 2024-01-01 to 2026-12-31, auto-renew N, signed 2023-11-27 |  |
| 4 | `opp:O-0003` |  | renewal opportunity stage Proposal, expected close 2026-12-15: Awaiting client board approval |  |
| 5 | `calc:opp.O-0003.days_to_expected_close` | 44 days | Days until expected close | opp:O-0003 |
| 6 | `client:C003` |  | Client record |  |
| 7 | `calc:contract.notice_deadline` | 2026-10-02 | Notice deadline (end date minus notice period) | contracts:K-0005 |
| 8 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0005, line:L-00015, line:L-00016 +2 more |
| 9 | `calc:contract.renewal_opp.vs_current_arr_pct` | +10.0% | Proposed renewal ARR vs current ARR | opp:O-0003, contracts:K-0005 |
| 10 | `calc:contract.renewal_opp.vs_current_arr_eur` | €23,500 | Proposed renewal ARR minus current ARR | opp:O-0003, contracts:K-0005 |
| 11 | `calc:usage.STREAM.recent_units` | 1,292 streamed hours | STREAM: units used 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 12 | `calc:usage.STREAM.last_year_units` | 1,669 streamed hours | STREAM: units used 2025-08 to 2025-10 | usage:U-00208, usage:U-00212, usage:U-00216 |
| 13 | `calc:usage.STREAM.yoy_pct` | -22.6% | STREAM: change vs same months last year | usage:U-00256, usage:U-00260, usage:U-00264 +3 more |
| 14 | `line:L-00015` |  | Contract line |  |
| 15 | `calc:usage.STREAM.utilisation_recent` | 72% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 16 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +6.2% | STATS_ARCHIVE: change vs same months last year | usage:U-00255, usage:U-00259, usage:U-00263 +3 more |
| 17 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +8.0% | FAN_INSIGHTS: change vs same months last year | usage:U-00253, usage:U-00257, usage:U-00261 +3 more |
| 18 | `calc:usage.INTEGRITY.yoy_pct` | +3.0% | INTEGRITY: change vs same months last year | usage:U-00254, usage:U-00258, usage:U-00262 +3 more |
| 19 | `calc:notes.latest_age_days` | 44 days | Days since most recent meeting note | note:N-006 |
| 20 | `note:N-006` |  | Meeting note: Relationship lunch (2026-09-18) |  |
| 21 | `note:N-007` |  | Meeting note: Integrity review (2026-04-02) |  |
| 22 | `calc:usage.STREAM.est_overage_eur_12m` | €1,045 | STREAM: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00224 |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
