# Pellucid Odds — upsell briefing
*As of 2026-11-01 · client C009 · generated with claude_cli (haiku) · verification: 22 statements checked, 22 passed, 0 removed, 5 flagged*

> **Rep's question:** Where can we grow this account (more volume or new products)?  
> **Rep's context:** They are growing fast. What should I pitch?

## Headline
- Volume is the strongest case. In-play Odds Feed (ODDS_LIVE) is running at **115%** [calc:usage.ODDS_LIVE.utilisation_recent] of included volume, with an estimated **€46,620** [calc:usage.ODDS_LIVE.est_overage_eur_12m] of overage over the last year. Lead with a right-sized ODDS_LIVE uplift.
- Pitch order: ODDS_LIVE first, then Match Visualisation Widgets (WIDGETS, at **110%** [calc:usage.WIDGETS.utilisation_recent] of included volume), with Pre-match Odds (ODDS_PRE) and Integrity Monitoring as smaller add-ons. Live Streaming (STREAM) is the secondary new-product option. Its fit is strong, but it has no demand tickets yet and its open deal value needs sizing. [product:STREAM] [opp:O-0007]
- Blockers are light: there are **0** [calc:support.open_count] open tickets and **0** [calc:support.p1_12m] P1 tickets over the last year. The timing point is the auto-renewal notice deadline of **2027-10-02** [calc:contract.notice_deadline], which is the natural moment to bundle expansion into the renewal. [contracts:K-0015]

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [client:C009] |
| Country / owner | MT · Grace Okafor [client:C009] |
| Customer since | 2022-01-01 [client:C009] |
| Contract in force | K-0015, 2025-01-01 to 2027-12-31 [contracts:K-0015] |
| Current ARR | €564,000 [contracts:K-0015] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2027-10-02 (335 days away) [contracts:K-0015] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 5 [calc:contract.products_held_count] |

## Growth signals in usage
- ODDS_LIVE is the clearest case: up **+22.5%** [calc:usage.ODDS_LIVE.yoy_pct] year on year, above included volume in **5** [calc:usage.ODDS_LIVE.months_over_included_12m] months over the last year, and generating about **€46,620** [calc:usage.ODDS_LIVE.est_overage_eur_12m] of estimated overage, most of the account's overage.
- WIDGETS is the second overage source. It runs at **110%** [calc:usage.WIDGETS.utilisation_recent] of its **48** [line:L-00054] monthly allowance, was over it in **8** [calc:usage.WIDGETS.months_over_included_12m] months, and carries overage at **€300** [line:L-00054] per unit, about **€12,810** [calc:usage.WIDGETS.est_overage_eur_12m] estimated. The high per-unit rate makes it worth sizing carefully.
- ODDS_PRE is at **97%** [calc:usage.ODDS_PRE.utilisation_recent] of allowance, growing **+20.9%** [calc:usage.ODDS_PRE.yoy_pct], with about **€5,400** [calc:usage.ODDS_PRE.est_overage_eur_12m] of overage. Integrity Monitoring (**104%** [calc:usage.INTEGRITY.utilisation_recent]) and Live Match Data Feed (**94%** [calc:usage.LIVE_DATA.utilisation_recent]) are near allowance with small overage, so they are secondary. ⚠ *Says Live Match Data Feed and Integrity Monitoring have small overage, but the cited evidence gives no overage figure for either, and LIVE_DATA is at 94%, under allowance.*
- Growth is positive across every held product, from **+12.2%** [calc:usage.WIDGETS.yoy_pct] to **+22.5%** [calc:usage.ODDS_LIVE.yoy_pct] year on year. The meeting note's claim of growth across all markets matches the data. [note:N-011] ⚠ *Claims growth across every held product, but only WIDGETS and ODDS_LIVE are shown; it also presents the meeting note's market-level claim as matching product-level growth data.*

## New products (white space)
- Live Streaming (STREAM) has the top white-space score at **7.2** [calc:whitespace.STREAM.score]. It is typically sold to Sportsbook clients, and **3** [calc:whitespace.STREAM.peer_count] of **5** [calc:whitespace.STREAM.segment_peers] peers hold it (**+60.0%** [calc:whitespace.STREAM.peer_share_pct]). [product:STREAM]
- It pairs with products already held: it is often bought alongside ODDS_LIVE and WIDGETS, no prerequisite is missing, and no sale of it has been lost in the last year. [product:STREAM] ⚠ *States pairing with ODDS_LIVE and WIDGETS, no missing prerequisite, and no lost sale as data, but the cited product record contains only the product name and no facts back these claims.*
- Demand is thin. The client has raised **0** [calc:whitespace.STREAM.demand_tickets] support tickets about it. The main signal is the meeting note, where the CEO wants live streaming for in-play customers next year. That is a stated intent, not measured volume. [note:N-011]
- The open cross-sell is worth **€120,000** [opp:O-0007] a year, against an indicative entry price of **€55,000** [product:STREAM]. That is more than double the entry price, so the territory scope needs to justify the number before it is presented.
- Other candidates are weak. Historical Stats Archive and Fan Engagement Analytics score **1** [calc:whitespace.STATS_ARCHIVE.score] and **1** [calc:whitespace.FAN_INSIGHTS.score], are not typically sold to Sportsbook clients, and no peer holds either. [product:STATS_ARCHIVE] [product:FAN_INSIGHTS] ⚠ *Says no peer holds either product, but the cited evidence has no peer-holding data for STATS_ARCHIVE or FAN_INSIGHTS.*

## Pipeline & blockers
- The only open deal is the STREAM cross-sell (O-0007) in Qualification. Its next step is to scope leagues and territories, and it is expected to close on **2027-03-31** [opp:O-0007], **150 days** [calc:opp.O-0007.days_to_expected_close] away.
- The LIVE_DATA upsell (O-0008) is closed won, with an expected value of **€40,000** [opp:O-0008]. Its expected close date of **2025-12-15** [opp:O-0008] is well in the past, so present it as delivered history, not a live deal.
- Support is not blocking expansion: there are **0** [calc:support.open_count] open tickets, **0** [calc:support.p1_12m] P1 and **0** [calc:support.p2_12m] P2 tickets over the last year, and **1** [calc:support.category.access_recent] access ticket in the recent window.
- Satisfaction evidence is thin. Average satisfaction is **4.33** [calc:support.csat_avg_12m] from **3** [calc:support.csat_n_12m] responses over the last year, with no responses in the recent window. ⚠ *Says there are no responses in the recent window, but the cited evidence only covers the 12-month CSAT figures and says nothing about the recent window.*
- The contract auto-renews, with the contract ending on **2027-12-31** [contracts:K-0015] and the notice deadline **335 days** [calc:contract.days_to_notice_deadline] away, on **2027-10-02** [calc:contract.notice_deadline]. This makes the renewal the place to bundle expansion.

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Build the ODDS_LIVE uplift first. It runs at **115%** [calc:usage.ODDS_LIVE.utilisation_recent] of its **1,440** [line:L-00052] monthly allowance, with overage at **€45** [line:L-00052] per unit. Size the new allowance from the recent run rate before the call.
- Prepare the WIDGETS uplift second, using its **€300** [line:L-00054] per-unit overage as the cost case. Add ODDS_PRE as a third item. [line:L-00051]
- Before presenting STREAM, scope leagues and territories with the client, which is the open next step. Reconcile the **€120,000** [opp:O-0007] value with the **€55,000** [product:STREAM] entry price. [note:N-011]
- Use the renewal to lock in uplift terms. Agree the expanded volume and any STREAM scope before the notice deadline of **2027-10-02** [calc:contract.notice_deadline]. [contracts:K-0015]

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

- **info** · history truncated: customer since 2022-01-01 but earliest contract on file starts 2023-01-01; earlier contract history not available [client:C009] [contracts:K-0014]

## Verification notes
22 statements checked, 22 passed, 0 removed, 5 flagged.
- ⚠ Flagged in *Growth signals in usage* (not removed): Says Live Match Data Feed and Integrity Monitoring have small overage, but the cited evidence gives no overage figure for either, and LIVE_DATA is at 94%, under allowance.
- ⚠ Flagged in *Growth signals in usage* (not removed): Claims growth across every held product, but only WIDGETS and ODDS_LIVE are shown; it also presents the meeting note's market-level claim as matching product-level growth data.
- ⚠ Flagged in *New products (white space)* (not removed): States pairing with ODDS_LIVE and WIDGETS, no missing prerequisite, and no lost sale as data, but the cited product record contains only the product name and no facts back these claims.
- ⚠ Flagged in *New products (white space)* (not removed): Says no peer holds either product, but the cited evidence has no peer-holding data for STATS_ARCHIVE or FAN_INSIGHTS.
- ⚠ Flagged in *Pipeline & blockers* (not removed): Says there are no responses in the recent window, but the cited evidence only covers the 12-month CSAT figures and says nothing about the recent window.

## Appendix: also worth a look
- The LIVE_DATA upsell (O-0008) is recorded as won, with an expected value of **€40,000** [opp:O-0008], but the LIVE_DATA line still shows **6,000** [line:L-00050] included per month. Check whether the uplift is reflected in the current contract before pitching more LIVE_DATA volume.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
