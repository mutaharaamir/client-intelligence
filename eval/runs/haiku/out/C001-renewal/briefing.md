# Halden Bet — renewal briefing
*As of 2026-11-01 · client C001 · generated with claude_cli (haiku) · verification: 22 statements checked, 22 passed, 0 removed, 1 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- Risk is high. The notice deadline is **2026-12-02** [calc:contract.notice_deadline], **31 days** [calc:contract.days_to_notice_deadline] away, and it falls before the renewal's expected close on **2027-01-15** [opp:O-0001]. Without notice, the current contract rolls over at **€752,000** [contracts:K-0002].
- The proposed **€541,500** [opp:O-0001] (**-28.0%** [calc:contract.renewal_opp.vs_current_arr_pct]) is only partly supported by usage. Hold the pre-match feed and resize the two in-play lines to recent volume, rather than cutting across the board.
- The main risk to closing is support. Tickets are up **+250.0%** [calc:support.tickets_change_pct], there were **4** [calc:support.p1_recent] priority-one tickets in the last window, and average CSAT is **1.25** [calc:support.csat_avg_recent]. Notes also flag a competitor trial. [ticket:T-0284] [note:N-003]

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

## Renewal position
- The current contract runs to **2027-01-31** [contracts:K-0002], **91 days** [calc:contract.days_to_end] away, at **€752,000** [contracts:K-0002] ARR.
- The notice period is **60 days** [contracts:K-0002], so the deadline is **2026-12-02** [calc:contract.notice_deadline]. The contract auto-renews unless notice is given.
- The renewal opportunity is at the **Negotiation** [opp:O-0001] stage for **€541,500** [opp:O-0001], which is **-€210,500** [calc:contract.renewal_opp.vs_current_arr_eur] against current ARR. Expected close is **75 days** [calc:opp.O-0001.days_to_expected_close] away.
- The client has asked for pricing on a reduced in-play scope. [opp:O-0001]
- The last renewal raised ARR by **+8.7%** [calc:contract.arr_change_pct_last_renewal]. A dated quarterly review note says the client accepted that increase 'for now'. [note:N-001]

## Usage vs contract
- Pre-match odds is the healthy line: **85%** [calc:usage.ODDS_PRE.utilisation_recent] used and **-1.2%** [calc:usage.ODDS_PRE.yoy_pct] against last year. Hold it at its **€144,000** [line:L-00006] fee.
- The live data feed is under-used at **59%** [calc:usage.LIVE_DATA.utilisation_recent] of included volume, **-36.3%** [calc:usage.LIVE_DATA.yoy_pct] against last year, with only **€228** [calc:usage.LIVE_DATA.est_overage_eur_12m] of overage over the last year. Its **€192,000** [line:L-00005] fee is a clear downsell candidate.
- In-play odds has fallen the most, at **-40.0%** [calc:usage.ODDS_LIVE.yoy_pct] against last year, and averages **58%** [calc:usage.ODDS_LIVE.utilisation_recent] of included volume. It still went over included volume in **5** [calc:usage.ODDS_LIVE.months_over_included_12m] months over the last year, with **€21,285** [calc:usage.ODDS_LIVE.est_overage_eur_12m] of overage. Size it to cover peaks, not to the full **€240,000** [line:L-00007] fee.
- Live streaming is under-used at **56%** [calc:usage.STREAM.utilisation_recent] and **-9.7%** [calc:usage.STREAM.yoy_pct] against last year, with no overage, so it is also a downsell option. ⚠ *The statement says live streaming has no overage, but the cited facts cover only utilisation and year-on-year change, with no overage figure.*

## Relationship & support
- Tickets rose **+250.0%** [calc:support.tickets_change_pct], from **2** [calc:support.tickets_previous] in the earlier window to **7** [calc:support.tickets_recent] in the last window. Latency is the dominant category with **4** [calc:support.category.latency_recent] tickets.
- Two tickets are open: a priority-one latency issue on the in-play odds feed, and a priority-two data accuracy issue on the live data feed. [ticket:T-0284] [ticket:T-0279]
- Average CSAT is **1.25** [calc:support.csat_avg_recent] across **4** [calc:support.csat_n_recent] responses in the last window, against **2.22** [calc:support.csat_avg_12m] over the last year.
- The latest meeting note says the head of trading is trialling another in-play supplier for two leagues since the summer. Procurement wants a reduced in-play scope, and the note cites budget pressure. The same note says they remain positive about the live feed and pre-match odds. [note:N-003]
- A June service call note records complaints about in-play price delays and a request for a written explanation and service credits. [note:N-002]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Before **2026-12-02** [calc:contract.notice_deadline] (**31 days** [calc:contract.days_to_notice_deadline] away), agree with the client in writing how notice and renewal terms will be handled, so the current **€752,000** [contracts:K-0002] does not roll over by default.
- Get a fix plan or resolution for the open priority-one in-play latency ticket and the priority-two live data accuracy ticket before presenting any reduced scope. [ticket:T-0284] [ticket:T-0279]
- Prepare a counter that holds pre-match odds, resizes live data and in-play odds to recent volume, and settles how in-play peaks are handled, given **€21,285** [calc:usage.ODDS_LIVE.est_overage_eur_12m] of overage over the last year. [opp:O-0001]
- Ask the head of trading directly whether the supplier trial covers only in-play, and what would need to change for them to keep the full in-play scope. [note:N-003]
- Confirm whether the service credits requested in June were settled, and check the SLA credit terms before the renewal call. [note:N-002]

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
22 statements checked, 22 passed, 0 removed, 1 flagged.
- ⚠ Flagged in *Usage vs contract* (not removed): The statement says live streaming has no overage, but the cited facts cover only utilisation and year-on-year change, with no overage figure.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
