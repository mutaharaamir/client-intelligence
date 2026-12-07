# Eval results (case matrix)

Provider: claude_cli (haiku)

| case | client | trigger | numbers | citations | sections | must_cite | headline | gaps | removed | flagged | tokens in/out | cost $ | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ✅ | ✅ | – | 0 | 0 | 33818/20035 | 0.0023 | 18.67 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 1 | 32367/16035 | 0.0021 | 18.12 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 5 | 30425/18078 | 0.0020 | 17.33 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 0 | 29010/14327 | 0.0020 | 17.37 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 0 | 1 | 25402/14615 | 0.0015 | 14.36 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 1 | 24353/11759 | 0.0016 | 15.75 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 2 | 29176/15867 | 0.0020 | 18.36 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 0 | 1 | 30464/17502 | 0.0023 | 20.12 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 1 | 4 | 24044/13220 | 0.0020 | 19.02 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 4 | 32554/20286 | 0.0026 | 22.96 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 5 | 34690/20959 | 0.0027 | 23.22 |

Total cost: $0.0231

## Failures and removals

- **C001-renewal** semantic flag (Usage vs contract): The statement says live streaming has no overage, but the cited facts cover only utilisation and year-on-year change, with no overage figure.
- **R3** verifier removed (Where things stand): "Without a signed renewal the contract simply ends at term end, since there is no auto-renewal and the notice window has " — no citation
- **R3** verifier removed (Usage and support): "Service is healthy. Tickets are {{support.tickets_change_pct}} on the window before, {{support.open_count}} tickets are " — number(s) not from a fact: 90
- **R3** semantic flag (Usage and support): The evidence covers only STREAM's overage; it shows nothing about the other lines, so calling STREAM the only line over included volume is unsupported.
- **R3** semantic flag (Usage and support): The cited ticket records describe the buffering and outage incidents but contain no satisfaction data, so the claim that buffering scored lower on satisfaction is unsupported.
- **R3** semantic flag (What they told us): INTEGRITY's +3.0% year-on-year change is positive growth, so saying it does not show growth misstates the cited figure.
- **R3** semantic flag (What they told us): The cited count is only contracts drafted but not signed (0), which does not establish that nothing has been drafted at all.
- **R3** semantic flag (Recommended next steps): The cited count is only contracts drafted but not signed (0), which does not establish that nothing has been drafted at all.
- **C003-renewal** verifier removed (Recommended next steps): "Anchor the uplift on INTEGRITY and FAN_INSIGHTS, where usage is growing and utilisation is high, and frame the increase " — no citation
- **C003-renewal** verifier removed (Renewal position): "The notice deadline has passed and the contract does not auto-renew, so a signed renewal is the only way to continue bey" — no citation
- **C007-renewal** semantic flag (Usage vs contract): The evidence shows utilisation as unknown only for LIVE_DATA and only for some months, so the claim that it is unknown on the other two lines and for these months generally is not supported.
- **C007-at_risk** verifier removed (Risk assessment): "No competitor mentions or open tickets appear in the record, so there is no evidence of a competing move. The risk rests" — no citation
- **C007-at_risk** semantic flag (Support & relationship): The claim that service issues are not the source of the lapse rests on a single recent ticket's resolution time, which does not establish that service was not a factor.
- **R4** semantic flag (Relationship & support): The 6-day figure is the average close time across all tickets opened in the last 90 days, not the close time of the STREAM ticket T-0262, but the sentence attributes it to that ticket.
- **R4** semantic flag (Relationship & support): The evidence gives only the age of the most recent note and does not show that it is the only meeting note on record.
- **C005-meeting_prep** semantic flag (Usage and support): The cited missing-months fact covers only LIVE_DATA, so the claim that March is unknown across all four products is not supported by that evidence.
- **C004-upsell** verifier removed (Growth signals in usage): "There is no volume upsell case yet. Usage has not exceeded the included volume in any month of the last year." — no citation
- **C004-upsell** semantic flag (Headline): The evidence shows 0 months over included volume, but included volume is unknown for some months and only 2 months of usage data exist, so 'stayed within included volume over the last year' is overstated.
- **C004-upsell** semantic flag (Growth signals in usage): The evidence shows an estimated overage of €0 and a rate, not billing records, so 'nothing has been billed' is not supported.
- **C004-upsell** semantic flag (New products (white space)): The cited evidence gives only peer counts and a product name; the claim that WIDGETS is often bought alongside LIVE_DATA is not in the evidence.
- **C004-upsell** semantic flag (New products (white space)): The cited evidence contains no prerequisite information, so the statement that LIVE_DATA is ODDS_LIVE's prerequisite is unsupported.
- **R2** semantic flag (Growth signals in usage): Calling STATS_ARCHIVE the least headroom 'of the three' conflicts with STREAM's 133% utilisation, which leaves negative headroom; the cited figures only compare it against LIVE_DATA.
- **R2** semantic flag (Growth signals in usage): The note records Jonas's action to look at a larger allowance; it does not say the customer asked about one.
- **R2** semantic flag (New products (white space)): The cited product record only names WIDGETS and gives no evidence that it relates to the three products the customer already holds.
- **R2** semantic flag (New products (white space)): The cited evidence gives only the score and price, so the claims of no Broadcaster fit, no peer adoption and an already-held prerequisite are unsupported.
- **R5** semantic flag (Growth signals in usage): Says Live Match Data Feed and Integrity Monitoring have small overage, but the cited evidence gives no overage figure for either, and LIVE_DATA is at 94%, under allowance.
- **R5** semantic flag (Growth signals in usage): Claims growth across every held product, but only WIDGETS and ODDS_LIVE are shown; it also presents the meeting note's market-level claim as matching product-level growth data.
- **R5** semantic flag (New products (white space)): States pairing with ODDS_LIVE and WIDGETS, no missing prerequisite, and no lost sale as data, but the cited product record contains only the product name and no facts back these claims.
- **R5** semantic flag (New products (white space)): Says no peer holds either product, but the cited evidence has no peer-holding data for STATS_ARCHIVE or FAN_INSIGHTS.
- **R5** semantic flag (Pipeline & blockers): Says there are no responses in the recent window, but the cited evidence only covers the 12-month CSAT figures and says nothing about the recent window.
