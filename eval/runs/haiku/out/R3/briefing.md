# Brenmoor Football League — meeting prep briefing
*As of 2026-11-01 · client C003 · generated with claude_cli (haiku) · verification: 25 statements checked, 23 passed, 2 removed, 5 flagged*

> **Rep's question:** I am meeting the client soon. What do I need to know?  
> **Rep's context:** Lunch with their commercial director to close the renewal.

## Headline
- Timing risk is high. Contract **K-0005** [contracts:K-0005] ends **2026-12-31** [contracts:K-0005] with **60 days** [calc:contract.days_to_end] to go, it does not auto-renew (**no** [contracts:K-0005]), and the notice deadline of **2026-10-02** [calc:contract.notice_deadline] has already passed. An unsigned renewal means the contract lapses at term end.
- Expect pushback on price. The proposed renewal of **€258,500** [opp:O-0003] is **+10.0%** [calc:contract.renewal_opp.vs_current_arr_pct] against current ARR of **€235,000** [contracts:K-0005], while STREAM, the largest line by fee, is down **-22.6%** [calc:usage.STREAM.yoy_pct] year on year.
- Do not assume the lunch closes it. The renewal opportunity is still at **Proposal** [opp:O-0003] stage, with expected close **2026-12-15** [opp:O-0003], and its recorded next step is awaiting client board approval.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [client:C003] |
| Country / owner | NL · Tomas Ferreira [client:C003] |
| Customer since | 2020-08-01 [client:C003] |
| Contract in force | K-0005, 2024-01-01 to 2026-12-31 [contracts:K-0005] |
| Current ARR | €235,000 [contracts:K-0005] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-10-02 (-30 days away) [contracts:K-0005] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 4 [calc:contract.products_held_count] |
| Open renewal opportunity | €258,500 (Proposal), +10.0% vs current ARR [opp:O-0003] [calc:contract.renewal_opp.vs_current_arr_pct] |

## Where things stand
- The current contract is worth **€235,000** [contracts:K-0005] a year, runs from **2024-01-01** [contracts:K-0005] to **2026-12-31** [contracts:K-0005], and covers **4** [calc:contract.products_held_count] products.
- The renewal opportunity is for **€258,500** [opp:O-0003], expected to close **2026-12-15** [opp:O-0003], with the next step recorded as awaiting client board approval.

## Usage and support
- STREAM is the main concern. It used **1,292 streamed hours** [calc:usage.STREAM.recent_units] in the recent window against **1,669 streamed hours** [calc:usage.STREAM.last_year_units] in the same months last year, a change of **-22.6%** [calc:usage.STREAM.yoy_pct], with utilisation at **72%** [calc:usage.STREAM.utilisation_recent].
- Against the window before, STREAM is up **+24.0%** [calc:usage.STREAM.vs_prev_pct], but that comparison is seasonal. The client may point to it, so be ready to explain why the year-on-year figure is the better measure.
- STREAM is the only line that went over its included volume in the last year (**1** [calc:usage.STREAM.months_over_included_12m] month, estimated overage **€1,045** [calc:usage.STREAM.est_overage_eur_12m]), so expect a cost question. ⚠ *The evidence covers only STREAM's overage; it shows nothing about the other lines, so calling STREAM the only line over included volume is unsupported.*
- The other lines are holding up year on year: INTEGRITY **+3.0%** [calc:usage.INTEGRITY.yoy_pct], STATS_ARCHIVE **+6.2%** [calc:usage.STATS_ARCHIVE.yoy_pct], and FAN_INSIGHTS **+8.0%** [calc:usage.FAN_INSIGHTS.yoy_pct].
- Two closed incidents could come up: streaming buffering on second-division matches, which scored lower on satisfaction, and a feed outage on the stats archive. [ticket:T-0222] [ticket:T-0243] ⚠ *The cited ticket records describe the buffering and outage incidents but contain no satisfaction data, so the claim that buffering scored lower on satisfaction is unsupported.*

## What they told us
- The notes say streaming usage is “up massively” since second-division matches moved onto our streams this season. The data does not support this: STREAM is **-22.6%** [calc:usage.STREAM.yoy_pct] year on year. [note:N-006]
- The notes say the renewal is “basically agreed” at around the proposed uplift, pending their board. The opportunity matches that uplift (**+10.0%** [calc:contract.renewal_opp.vs_current_arr_pct]), but board approval is still shown as pending. [note:N-006] [opp:O-0003]
- The notes say the league values integrity alerts. Integrity usage is **+3.0%** [calc:usage.INTEGRITY.yoy_pct] year on year at **87%** [calc:usage.INTEGRITY.utilisation_recent] utilisation, which is steady but does not show growth. [note:N-006] ⚠ *INTEGRITY's +3.0% year-on-year change is positive growth, so saying it does not show growth misstates the cited figure.*
- An older integrity review, marked dated, records two cases escalated to the league disciplinary panel and that the league was happy with the reporting format. Use it as background only. [note:N-007]
- Our commitment from the lunch is for Tomas to send the renewal paperwork. Nothing is drafted yet, with **0** [calc:contract.pending_count] contracts drafted but unsigned. [note:N-006] ⚠ *The cited count is only contracts drafted but not signed (0), which does not establish that nothing has been drafted at all.*

## Check before you go
- The lunch note says streaming is “up massively”, but STREAM is down **-22.6%** [calc:usage.STREAM.yoy_pct] year on year. Ask what the director is measuring before you repeat or agree with it. [note:N-006]
- The note says all second-division matches moved onto our streams this season, but STREAM is down **-22.6%** [calc:usage.STREAM.yoy_pct] year on year. Ask for their second-division streaming figures before accepting this. [note:N-006]
- The note says the renewal is “basically agreed”, yet the opportunity is still at **Proposal** [opp:O-0003] and awaiting board approval. Confirm the board date before treating it as agreed. [note:N-006]

## Recommended next steps
- Confirm the board approval date and whether it falls before the expected close of **2026-12-15** [opp:O-0003], which is ahead of the contract end of **2026-12-31** [contracts:K-0005].
- Get the renewal paperwork moving now. The lunch note assigns it to Tomas, and nothing is drafted yet (**0** [calc:contract.pending_count] pending). [note:N-006] ⚠ *The cited count is only contracts drafted but not signed (0), which does not establish that nothing has been drafted at all.*
- Agree before lunch what you can flex on the uplift of **€23,500** [calc:contract.renewal_opp.vs_current_arr_eur], since the STREAM decline of **-22.6%** [calc:usage.STREAM.yoy_pct] will be the client’s main argument.
- Ask for the streaming figures behind the “up massively” claim, and do not repeat that claim in the meeting. [note:N-006]
- Prepare an answer on the STREAM overage, estimated at **€1,045** [calc:usage.STREAM.est_overage_eur_12m], and on its utilisation of **72%** [calc:usage.STREAM.utilisation_recent], in case cost comes up.

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2020-08-01 but earliest contract on file starts 2024-01-01; earlier contract history not available [client:C003] [contracts:K-0005]

## Verification notes
25 statements checked, 23 passed, 2 removed, 5 flagged.
- Removed from *Where things stand*: "Without a signed renewal the contract simply ends at term end, since there is no auto-renewal and the notice window has closed." — no citation
- Removed from *Usage and support*: "Service is healthy. Tickets are {{support.tickets_change_pct}} on the window before, {{support.open_count}} tickets are open, and average satisfaction over the last year is {{support.csat_avg_12m}}, against {{support.csat_avg_previous}} in the previous 90 days." — number(s) not from a fact: 90
- ⚠ Flagged in *Usage and support* (not removed): The evidence covers only STREAM's overage; it shows nothing about the other lines, so calling STREAM the only line over included volume is unsupported.
- ⚠ Flagged in *Usage and support* (not removed): The cited ticket records describe the buffering and outage incidents but contain no satisfaction data, so the claim that buffering scored lower on satisfaction is unsupported.
- ⚠ Flagged in *What they told us* (not removed): INTEGRITY's +3.0% year-on-year change is positive growth, so saying it does not show growth misstates the cited figure.
- ⚠ Flagged in *What they told us* (not removed): The cited count is only contracts drafted but not signed (0), which does not establish that nothing has been drafted at all.
- ⚠ Flagged in *Recommended next steps* (not removed): The cited count is only contracts drafted but not signed (0), which does not establish that nothing has been drafted at all.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
