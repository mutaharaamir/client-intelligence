# Halden Bet — at risk briefing
*As of 2026-11-01 · client C001 · generated with claude_cli (haiku) · verification: 23 statements checked, 23 passed, 0 removed, 0 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?  
> **Rep's context:** Usage feels down and they have been complaining. How worried should I be?

## Headline
- Risk level: high. The contract auto-renews unless notice is given by **2026-12-02** [calc:contract.notice_deadline], which is **31 days** [calc:contract.days_to_notice_deadline] away, and the renewal is in **Negotiation** [opp:O-0001] at **-28.0%** [calc:contract.renewal_opp.vs_current_arr_pct] against current ARR of **€752,000** [contracts:K-0002].
- Why: the largest-fee products are falling sharply, with in-play odds down **-40.0%** [calc:usage.ODDS_LIVE.yoy_pct] and the live data feed down **-36.3%** [calc:usage.LIVE_DATA.yoy_pct] year on year. Support tickets in the recent window reached **7** [calc:support.tickets_recent], against **2** [calc:support.tickets_previous] in the window before.
- The renewal is not expected to close until **2027-01-15** [opp:O-0001], after the notice deadline, and the client is asking for pricing on a reduced in-play scope. The renewal decision needs to be made before the notice deadline arrives. [note:N-003]

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [client:C001] |
| Country / owner | GB · Maya Lindgren [client:C001] |
| Customer since | 2021-02-01 [client:C001] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [contracts:K-0002] |
| Current ARR | €752,000 [contracts:K-0002] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [contracts:K-0002] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 4 [calc:contract.products_held_count] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [opp:O-0001] [calc:contract.renewal_opp.vs_current_arr_pct] |

## Risk assessment
- Renewal timing is the strongest signal. Notice must be given by **2026-12-02** [calc:contract.notice_deadline] or the contract rolls on, and the expected close of the renewal falls after that date. [contracts:K-0002] [opp:O-0001]
- The proposed renewal is **€541,500** [opp:O-0001]: **-€210,500** [calc:contract.renewal_opp.vs_current_arr_eur] against current ARR, or **-28.0%** [calc:contract.renewal_opp.vs_current_arr_pct].
- Notes say the head of trading is trialling another in-play odds supplier for some leagues, and procurement wants reduced in-play pricing under budget pressure from finance. These are subjective, and the competitor trial cannot be checked against data. [note:N-003]
- Fixed fees now cover volume well above what the client uses. In-play odds is at **58%** [calc:usage.ODDS_LIVE.utilisation_recent] of included volume, after an estimated **€21,285** [calc:usage.ODDS_LIVE.est_overage_eur_12m] in overage over the last year, so value-for-money is likely the driver behind the pricing request.

## Usage trend
- In-play odds is the main concern: down **-40.0%** [calc:usage.ODDS_LIVE.yoy_pct] year on year against a **€240,000** [line:L-00007] annual fee, and down **-8.8%** [calc:usage.ODDS_LIVE.vs_prev_pct] on the window before, though that comparison is seasonal.
- The live data feed is down **-36.3%** [calc:usage.LIVE_DATA.yoy_pct] year on year against a **€192,000** [line:L-00005] annual fee, with utilisation at **59%** [calc:usage.LIVE_DATA.utilisation_recent].
- Pre-match odds is roughly flat at **-1.2%** [calc:usage.ODDS_PRE.yoy_pct] year on year and is the most heavily used product at **85%** [calc:usage.ODDS_PRE.utilisation_recent] of included volume, so it is the strongest part of the account.
- Streaming is modestly down at **-9.7%** [calc:usage.STREAM.yoy_pct] year on year, with utilisation at **56%** [calc:usage.STREAM.utilisation_recent].
- The overage history shows the pricing mismatch: in-play odds was over included volume in **5** [calc:usage.ODDS_LIVE.months_over_included_12m] months over the last year, but utilisation has since fallen to **58%** [calc:usage.ODDS_LIVE.utilisation_recent].

## Support & relationship
- Ticket volume is sharply higher: **7** [calc:support.tickets_recent] tickets in the recent window against **2** [calc:support.tickets_previous] before, a change of **+250.0%** [calc:support.tickets_change_pct]. Latency is the dominant category at **4** [calc:support.category.latency_recent] tickets.
- Severity is the real issue: **4** [calc:support.p1_recent] top-priority tickets in the recent window, against **5** [calc:support.p1_12m] over the last year. These include an in-play feed outage and a repeat of in-play latency above the contractual threshold. [ticket:T-0255] [ticket:T-0269]
- **2** [calc:support.open_count] tickets are still open: a top-priority in-play latency ticket during evening fixtures, and a data accuracy ticket for missing corner and card events on the live feed. [ticket:T-0284] [ticket:T-0279]
- CSAT is very low: **1.25** [calc:support.csat_avg_recent] average across only **4** [calc:support.csat_n_recent] responses in the recent window, and **2.22** [calc:support.csat_avg_12m] across **9** [calc:support.csat_n_12m] responses over the last year. The sample is small, but it matches the complaints.
- Notes say the client complained about in-play price delays, asked for a written explanation and service credits, and grew cooler in tone. The latest note still says they are positive about the live data feed and pre-match odds, which is the main relationship anchor. [note:N-002] [note:N-003]

## Check before you go
- Ask whether they feel usage is down across the board. The data shows a sharp drop in in-play odds (**-40.0%** [calc:usage.ODDS_LIVE.yoy_pct]) and the live data feed (**-36.3%** [calc:usage.LIVE_DATA.yoy_pct]), but pre-match odds is roughly flat (**-1.2%** [calc:usage.ODDS_PRE.yoy_pct]) and streaming is only modestly lower (**-9.7%** [calc:usage.STREAM.yoy_pct]). Confirm which products the complaints concern before framing the call around falling usage.

## Recommended next steps
- Before **2026-12-02** [calc:contract.notice_deadline], confirm internally whether the renewal can be signed in time, given the expected close is **2027-01-15** [opp:O-0001]. Agree a fallback position and who owns the decision. [contracts:K-0002]
- Build a reduced in-play scope option, sized to the in-play volume they actually use (**58%** [calc:usage.ODDS_LIVE.utilisation_recent] of included), that keeps the pre-match odds they value (**85%** [calc:usage.ODDS_PRE.utilisation_recent] utilisation). Send it before the notice deadline, since procurement has asked for exactly this pricing. [note:N-003]
- Before the renewal call, put a dated remediation plan for the open in-play latency ticket and the missing-events ticket in front of the client, referencing the recent outage and latency history. [ticket:T-0284] [ticket:T-0279]
- Confirm whether the incident summary and SLA credit terms requested at the earlier service call were delivered, since the notes list them as open actions. [note:N-002]
- Ask the head of trading directly which leagues are in the competitor trial and whether it covers the in-play scope. This currently rests only on notes. [note:N-003]

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [client:C001] [contracts:K-0001]

## Verification notes
23 statements checked, 23 passed, 0 removed, 0 flagged.
- All statements passed.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
