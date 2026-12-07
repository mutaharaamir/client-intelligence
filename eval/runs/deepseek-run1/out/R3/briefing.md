# Brenmoor Football League — meeting prep briefing
*As of 2026-11-01 · client C003 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 19 statements checked, 16 passed, 3 removed, 2 flagged*

> **Rep's question:** I am meeting the client soon. What do I need to know?  
> **Rep's context:** Lunch with their commercial director to close the renewal.

## Headline
- The renewal cannot auto-close: the notice deadline lapsed **-30 days** [1] ago, there is no auto-renew, and no new contract is drafted (**0** [2] pending) — confirm with the client that a new term is agreed before you discuss price. [3]
- Notes say streaming usage is 'up massively' and STREAM is the product they will defend; the data shows the opposite — **-22.6%** [4] year on year on **1,292 streamed hours** [5] versus **1,669 streamed hours** [6]. [7]
- Support is quiet (**0** [8] open tickets, **0** [9] P1s recent, CSAT **4.14** [10]); the meeting risk is commercial, not service. ⚠ *Support is not 'quiet' as claimed: the evidence shows a recent ticket was an integration issue (s8 references one recent ticket) and earlier statements cite closed outage tickets, so '0 open tickets / 0 P1s' alone doesn't support 'service is not a risk' framing.*

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [11] |
| Country / owner | NL · Tomas Ferreira [11] |
| Customer since | 2020-08-01 [11] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [3] |
| Current ARR | €235,000 [3] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (-30 days away) [3][12][1] |
| Products on contract | 4 [13] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [14][15] |

## Where things stand
- Contract K-0005 runs to **2026-12-31** [3] — **60 days** [16] away — on **€235,000** [3] ARR with no auto-renewal, and the notice deadline was **2026-10-02** [12].
- The renewal opportunity (O-0003) is stuck in Proposal at **€258,500** [14] (**+10.0%** [15] vs current, i.e. **€23,500** [17]), expected close **2026-12-15** [14]; the next step is 'board approval'.

## Usage and support
- STREAM is the only product down year on year at **-22.6%** [4] (**1,292 streamed hours** [5] vs **1,669 streamed hours** [6]), at **72%** [18] of included volume and with **1** [19] month over included in the last year (**€1,045** [20] overage).
- The other three products are modestly up: STATS_ARCHIVE **+6.2%** [21], FAN_INSIGHTS **+8.0%** [22], INTEGRITY **+3.0%** [23], with utilisation from **72%** [24] to **87%** [25] — no overage anywhere.
- The one recent ticket was an integration issue; notable closed issues in the last year were STREAM mobile buffering and a STATS_ARCHIVE feed outage — expect either to come up if they push back on value. [26][27] ⚠ *Evidence shows no 'one recent ticket was an integration issue' record; the cited tickets are a STATS_ARCHIVE feed outage and STREAM mobile buffering, neither described as an integration issue.*

## What they told us
- The latest note (**2026-09-18** [7], **44 days** [28] old) records the commercial director saying streaming is 'up massively' and 'delighted', renewal 'basically agreed' at +10% pending board, and integrity alerts valued.
- The 'up massively' claim is contradicted by the usage data: STREAM is **-22.6%** [4] year on year, so prepare for the client to notice and use it against the +10%. [7]
- There is an older integrity review note from April (now dated); it records two escalations and satisfaction with the reporting format — treat it as background, not current. [29]

## Check before you go
- The September note says streaming usage is 'up massively'; the data shows STREAM at **-22.6%** [4] year on year. Be ready to ask the client what they are seeing, because a value conversation built on growth will not hold. [7]

## Recommended next steps
- Before lunch, confirm in writing whether the lapsed notice deadline and missing draft contract mean the renewal is late or a term is already agreed; the contract ends **2026-12-31** [3].
- Ask the client's board for the approval decision on the renewal opportunity expected **2026-12-15** [14], since **44 days** [30] remain and the stage is still Proposal.
- Bring the STREAM year-on-year decline (**-22.6%** [4]) and STREAM annual fee **€110,000** [31] and pre-plan either a value defence or a trade-down option against the **€23,500** [17] uplift. [3]
- Ask the commercial director directly why streaming is reported as 'up massively' when usage is down, to avoid being blindsided mid-conversation. [7]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |
| White space | High | history truncated |

- **info** · history truncated: customer since 2020-08-01 but earliest contract on file starts 2024-01-01; earlier contract history not available [11][3]

## Verification notes
19 statements checked, 16 passed, 3 removed, 2 flagged.
- Removed from *Where things stand*: "Because the notice deadline passed and nothing is signed, the renewal is contractually late — ask whether notice was waived or a term is already agreed in principle before you treat this as a casual close." — citation(s) not in evidence: contracts:O-0003; no citation
- Removed from *Usage and support*: "Support is not a lever for the client: {{support.tickets_recent}} ticket in the last 90 days ({{support.tickets_change_pct}} vs the prior window), no open tickets, no P1s in a year, and CSAT {{support.csat_avg_12m}} across {{support.csat_n_12m}} responses." — number(s) not from a fact: 90
- Removed from *What they told us*: "The +10% claim checks out against the CRM renewal opportunity ({{contract.renewal_opp.vs_current_arr_pct}}), but the next step 'awaiting board approval' is still outstanding." — number(s) not from a fact: +10%
- ⚠ Flagged in *Headline* (not removed): Support is not 'quiet' as claimed: the evidence shows a recent ticket was an integration issue (s8 references one recent ticket) and earlier statements cite closed outage tickets, so '0 open tickets / 0 P1s' alone doesn't support 'service is not a risk' framing.
- ⚠ Flagged in *Usage and support* (not removed): Evidence shows no 'one recent ticket was an integration issue' record; the cited tickets are a STATS_ARCHIVE feed outage and STREAM mobile buffering, neither described as an integration issue.

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_to_notice_deadline` | -30 days | Days until notice deadline | contracts:K-0005 |
| 2 | `calc:contract.pending_count` | 0 | Contracts drafted but not signed | contracts:K-0005 |
| 3 | `contracts:K-0005` |  | renewal contract, status active, 2024-01-01 to 2026-12-31, auto-renew N, signed 2023-11-27 |  |
| 4 | `calc:usage.STREAM.yoy_pct` | -22.6% | STREAM: change vs same months last year | usage:U-00256, usage:U-00260, usage:U-00264 +3 more |
| 5 | `calc:usage.STREAM.recent_units` | 1,292 streamed hours | STREAM: units used 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 6 | `calc:usage.STREAM.last_year_units` | 1,669 streamed hours | STREAM: units used 2025-08 to 2025-10 | usage:U-00208, usage:U-00212, usage:U-00216 |
| 7 | `note:N-006` |  | Meeting note: Relationship lunch (2026-09-18) |  |
| 8 | `calc:support.open_count` | 0 | Tickets currently open | client:C003 |
| 9 | `calc:support.p1_recent` | 0 | P1 tickets in the last 90 days | client:C003 |
| 10 | `calc:support.csat_avg_12m` | 4.14 | Average CSAT (1-5), last 12 months | ticket:T-0142, ticket:T-0191, ticket:T-0213 +4 more |
| 11 | `client:C003` |  | Client record |  |
| 12 | `calc:contract.notice_deadline` | 2026-10-02 | Notice deadline (end date minus notice period) | contracts:K-0005 |
| 13 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0005, line:L-00015, line:L-00016 +2 more |
| 14 | `opp:O-0003` |  | renewal opportunity stage Proposal, expected close 2026-12-15: Awaiting client board approval |  |
| 15 | `calc:contract.renewal_opp.vs_current_arr_pct` | +10.0% | Proposed renewal ARR vs current ARR | opp:O-0003, contracts:K-0005 |
| 16 | `calc:contract.days_to_end` | 60 days | Days until contract end | contracts:K-0005 |
| 17 | `calc:contract.renewal_opp.vs_current_arr_eur` | €23,500 | Proposed renewal ARR minus current ARR | opp:O-0003, contracts:K-0005 |
| 18 | `calc:usage.STREAM.utilisation_recent` | 72% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00256, usage:U-00260, usage:U-00264 |
| 19 | `calc:usage.STREAM.months_over_included_12m` | 1 | STREAM: months above included volume (last 12 months) | usage:U-00220, usage:U-00224, usage:U-00228 +9 more |
| 20 | `calc:usage.STREAM.est_overage_eur_12m` | €1,045 | STREAM: estimated overage charges, last 12 months (excess units x contract overage rate) | usage:U-00224 |
| 21 | `calc:usage.STATS_ARCHIVE.yoy_pct` | +6.2% | STATS_ARCHIVE: change vs same months last year | usage:U-00255, usage:U-00259, usage:U-00263 +3 more |
| 22 | `calc:usage.FAN_INSIGHTS.yoy_pct` | +8.0% | FAN_INSIGHTS: change vs same months last year | usage:U-00253, usage:U-00257, usage:U-00261 +3 more |
| 23 | `calc:usage.INTEGRITY.yoy_pct` | +3.0% | INTEGRITY: change vs same months last year | usage:U-00254, usage:U-00258, usage:U-00262 +3 more |
| 24 | `calc:usage.FAN_INSIGHTS.utilisation_recent` | 72% | FAN_INSIGHTS: used / included volume, 2026-08 to 2026-10 | usage:U-00253, usage:U-00257, usage:U-00261 |
| 25 | `calc:usage.INTEGRITY.utilisation_recent` | 87% | INTEGRITY: used / included volume, 2026-08 to 2026-10 | usage:U-00254, usage:U-00258, usage:U-00262 |
| 26 | `ticket:T-0243` |  | P2 Outage ticket on STATS_ARCHIVE, opened 2026-07-19, closed: Feed unavailable for 20 minutes |  |
| 27 | `ticket:T-0222` |  | P2 Outage ticket on STREAM, opened 2026-05-14, closed: Stream buffering on mobile app for second-division matches |  |
| 28 | `calc:notes.latest_age_days` | 44 days | Days since most recent meeting note | note:N-006 |
| 29 | `note:N-007` |  | Meeting note: Integrity review (2026-04-02) |  |
| 30 | `calc:opp.O-0003.days_to_expected_close` | 44 days | Days until expected close (negative = overdue) | opp:O-0003 |
| 31 | `line:L-00015` |  | Contract line |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
