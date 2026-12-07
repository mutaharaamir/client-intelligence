# Marrowfield Sports Network — meeting prep briefing
*As of 2026-11-01 · client C005 · generated with claude_cli (haiku) · verification: 21 statements checked, 21 passed, 0 removed, 1 flagged*

> **Rep's question:** I am meeting the client soon. What do I need to know?

## Headline
- Renewal risk is low. The notice deadline (**2026-10-01** [calc:contract.notice_deadline]) has passed, the contract (**K-0008** [contracts:K-0008]) auto-renews at its **2026-11-30** [contracts:K-0008] end date at **€363,000** [contracts:K-0008] ARR, and we hold no record of notice being given.
- The main commercial pressure is WIDGETS. It is at **97%** [calc:usage.WIDGETS.utilisation_recent] of included volume and went above it in **2** [calc:usage.WIDGETS.months_over_included_12m] months over the last year, with about **€510** [calc:usage.WIDGETS.est_overage_eur_12m] of estimated overage. Expect capacity questions and go in with an upsell or true-up offer, not a surprise invoice.
- Nothing in the notes is contradicted by the data, but the only meeting note is **165 days** [calc:notes.latest_age_days] old and its claims cannot be checked, so treat them as unverified. [note:N-010]

## Account snapshot
| | |
|---|---|
| Segment / tier | Broadcaster · Core [client:C005] |
| Country / owner | IT · Grace Okafor [client:C005] |
| Customer since | 2019-11-01 [client:C005] |
| Contract in force | K-0008, 2025-12-01 to 2026-11-30 [contracts:K-0008] |
| Current ARR | €363,000 [contracts:K-0008] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-10-01 (-31 days away) [contracts:K-0008] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 4 [calc:contract.products_held_count] |

## Where things stand
- The current contract runs to **2026-11-30** [contracts:K-0008] at **€363,000** [contracts:K-0008] ARR, and ARR moved **+4.3%** [calc:contract.arr_change_pct_last_renewal] at the last renewal.
- The notice deadline was **2026-10-01** [calc:contract.notice_deadline], with a notice period of **60 days** [contracts:K-0008]. It has passed, so the contract renews unless notice was already given outside our records.
- Auto-renewal applies: **yes** [contracts:K-0008]. The contract ends in **29 days** [calc:contract.days_to_end].
- Drafted but unsigned contracts: **0** [calc:contract.pending_count]. Open opportunities: **0** [calc:opp.open_count]. No renewal paperwork or upsell is in flight on file.

## Usage and support
- Core lines are growing. The live data feed is up **+6.8%** [calc:usage.LIVE_DATA.yoy_pct] year on year at **70%** [calc:usage.LIVE_DATA.utilisation_recent] of included volume, and streaming is up **+3.9%** [calc:usage.STREAM.yoy_pct] at **79%** [calc:usage.STREAM.utilisation_recent].
- WIDGETS is up **+5.5%** [calc:usage.WIDGETS.yoy_pct] year on year but sits at **97%** [calc:usage.WIDGETS.utilisation_recent] of included volume, and it is the line most likely to raise questions. Estimated overage over the last year is **€510** [calc:usage.WIDGETS.est_overage_eur_12m] at **€300** [line:L-00026] per unit.
- Stats Archive is the one product falling, down **-5.9%** [calc:usage.STATS_ARCHIVE.yoy_pct] year on year, though it sits at **70%** [calc:usage.STATS_ARCHIVE.utilisation_recent] utilisation. Ask what is behind the drop.
- Usage is unknown, not zero, for **2026-03** [calc:usage.LIVE_DATA.missing_months] across all four products. That lines up with the March usage statement the client could not find. [note:N-010] ⚠ *The cited missing-months fact covers only LIVE_DATA, so the claim that March is unknown across all four products is not supported by that evidence.*
- No tickets are open (**0** [calc:support.open_count]). The highest-priority ticket in the last year was a March live-feed outage, now closed and rated at the top of the scale. Average CSAT is **4.17** [calc:support.csat_avg_12m] across **6** [calc:support.csat_n_12m] responses. [ticket:T-0194]

## What they told us
- The only meeting note is from **2026-05-20** [note:N-010], **165 days** [calc:notes.latest_age_days] ago. Treat everything in it as unverified and possibly out of date.
- Notes say the client could not find their March usage statement in the portal and a support ticket was raised. Grace was to chase it. Confirm it was resolved, since March usage is missing from our data. [note:N-010]
- Notes say WIDGETS is performing well on their website. That fits the usage pressure above, but it cannot be checked against the data. [note:N-010]
- Feature requests raised recently: **1** [calc:support.category.feature_request_recent]. The request itself is not on file, so ask what the client wanted.

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Confirm internally whether any notice was given on the contract, since the deadline (**2026-10-01** [calc:contract.notice_deadline]) has passed and nothing is on file. [contracts:K-0008]
- Prepare a WIDGETS capacity offer before the **2026-11-30** [contracts:K-0008] end date. Show **97%** [calc:usage.WIDGETS.utilisation_recent] utilisation and **€510** [calc:usage.WIDGETS.est_overage_eur_12m] of overage, and price an uplift against the **€300** [line:L-00026] per-unit rate.
- Ask whether the March usage statement was resolved, since March usage is unknown across all products. [note:N-010]
- Ask what is behind the Stats Archive decline of **-5.9%** [calc:usage.STATS_ARCHIVE.yoy_pct] year on year.
- Raise Fan Engagement Analytics as a growth topic. It scores **4.8** [calc:whitespace.FAN_INSIGHTS.score], is held by **2** [calc:whitespace.FAN_INSIGHTS.peer_count] of **5** [calc:whitespace.FAN_INSIGHTS.segment_peers] other Broadcaster clients, and starts at **€17,500** [product:FAN_INSIGHTS] a year.

## Data gaps & confidence
**Overall confidence: Medium** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Medium | missing month |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |
| White space | High | history truncated |

- **warn** · missing month: LIVE_DATA: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: STATS_ARCHIVE: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: STREAM: no usage rows for 2026-03 (unknown, not zero) 
- **warn** · missing month: WIDGETS: no usage rows for 2026-03 (unknown, not zero) 
- **info** · history truncated: customer since 2019-11-01 but earliest contract on file starts 2023-12-01; earlier contract history not available [client:C005] [contracts:K-0007]

## Verification notes
21 statements checked, 21 passed, 0 removed, 1 flagged.
- ⚠ Flagged in *Usage and support* (not removed): The cited missing-months fact covers only LIVE_DATA, so the claim that March is unknown across all four products is not supported by that evidence.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
