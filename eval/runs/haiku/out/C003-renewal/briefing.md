# Brenmoor Football League — renewal briefing
*As of 2026-11-01 · client C003 · generated with claude_cli (haiku) · verification: 22 statements checked, 20 passed, 2 removed, 0 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- Risk of lapse is high. The notice deadline **2026-10-02** [calc:contract.notice_deadline] has passed and the contract does not auto-renew, so it ends **2026-12-31** [contracts:K-0005] unless a renewal is signed first.
- Propose the uplift line by line. INTEGRITY and FAN_INSIGHTS have steady growth and high utilisation, so they can carry a price increase. STREAM usage is down **-22.6%** [calc:usage.STREAM.yoy_pct], so its share of the proposed **€258,500** [opp:O-0003] needs restructuring rather than a standard uplift.
- The renewal is described in notes as basically agreed, but it is still awaiting client board approval, so it is not signed. Relationship health is not the blocker; closing on time is. [note:N-006] [opp:O-0003]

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

## Renewal position
- The contract is **K-0005** [contracts:K-0005], with current ARR of **€235,000** [contracts:K-0005], running from **2024-01-01** [contracts:K-0005] to **2026-12-31** [contracts:K-0005]. **60 days** [calc:contract.days_to_end] remain.
- The open renewal is at **Proposal** [opp:O-0003] stage and proposes **€258,500** [opp:O-0003], which is **€23,500** [calc:contract.renewal_opp.vs_current_arr_eur] above current ARR.
- Expected close is **2026-12-15** [opp:O-0003], **44 days** [calc:opp.O-0003.days_to_expected_close] away. That leaves little margin before the end date, and the next step is client board approval.

## Usage vs contract
- Live Streaming is down **-22.6%** [calc:usage.STREAM.yoy_pct] year on year and is **72%** [calc:usage.STREAM.utilisation_recent] utilised. It is the only line with overage, but estimated overage over the last year is just **€1,045** [calc:usage.STREAM.est_overage_eur_12m] against an annual fee of **€110,000** [line:L-00015], so overage alone does not justify an uplift.
- Integrity Monitoring is up **+3.0%** [calc:usage.INTEGRITY.yoy_pct] year on year at **87%** [calc:usage.INTEGRITY.utilisation_recent] utilisation with no overage. This is the clearest case for a modest increase.
- Fan Engagement Analytics is up **+8.0%** [calc:usage.FAN_INSIGHTS.yoy_pct] year on year at **72%** [calc:usage.FAN_INSIGHTS.utilisation_recent] utilisation with no overage. Growth supports holding the line, but not a large uplift.
- Historical Stats Archive is up **+6.2%** [calc:usage.STATS_ARCHIVE.yoy_pct] year on year at **79%** [calc:usage.STATS_ARCHIVE.utilisation_recent] utilisation with no overage, so it can take a modest uplift.

## Relationship & support
- Support volume has fallen, with **1** [calc:support.tickets_recent] ticket in the recent window against **4** [calc:support.tickets_previous] in the window before. Top-priority tickets in the recent window: **0** [calc:support.p1_recent]. Open tickets: **0** [calc:support.open_count].
- Earlier outage and latency problems on STREAM and STATS_ARCHIVE were high-priority, the most recent being a feed outage on STATS_ARCHIVE this summer. They are closed, but they are the main service history to acknowledge. [ticket:T-0146] [ticket:T-0222] [ticket:T-0243]
- CSAT averages **4.14** [calc:support.csat_avg_12m] over the last year across **7** [calc:support.csat_n_12m] responses. The recent average rests on only **1** [calc:support.csat_n_recent] response, so it is not reliable.
- Notes say the commercial director considers streaming a success and the renewal basically agreed. The most recent note is **44 days** [calc:notes.latest_age_days] old. The older integrity review note is dated and says the league is happy with reporting. [note:N-006] [note:N-007]

## Check before you go
- The commercial director said streaming usage is up massively, but STREAM usage is down **-22.6%** [calc:usage.STREAM.yoy_pct] year on year. Ask which measure they meant before you use that point in the call. [note:N-006]
- The note says all second-division matches moved onto our streams this season, yet STREAM usage is down **-22.6%** [calc:usage.STREAM.yoy_pct]. Confirm whether the move happened and whether it shows in the usage data before you rely on it. [note:N-006]

## Recommended next steps
- Push for a signed renewal before the expected close of **2026-12-15** [opp:O-0003]. The end date is **2026-12-31** [contracts:K-0005], so there is little margin if board approval slips.
- Find out what the client board needs and when it meets, since approval is the only open step on the renewal opportunity. [opp:O-0003]
- Before you present the full **€258,500** [opp:O-0003], rework the STREAM line. Usage is down **-22.6%** [calc:usage.STREAM.yoy_pct] and estimated overage is only **€1,045** [calc:usage.STREAM.est_overage_eur_12m], so the uplift there needs a different argument.
- Check the contract history before **2024-01-01** [contracts:K-0005]. The account has been a customer since **2020-08-01** [client:C003], but the earlier history is not on file, so the tenure claim cannot be verified.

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
22 statements checked, 20 passed, 2 removed, 0 flagged.
- Removed from *Recommended next steps*: "Anchor the uplift on INTEGRITY and FAN_INSIGHTS, where usage is growing and utilisation is high, and frame the increase around that growth." — no citation
- Removed from *Renewal position*: "The notice deadline has passed and the contract does not auto-renew, so a signed renewal is the only way to continue beyond the end date." — no citation

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
