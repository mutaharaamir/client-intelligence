# Eval results (case matrix)

Provider: openai (deepseek-chat) via https://api.deepseek.com

| case | client | trigger | numbers | citations | sections | must_cite | headline | gaps | removed | flagged | tokens in/out | cost $ | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ✅ | ❌ | – | 1 | 0 | 20274/2714 |  | 15.82 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 3 | 1 | 20197/2974 |  | 14.35 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | – | 3 | 2 | 19476/2450 |  | 14.07 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 4 | 1 | 18044/2602 |  | 16.05 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 2 | 0 | 14868/1980 |  | 13.58 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 4 | 1 | 14166/1929 |  | 13.15 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 3 | 1 | 18154/2729 |  | 15.12 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 3 | 5 | 18955/2333 |  | 14.33 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 0 | 1 | 15536/1981 |  | 11.41 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 1 | 20464/2529 |  | 13.54 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 1 | 21079/2238 |  | 13.27 |

## Failures and removals

- **R1** headline: headline lacks any of ['high']
- **R1** verifier removed (Headline): "Risk level: HIGH. Live usage is down sharply year on year in both live products, support has deteriorated badly with P1 " — no citation
- **C001-renewal** verifier removed (Recommended next steps): "Bring a service recovery plan to the call covering the open P1 latency ticket (T-0284) and the P2 LIVE_DATA ticket (T-02" — number(s) not from a fact: 90
- **C001-renewal** verifier removed (Relationship & support): "Support volume is up sharply: {{support.tickets_recent}} tickets in the last 90 days vs {{support.tickets_previous}} in " — number(s) not from a fact: 90, 90
- **C001-renewal** verifier removed (Relationship & support): "Satisfaction is poor: average CSAT of {{support.csat_avg_recent}} over {{support.csat_n_recent}} responses in the last 9" — number(s) not from a fact: 90
- **C001-renewal** semantic flag (Renewal position): Evidence only shows zero drafted-but-unsigned contracts, which does not establish that no signed paper supports the proposed ARR.
- **R3** verifier removed (Where things stand): "Because the notice deadline passed and nothing is signed, the renewal is contractually late — ask whether notice was wai" — citation(s) not in evidence: contracts:O-0003; no citation
- **R3** verifier removed (Usage and support): "Support is not a lever for the client: {{support.tickets_recent}} ticket in the last 90 days ({{support.tickets_change_p" — number(s) not from a fact: 90
- **R3** verifier removed (What they told us): "The +10% claim checks out against the CRM renewal opportunity ({{contract.renewal_opp.vs_current_arr_pct}}), but the nex" — number(s) not from a fact: +10%
- **R3** semantic flag (Headline): Support is not 'quiet' as claimed: the evidence shows a recent ticket was an integration issue (s8 references one recent ticket) and earlier statements cite closed outage tickets, so '0 open tickets / 0 P1s' alone doesn't support 'service is not a risk' framing.
- **R3** semantic flag (Usage and support): Evidence shows no 'one recent ticket was an integration issue' record; the cited tickets are a STATS_ARCHIVE feed outage and STREAM mobile buffering, neither described as an integration issue.
- **C003-renewal** verifier removed (Recommended next steps): "Have a fallback ready: if the client pushes back on the full increase, offer to hold STREAM flat and take a smaller incr" — no citation
- **C003-renewal** verifier removed (Usage vs contract): "The other three lines moved slightly up and are within included volume, but no line is over its included volume for more" — no citation
- **C003-renewal** verifier removed (Relationship & support): "Support is clean: no open tickets, zero P1 or P2 tickets in the last 90 days, and ticket volume is down {{support.ticket" — number(s) not from a fact: 90, 90
- **C003-renewal** verifier removed (Relationship & support): "Average CSAT over the last 12 months is {{support.csat_avg_12m}} from {{support.csat_n_12m}} responses, with the recent " — number(s) not from a fact: 12, 90
- **C003-renewal** semantic flag (Headline): Says the other three lines are 'only mildly up', but evidence only covers STREAM and INTEGRITY utilisation, not the other lines' changes.
- **C007-renewal** verifier removed (Usage vs contract): "Utilisation can't be quoted: included volume is unknown for recent months because no signed contract line covered them." — no citation
- **C007-renewal** verifier removed (Relationship & support): "Recent activity is light — {{support.tickets_recent}} ticket in the last 90 days, an access issue, closed in {{support.a" — number(s) not from a fact: 90
- **C007-at_risk** verifier removed (Headline): "All three products are still being used with no contract covering the latest month, so the account is unbilled and expos" — no citation
- **C007-at_risk** verifier removed (Risk assessment): "No competitor mention, no P1/P2 and no open tickets appear anywhere in the record, so there is no evidence of a competit" — no citation
- **C007-at_risk** verifier removed (Usage trend): "Utilisation cannot be quoted for any product because included volume is unknown for the months with no signed contract l" — no citation
- **C007-at_risk** verifier removed (Support & relationship): "Support is quiet: {{support.tickets_recent}} ticket opened in the last 90 days, the only one an access issue, and {{supp" — number(s) not from a fact: 90
- **C007-at_risk** semantic flag (Recommended next steps): Evidence only cites the pending contract start date; it does not show that all three products have recorded usage with no covering contract line.
- **R4** verifier removed (Recommended next steps): "Pre-empt the data-accuracy and latency concerns raised in recent tickets ({{support.category.data_accuracy_recent}} and " — number(s) not from a fact: 90
- **R4** verifier removed (Relationship & support): "No open tickets and no P1s in the last year; {{support.p2_recent}} P2 in the recent window ({{support.tickets_recent}} t" — number(s) not from a fact: 90, 90
- **R4** verifier removed (Relationship & support): "CSAT has no recent responses ({{support.csat_n_recent}} in the last 90 days); the last-year average is {{support.csat_av" — number(s) not from a fact: 90
- **R4** semantic flag (Usage vs contract): Evidence only shows STATS_ARCHIVE overage is €0; it does not support zero overage months across all four lines or €0 on every line.
- **C005-meeting_prep** verifier removed (Check before you go): "Does the missing March statement claim still hold? There is no support ticket on record about it, and usage for 2026-03 " — number(s) not from a fact: 2026-03
- **C005-meeting_prep** verifier removed (Where things stand): "There are no open opportunities and no drafted contract, so any change to terms has to start in this meeting." — no citation
- **C005-meeting_prep** verifier removed (Usage and support): "Support is quiet: {{support.tickets_recent}} ticket in the last 90 days, {{support.open_count}} open, and CSAT averaging" — number(s) not from a fact: 90
- **C005-meeting_prep** semantic flag (Usage and support): Evidence only gives LIVE_DATA at 70%; no fact supports STATS_ARCHIVE also being at 70%.
- **C005-meeting_prep** semantic flag (Usage and support): Cites a 90-day CSAT average (single unreliable response) as the score for a March incident on a feed that isn't the metric cited.
- **C005-meeting_prep** semantic flag (What they told us): Claims no such ticket exists on record, but the evidence does not establish absence of a ticket.
- **C005-meeting_prep** semantic flag (What they told us): Evidence shows an action item (Grace to chase the statement), so saying nothing is owed is not supported.
- **C005-meeting_prep** semantic flag (Also worth a look): The cited value is labeled share of peers holding it (+40.0%), not a change, so the '+' framing is unsupported.
- **C004-upsell** semantic flag (New products (white space)): Evidence only shows WIDGETS fit score, peer counts, and product name; 'commonly bought alongside LIVE_DATA' is not supported by the cited evidence.
- **R2** verifier removed (New products (white space)): "The odds feeds and INTEGRITY score at or near zero on segment fit and peer adoption, so do not lead with them." — no citation
- **R2** verifier removed (Pipeline & blockers): "There are no open opportunities and no open tickets, so this is a clean, unblocked conversation with no competing deal i" — no citation
- **R2** semantic flag (Growth signals in usage): The +28.6% vs previous quarter is explicitly labelled as seasonal and to be used with care, so citing it does not support the claim that growth is 'not seasonal'.
- **R5** semantic flag (Headline): Says there's an 'open opportunity already' with 'peer majority hold it,' but the cited opportunity is at Qualification stage (not open/won) and the peer share fact is +60.0%, which is not shown in this evidence.
