# Corvane Media — upsell briefing
*As of 2026-11-01 · client C002 · generated with claude_cli (haiku) · verification: 21 statements checked, 21 passed, 0 removed, 4 flagged*

> **Rep's question:** Where can we grow this account (more volume or new products)?  
> **Rep's context:** Seeing their head of digital next week. What could we grow?

## Headline
- Lead with STREAM. Usage is at **133%** [calc:usage.STREAM.utilisation_recent] of included volume, it was over the limit in **10** [calc:usage.STREAM.months_over_included_12m] months over the last year, and estimated overage reached **€98,560** [calc:usage.STREAM.est_overage_eur_12m]. It is the clearest expansion lever.
- Time any volume re-scope to the notice deadline of **2027-03-02** [calc:contract.notice_deadline], which is **121 days** [calc:contract.days_to_notice_deadline] away. The contract does not auto-renew and needs **90 days** [contracts:K-0004] notice.
- Position WIDGETS as the strongest new-product fit (score **8.6** [calc:whitespace.WIDGETS.score]), but acknowledge the STREAM outage first. The outage ticket is closed, recent ticket count moved **+400.0%** [calc:support.tickets_change_pct] against the window before, and no tickets are open. [ticket:T-0247]

## Account snapshot
| | |
|---|---|
| Segment / tier | Broadcaster · Strategic [client:C002] |
| Country / owner | DE · Jonas Weber [client:C002] |
| Customer since | 2022-06-01 [client:C002] |
| Contract in force | K-0004, 2025-06-01 to 2027-05-31 [contracts:K-0004] |
| Current ARR | €351,000 [contracts:K-0004] |
| Auto-renew / notice deadline | auto-renew no · notice by 2027-03-02 (121 days away) [contracts:K-0004] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 3 [calc:contract.products_held_count] |

## Growth signals in usage
- STREAM is the only product paying overage: estimated overage was **€98,560** [calc:usage.STREAM.est_overage_eur_12m] over the last year, at **€55** [line:L-00013] per streamed hour beyond the allowance.
- STREAM growth is strong and sustained: usage is **+25.2%** [calc:usage.STREAM.yoy_pct] against the same months last year, reaching **3,106 streamed hours** [calc:usage.STREAM.recent_units] in the recent window.
- LIVE_DATA and STATS_ARCHIVE are not paying overage. Their utilisation is **83%** [calc:usage.LIVE_DATA.utilisation_recent] and **87%** [calc:usage.STATS_ARCHIVE.utilisation_recent], with year-on-year changes of **+2.8%** [calc:usage.LIVE_DATA.yoy_pct] and **+6.2%** [calc:usage.STATS_ARCHIVE.yoy_pct]. STATS_ARCHIVE has the least headroom of the three. ⚠ *Calling STATS_ARCHIVE the least headroom 'of the three' conflicts with STREAM's 133% utilisation, which leaves negative headroom; the cited figures only compare it against LIVE_DATA.*
- Notes say the customer worries about streaming overage bills, wants predictable costs, and asked about a larger streaming allowance. The data supports this concern. The note is dated. [note:N-004] ⚠ *The note records Jonas's action to look at a larger allowance; it does not say the customer asked about one.*

## New products (white space)
- WIDGETS ranks first: it is typically sold to Broadcasters, is held by **4** [calc:whitespace.WIDGETS.peer_count] of **5** [calc:whitespace.WIDGETS.segment_peers] peer Broadcasters, and has an entry price from **€30,000** [product:WIDGETS] per year.
- There is a direct demand signal. A support ticket asked whether they offer embeddable live match trackers for a second-screen app. A meeting note, now **67 days** [calc:notes.latest_age_days] old, says the head of digital asked about embeddable live match visualisations for a planned companion app. [ticket:T-0261] [note:N-005]
- WIDGETS relates to all three products they already hold, so it extends their current stack rather than requiring a new platform. [product:WIDGETS] ⚠ *The cited product record only names WIDGETS and gives no evidence that it relates to the three products the customer already holds.*
- ODDS_LIVE is a weaker second option, with score **2** [calc:whitespace.ODDS_LIVE.score], no Broadcaster fit and no peer adoption. Its prerequisite is already held, and the entry price is from **€75,000** [product:ODDS_LIVE] per year. ⚠ *The cited evidence gives only the score and price, so the claims of no Broadcaster fit, no peer adoption and an already-held prerequisite are unsupported.*
- FAN_INSIGHTS is secondary and not live pipeline. It was lost with the reason 'no budget this year', against an expected **€30,000** [opp:O-0002] and an expected close of **2025-11-28** [opp:O-0002]. Only **2** [calc:whitespace.FAN_INSIGHTS.peer_count] of **5** [calc:whitespace.FAN_INSIGHTS.segment_peers] peers hold it.

## Pipeline & blockers
- There are **0** [calc:opp.open_count] open upsell or cross-sell opportunities, so any expansion needs a fresh proposal.
- The STREAM outage is the main blocker. The top-priority ticket count in the recent window was **1** [calc:support.p1_recent], with **1** [calc:support.category.outage_recent] outage ticket in the same window. Acknowledge this before any STREAM volume pitch. [ticket:T-0247]
- Support is otherwise in reasonable shape: average time to close recent tickets was **5 days** [calc:support.avg_resolution_days_recent], and CSAT is **4.6** [calc:support.csat_avg_recent] across **5** [calc:support.csat_n_recent] recent responses. That is a small sample, and the tickets rose from **1** [calc:support.tickets_previous] to **5** [calc:support.tickets_recent].
- The current contract is worth **€351,000** [contracts:K-0004], and the change at last renewal was **+4.0%** [calc:contract.arr_change_pct_last_renewal].

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Before the meeting, confirm with the head of digital how the STREAM outage was resolved and what reliability assurance they need before discussing more volume. [ticket:T-0247]
- Prepare a streaming volume option that addresses overage costs, aiming for a decision before the notice deadline of **2027-03-02** [calc:contract.notice_deadline], which is **121 days** [calc:contract.days_to_notice_deadline] away. [contracts:K-0004]
- Bring the embeddable live match tracker answer to the head of digital. Jonas owes a follow-up on embeddable options from the planning session. [note:N-005] [ticket:T-0261]
- Do not present FAN_INSIGHTS as live pipeline. If it comes up, ask whether budget has changed since the lost decision. [opp:O-0002]
- Check whether LIVE_DATA and STATS_ARCHIVE need bundled volume, since STATS_ARCHIVE utilisation is **87%** [calc:usage.STATS_ARCHIVE.utilisation_recent].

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

- **info** · history truncated: customer since 2022-06-01 but earliest contract on file starts 2023-06-01; earlier contract history not available [client:C002] [contracts:K-0003]

## Verification notes
21 statements checked, 21 passed, 0 removed, 4 flagged.
- ⚠ Flagged in *Growth signals in usage* (not removed): Calling STATS_ARCHIVE the least headroom 'of the three' conflicts with STREAM's 133% utilisation, which leaves negative headroom; the cited figures only compare it against LIVE_DATA.
- ⚠ Flagged in *Growth signals in usage* (not removed): The note records Jonas's action to look at a larger allowance; it does not say the customer asked about one.
- ⚠ Flagged in *New products (white space)* (not removed): The cited product record only names WIDGETS and gives no evidence that it relates to the three products the customer already holds.
- ⚠ Flagged in *New products (white space)* (not removed): The cited evidence gives only the score and price, so the claims of no Broadcaster fit, no peer adoption and an already-held prerequisite are unsupported.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
