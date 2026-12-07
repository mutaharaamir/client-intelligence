# Halden Bet — at risk briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 24 statements checked, 23 passed, 1 removed, 0 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?  
> **Rep's context:** Usage feels down and they have been complaining. How worried should I be?

## Headline
- The hard deadline is the notice date: auto-renew with a notice period leaves **31 days** [1] to decide, so any retention move has to land before **2026-12-02** [2].
- Notes say they are trialling a competing in-play odds supplier for two leagues and want reduced in-play scope — treat as intent, not fact, but it lines up with the usage and support data. [3]

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [4] |
| Country / owner | GB · Maya Lindgren [4] |
| Customer since | 2021-02-01 [4] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [5] |
| Current ARR | €752,000 [5] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [5][2][1] |
| Products on contract | 4 [6] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [7][8] |

## Risk assessment
- Usage decline is the deepest signal: LIVE_DATA is **-36.3%** [9] and ODDS_LIVE is **-40.0%** [10] versus the same months last year, while pre-match is flat at **-1.2%** [11]. The fall is concentrated exactly where they consume live data.
- Support is the strongest hard evidence: tickets up **+250.0%** [12] versus the prior window, with **4** [13] P1s in the recent window and **4** [14] latency tickets out of **7** [15].
- The renewal opportunity in Negotiation proposes **€541,500** [7], which is **-28.0%** [8] versus current ARR — a cut of **-€210,500** [16].
- The contract auto-renews and the notice deadline is **31 days** [1] away, so this is a live decision point regardless of whether they intend to churn. [5]
- Notes say procurement wants pricing for reduced in-play scope and their finance team is applying budget pressure; that is a stated intent, not something the usage data can confirm. [3]

## Usage trend
- ODDS_LIVE is the worst mover: **-40.0%** [10] year on year, from **5,549 markets priced (thousands)** [17] to **3,331 markets priced (thousands)** [18] in the recent window.
- LIVE_DATA is close behind at **-36.3%** [9] year on year, from **22,394 API calls (thousands)** [19] to **14,267 API calls (thousands)** [20].
- Pre-match is holding at **-1.2%** [11] with utilisation at **85%** [21], so the decline is specific to live consumption, not a general pullback.
- STREAM is down **-9.7%** [22] year on year but at **56%** [23] utilisation — a softer signal than the live products.
- This is not an overage story: LIVE_DATA utilisation is **59%** [24] and ODDS_LIVE is **58%** [25], well below included volume.

## Support & relationship
- Ticket volume nearly tripled: **7** [15] in the recent window against **2** [26] in the window before, a change of **+250.0%** [12].
- Recent satisfaction has collapsed: average CSAT is **1.25** [27] over the recent window, against **2.22** [28] over the last year.
- Two tickets are still open: a P1 in-play latency spike and a P2 missing-events issue on the live feed — both on the products they are cutting back on. [29][30]
- The complaints in the notes are concrete: the June service call records in-play price delays, manual market suspensions and a request for service credits; tone described as cooler. [31]
- The latest note has the head of trading trialling a competing in-play odds supplier since the summer, while saying they remain positive on the live data feed and pre-match odds. [3]

## Check before you go
- You said usage feels down — that is only partly right: live is down hard (**-36.3%** [9] and **-40.0%** [10]) but pre-match is essentially flat at **-1.2%** [11] and streaming is **-9.7%** [22]. Be precise with them about which products are the problem. [32]

## Recommended next steps
- Before **2026-12-02** [2], agree with the client in writing what happens at notice: confirm whether they intend to serve notice or want to negotiate, and get it on record internally so the auto-renewal does not decide for you. [5]
- Close out the open P1 in-play latency ticket and the P2 missing-events ticket before the renewal conversation — put a written root-cause and remediation summary in front of the head of trading. [29][30]
- Prepare a reduced in-play scope option alongside the full renewal, matching the procurement ask, with clear pricing so finance can compare; do not let **€541,500** [7] be the only option on the table. [3]
- Review the service-credit ask from the June call and bring a concrete credit or SLA commitment to the renewal discussion rather than leaving it unanswered. [31]
- Build the value case around pre-match (steady at **-1.2%** [11], **85%** [21] utilisation) and the live data feed they say they still like, rather than defending in-play odds head-on. [3]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [4][33]

## Verification notes
24 statements checked, 23 passed, 1 removed, 0 flagged.
- Removed from *Headline*: "Risk level: HIGH. Live usage is down sharply year on year in both live products, support has deteriorated badly with P1 latency tickets and CSAT near the bottom of the scale, and the renewal proposal cuts ARR by more than a quarter." — no citation

## Sources
*`calc:` sources are values computed by a tool; their input rows are listed here and in full in evidence.json → facts. Other sources are rows in the starter data.*

| # | Source | Value | What it is | Input rows |
|---|---|---|---|---|
| 1 | `calc:contract.days_to_notice_deadline` | 31 days | Days until notice deadline | contracts:K-0002 |
| 2 | `calc:contract.notice_deadline` | 2026-12-02 | Notice deadline (end date minus notice period) | contracts:K-0002 |
| 3 | `note:N-003` |  | Meeting note: Renewal pre-discussion (2026-10-07) |  |
| 4 | `client:C001` |  | Client record |  |
| 5 | `contracts:K-0002` |  | renewal contract, status active, 2025-02-01 to 2027-01-31, auto-renew Y, signed 2025-01-07 |  |
| 6 | `calc:contract.products_held_count` | 4 | Products on the contract in force | contracts:K-0002, line:L-00005, line:L-00006 +2 more |
| 7 | `opp:O-0001` |  | renewal opportunity stage Negotiation, expected close 2027-01-15: Client asked for pricing on reduced in-play scope |  |
| 8 | `calc:contract.renewal_opp.vs_current_arr_pct` | -28.0% | Proposed renewal ARR vs current ARR | opp:O-0001, contracts:K-0002 |
| 9 | `calc:usage.LIVE_DATA.yoy_pct` | -36.3% | LIVE_DATA: change vs same months last year | usage:U-00085, usage:U-00089, usage:U-00093 +3 more |
| 10 | `calc:usage.ODDS_LIVE.yoy_pct` | -40.0% | ODDS_LIVE: change vs same months last year | usage:U-00086, usage:U-00090, usage:U-00094 +3 more |
| 11 | `calc:usage.ODDS_PRE.yoy_pct` | -1.2% | ODDS_PRE: change vs same months last year | usage:U-00087, usage:U-00091, usage:U-00095 +3 more |
| 12 | `calc:support.tickets_change_pct` | +250.0% | Change in ticket count, last 90 days vs previous 90 | ticket:T-0249, ticket:T-0255, ticket:T-0259 +6 more |
| 13 | `calc:support.p1_recent` | 4 | P1 tickets in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0269 +1 more |
| 14 | `calc:support.category.latency_recent` | 4 | Latency tickets in the last 90 days | ticket:T-0249, ticket:T-0269, ticket:T-0273 +1 more |
| 15 | `calc:support.tickets_recent` | 7 | Tickets opened in the last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +4 more |
| 16 | `calc:contract.renewal_opp.vs_current_arr_eur` | -€210,500 | Proposed renewal ARR minus current ARR | opp:O-0001, contracts:K-0002 |
| 17 | `calc:usage.ODDS_LIVE.last_year_units` | 5,549 markets priced (thousands) | ODDS_LIVE: units used 2025-08 to 2025-10 | usage:U-00038, usage:U-00042, usage:U-00046 |
| 18 | `calc:usage.ODDS_LIVE.recent_units` | 3,331 markets priced (thousands) | ODDS_LIVE: units used 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 19 | `calc:usage.LIVE_DATA.last_year_units` | 22,394 API calls (thousands) | LIVE_DATA: units used 2025-08 to 2025-10 | usage:U-00037, usage:U-00041, usage:U-00045 |
| 20 | `calc:usage.LIVE_DATA.recent_units` | 14,267 API calls (thousands) | LIVE_DATA: units used 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 21 | `calc:usage.ODDS_PRE.utilisation_recent` | 85% | ODDS_PRE: used / included volume, 2026-08 to 2026-10 | usage:U-00087, usage:U-00091, usage:U-00095 |
| 22 | `calc:usage.STREAM.yoy_pct` | -9.7% | STREAM: change vs same months last year | usage:U-00088, usage:U-00092, usage:U-00096 +3 more |
| 23 | `calc:usage.STREAM.utilisation_recent` | 56% | STREAM: used / included volume, 2026-08 to 2026-10 | usage:U-00088, usage:U-00092, usage:U-00096 |
| 24 | `calc:usage.LIVE_DATA.utilisation_recent` | 59% | LIVE_DATA: used / included volume, 2026-08 to 2026-10 | usage:U-00085, usage:U-00089, usage:U-00093 |
| 25 | `calc:usage.ODDS_LIVE.utilisation_recent` | 58% | ODDS_LIVE: used / included volume, 2026-08 to 2026-10 | usage:U-00086, usage:U-00090, usage:U-00094 |
| 26 | `calc:support.tickets_previous` | 2 | Tickets opened in the 90 days before that | ticket:T-0237, ticket:T-0242 |
| 27 | `calc:support.csat_avg_recent` | 1.25 | Average CSAT (1-5), last 90 days | ticket:T-0249, ticket:T-0255, ticket:T-0259 +1 more |
| 28 | `calc:support.csat_avg_12m` | 2.22 | Average CSAT (1-5), last 12 months | ticket:T-0151, ticket:T-0169, ticket:T-0203 +6 more |
| 29 | `ticket:T-0284` |  | P1 Latency ticket on ODDS_LIVE, opened 2026-10-21, open: In-play latency spike during evening fixtures |  |
| 30 | `ticket:T-0279` |  | P2 Data accuracy ticket on LIVE_DATA, opened 2026-10-12, open: Missing corner and card events in live feed |  |
| 31 | `note:N-002` |  | Meeting note: Service call (2026-06-12) |  |
| 32 | `rep_context` |  | The rep's context in the request |  |
| 33 | `contracts:K-0001` |  | renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew Y, signed 2023-01-12 |  |

---
*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same source always has the same number.*
