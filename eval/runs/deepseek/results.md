# Eval results (case matrix)

Provider: openai (deepseek-chat) via https://api.deepseek.com

| case | client | trigger | numbers | citations | sections | must_cite | headline | gaps | removed | flagged | tokens in/out | cost $ | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ✅ | ✅ | – | 3 | 0 | 21194/3383 |  | 21.79 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 3 | 20130/2724 |  | 15.96 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 1 | 19415/2553 |  | 14.48 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 1 | 20163/3109 |  | 14.84 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 3 | 1 | 15140/2093 |  | 12.82 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 1 | 14393/1990 |  | 12.7 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 0 | 18748/2483 |  | 13.1 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 1 | 1 | 16656/2114 |  | 12.89 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 2 | 6 | 14841/2134 |  | 12.27 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 2 | 20151/2536 |  | 14.77 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 2 | 21553/2639 |  | 13.64 |

## Failures and removals

- **R1** verifier removed (Risk assessment): "Support pressure has tripled: {{support.tickets_recent}} tickets in the last {{support.window_days}} versus {{support.ti" — number(s) not from a fact: 12
- **R1** verifier removed (Risk assessment): "Overage fees on ODDS_LIVE are accruing despite falling usage: an estimated {{usage.ODDS_LIVE.est_overage_eur_12m}} over " — number(s) not from a fact: 12
- **R1** verifier removed (Support & relationship): "CSAT in the recent window is {{support.csat_avg_recent}} from {{support.csat_n_recent}} responses, well below the 12-mon" — number(s) not from a fact: 12
- **C001-renewal** semantic flag (Usage vs contract): Calls 85% utilisation 'over-used' / 'nearly exhausted' while the cited evidence shows overage not charged and no overage fact.
- **C001-renewal** semantic flag (Usage vs contract): Calls 58% utilisation a downsell risk alongside '5 months above included volume', but 58% is under-use; framing mixes signals incorrectly.
- **C001-renewal** semantic flag (Headline): 'Service health is the main derail risk' is judgement, but the statement lists open count 2 as if derail metric; framing ok — no flag.
- **R3** verifier removed (Where things stand): "There are no other open opportunities and no drafted-but-unsigned contracts in flight, so this renewal is the whole comm" — no citation
- **R3** semantic flag (Usage and support): Statement swaps the CSAT figures: evidence shows 1 response with average 4, but the text says a CSAT 1 response rated 4.
- **C003-renewal** verifier removed (Headline): "The proposed +10% uplift is not supported by usage: no product is over its included volume, and STREAM — the largest lin" — number(s) not from a fact: +10%
- **C003-renewal** verifier removed (Headline): "Service is not the risk: ticket volume is down sharply, there are no open tickets and no P1s, and CSAT is holding around" — number(s) not from a fact: 4
- **C003-renewal** semantic flag (Relationship & support): Evidence does not show the earlier integrity note being 'explicitly flagged as dated'; this is an unsupported claim.
- **C007-renewal** verifier removed (Headline): "Varrow is out of contract: the last signed deal ended {{contract.last_contract_end_date}}, and the €200,000 renewal has " — number(s) not from a fact: €200,000
- **C007-renewal** verifier removed (Usage vs contract): "No line is running over included volume — LIVE_DATA had {{usage.LIVE_DATA.months_over_included_12m}} months over and STA" — number(s) not from a fact: +5.8%
- **C007-renewal** verifier removed (Usage vs contract): "Utilisation cannot be quoted: included volume is unknown for the recent window across all three products because no sign" — no citation
- **C007-renewal** semantic flag (Relationship & support): The evidence only gives an average resolution time, not that the ticket was an access case or that it closed in exactly 3 days.
- **C007-at_risk** verifier removed (Headline): "The renewal is stalled, not lost: the €200,000 opportunity is still in Negotiation and already {{opp.O-0005.days_to_expe" — number(s) not from a fact: €200,000
- **C007-at_risk** verifier removed (Usage trend): "Utilisation cannot be stated for any product because included volume is unknown while no contract line covers usage; usa" — no citation
- **C007-at_risk** semantic flag (Usage trend): Claims INTEGRITY is 'the only declining product', but the evidence only covers INTEGRITY — it does not show other products' directions.
- **R4** verifier removed (Usage vs contract): "Every product is below its included volume in the recent window, with zero months over included volume and zero overage " — no citation
- **C005-meeting_prep** verifier removed (Usage and support): "Support is clean: {{support.open_count}} open tickets, {{support.p1_recent}} P1 and {{support.p2_recent}} P2 in the last" — number(s) not from a fact: 5
- **C005-meeting_prep** semantic flag (Also worth a look): The cited note says only that they could not find their March usage statement in the portal; it does not show March usage data is missing for all four products.
- **C004-upsell** verifier removed (Headline): "No blockers on record — no open tickets, no open opportunities — but no CSAT responses either, so there is no satisfacti" — no citation
- **C004-upsell** verifier removed (Growth signals in usage): "Don't lead with a higher LIVE_DATA tier here; the usage evidence won't back it. Lead with the cross-sell below." — no citation
- **C004-upsell** semantic flag (Headline): Evidence only provides product names; it doesn't support 'standard for Fantasy & Gaming' or that every segment peer holds them.
- **C004-upsell** semantic flag (Growth signals in usage): Evidence doesn't support that LIVE_DATA is the only product on the contract.
- **C004-upsell** semantic flag (Growth signals in usage): It compares 800 API calls (thousands) against the 2,000 monthly unit allowance, but the units are not shown to be the same metric.
- **C004-upsell** semantic flag (New products (white space)): Evidence doesn't show WIDGETS is 'often bought alongside LIVE_DATA' or that the client holds it.
- **C004-upsell** semantic flag (New products (white space)): Evidence covers only ODDS_PRE and STREAM; nothing supports FAN_INSIGHTS or INTEGRITY scoring zero or 'no tickets'.
- **C004-upsell** semantic flag (New products (white space)): Evidence records only product names — no ticket counts for WIDGETS or STATS_ARCHIVE, and nothing for other white-space products.
- **R2** verifier removed (New products (white space)): "ODDS_PRE, ODDS_LIVE and INTEGRITY are not typically sold to Broadcasters and none of their peers hold them. Do not lead " — no citation
- **R2** semantic flag (Pipeline & blockers): Its evidence is only a note about overage concerns; it does not support 'most support heat' (outage) nor 'contract does not auto-renew / notice deadline before end of term'.
- **R2** semantic flag (Recommended next steps): The note attributes the embeddable visualisation request to the Corvane product manager, not the head of digital.
- **R5** verifier removed (Also worth a look): "The only data gap is history: customer since {{profile.customer_since}} but the earliest contract on file starts 2023-01" — number(s) not from a fact: 2023
- **R5** verifier removed (New products (white space)): "There are no recent lost deals blocking STREAM or any other product, and no demand tickets about products they do not ho" — no citation
- **R5** semantic flag (New products (white space)): It claims both STATS_ARCHIVE and FAN_INSIGHTS score 1 and have +0.0% peer adoption, but the evidence provides those facts only for STATS_ARCHIVE and no data for FAN_INSIGHTS.
- **R5** semantic flag (Recommended next steps): It asserts no segment fit and no peer adoption for STATS_ARCHIVE and FAN_INSIGHTS, but the evidence only contains product names, not any fit or adoption data.
