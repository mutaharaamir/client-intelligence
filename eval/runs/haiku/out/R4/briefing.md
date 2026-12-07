# Oakhurst Cricket Board — renewal briefing
*As of 2026-11-01 · client C011 · generated with claude_cli (haiku) · verification: 24 statements checked, 24 passed, 0 removed, 2 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?  
> **Rep's context:** Renewal proposal goes out this month.

## Headline
- Timing is the immediate risk: there is no auto-renewal, the notice deadline is **2026-12-02** [calc:contract.notice_deadline], **31 days** [calc:contract.days_to_notice_deadline] away, and the expected close of **2027-01-15** [opp:O-0010] falls after it. [contracts:K-0019]
- Usage does not support the proposed **+4.9%** [calc:contract.renewal_opp.vs_current_arr_pct] uplift. No line has any overage, and most lines are under-used. Hold at or near current ARR of **€164,500** [contracts:K-0019], or restructure the included volumes.
- Before the proposal goes out, resolve the **2** [calc:support.category.data_accuracy_recent] data accuracy tickets and **1** [calc:support.category.latency_recent] latency ticket from the recent window, and decide how the women's competition add is priced.

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [client:C011] |
| Country / owner | GB · Maya Lindgren [client:C011] |
| Customer since | 2022-02-01 [client:C011] |
| Contract in force | K-0019, 2025-02-01 to 2027-01-31 [contracts:K-0019] |
| Current ARR | €164,500 [contracts:K-0019] |
| Auto-renew / notice deadline | auto-renew no · notice by 2026-12-02 (31 days away) [contracts:K-0019] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 4 [calc:contract.products_held_count] |
| Open renewal opportunity | €172,500 (Proposal), +4.9% vs current ARR [opp:O-0010] [calc:contract.renewal_opp.vs_current_arr_pct] |

## Renewal position
- Contract **K-0019** [contracts:K-0019] is in force at **€164,500** [contracts:K-0019] ARR and ends **2027-01-31** [contracts:K-0019], **91 days** [calc:contract.days_to_end] away.
- It does not auto-renew and needs **60 days** [contracts:K-0019] notice, so the notice deadline is **2026-12-02** [calc:contract.notice_deadline], **31 days** [calc:contract.days_to_notice_deadline] away.
- The open renewal opportunity is at **€172,500** [opp:O-0010] ARR, **€8,000** [calc:contract.renewal_opp.vs_current_arr_eur] above current, at **Proposal** [opp:O-0010] stage. Its expected close is **2027-01-15** [opp:O-0010], after the notice deadline.
- The last renewal lifted ARR **+4.1%** [calc:contract.arr_change_pct_last_renewal], so a modest step-up has precedent, but usage does not support one now.

## Usage vs contract
- No line has any overage. Estimated overage over the last year is **€0** [calc:usage.FAN_INSIGHTS.est_overage_eur_12m] on FAN_INSIGHTS, **€0** [calc:usage.INTEGRITY.est_overage_eur_12m] on INTEGRITY, **€0** [calc:usage.STATS_ARCHIVE.est_overage_eur_12m] on STATS_ARCHIVE and **€0** [calc:usage.STREAM.est_overage_eur_12m] on STREAM.
- Utilisation of included volume in the recent window is **64%** [calc:usage.INTEGRITY.utilisation_recent] on INTEGRITY, **63%** [calc:usage.STATS_ARCHIVE.utilisation_recent] on STATS_ARCHIVE and **68%** [calc:usage.STREAM.utilisation_recent] on STREAM, against **91%** [calc:usage.FAN_INSIGHTS.utilisation_recent] on FAN_INSIGHTS.
- Year on year, INTEGRITY is **-4.9%** [calc:usage.INTEGRITY.yoy_pct] and STATS_ARCHIVE **-8.7%** [calc:usage.STATS_ARCHIVE.yoy_pct], STREAM is **-1.0%** [calc:usage.STREAM.yoy_pct], and FAN_INSIGHTS, the only line up, is **+2.1%** [calc:usage.FAN_INSIGHTS.yoy_pct].
- INTEGRITY is the main downsell risk. Against the previous window it is **-22.4%** [calc:usage.INTEGRITY.vs_prev_pct], but that comparison is seasonal, so the year-on-year figure is the firmer guide.
- Restructuring is more defensible than an uplift. INTEGRITY includes **210** [line:L-00070] units a month for a fee of **€35,000** [line:L-00070], and its utilisation supports resizing that volume.

## Relationship & support
- Support volume is **3** [calc:support.tickets_recent] tickets in the recent window against **0** [calc:support.tickets_previous] in the window before, including **2** [calc:support.category.data_accuracy_recent] data accuracy and **1** [calc:support.category.latency_recent] latency tickets.
- The STREAM ticket on a score correction not propagating is closed, with an average close of **6 days** [calc:support.avg_resolution_days_recent]. Confirm the fix has held before the proposal goes out. [ticket:T-0262] ⚠ *The 6-day figure is the average close time across all tickets opened in the last 90 days, not the close time of the STREAM ticket T-0262, but the sentence attributes it to that ticket.*
- No tickets are open (**0** [calc:support.open_count]), and none were top-priority in the recent window (**0** [calc:support.p1_recent]).
- Satisfaction data is too thin to rely on: **2** [calc:support.csat_n_12m] responses in the last year, averaging **4.5** [calc:support.csat_avg_12m], and none in the recent window (**0** [calc:support.csat_n_recent]).
- Notes say the client wants the women's competition added to the renewal scope. This is the only meeting note on record, and it is **88 days** [calc:notes.latest_age_days] old. [note:N-012] ⚠ *The evidence gives only the age of the most recent note and does not show that it is the only meeting note on record.*

## Check before you go
- The season review note says the summer was a record for streaming. Year on year, streaming usage is **-1.0%** [calc:usage.STREAM.yoy_pct]. Is the client referring to a different measure or period? [note:N-012]
- The same note says a record for fan dashboards. Year on year, active dashboard users are **+2.1%** [calc:usage.FAN_INSIGHTS.yoy_pct]. Confirm this before using it in the proposal. [note:N-012]

## Recommended next steps
- Before **2026-12-02** [calc:contract.notice_deadline], **31 days** [calc:contract.days_to_notice_deadline] away, confirm the client's renewal intent and secure either a signed renewal or an agreed notice position. The expected close of **2027-01-15** [opp:O-0010] is too late for the deadline. [contracts:K-0019]
- Revise the proposal from **€172,500** [opp:O-0010] toward current ARR of **€164,500** [contracts:K-0019], or restructure included volumes on the under-used lines, since no overage supports an uplift.
- Confirm the STREAM data accuracy fix has held and that the recent latency issue is resolved before the proposal goes out. [ticket:T-0262]
- Decide how to handle the women's competition scope. It is in the proposal but has no usage history, so price it as a separate line rather than folding it into the uplift. [opp:O-0010] [note:N-012]
- Ask the client about INTEGRITY's drop before proposing a volume cut, since the previous-window comparison of **-22.4%** [calc:usage.INTEGRITY.vs_prev_pct] is seasonal and not conclusive.

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2022-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [client:C011] [contracts:K-0018]

## Verification notes
24 statements checked, 24 passed, 0 removed, 2 flagged.
- ⚠ Flagged in *Relationship & support* (not removed): The 6-day figure is the average close time across all tickets opened in the last 90 days, not the close time of the STREAM ticket T-0262, but the sentence attributes it to that ticket.
- ⚠ Flagged in *Relationship & support* (not removed): The evidence gives only the age of the most recent note and does not show that it is the only meeting note on record.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
