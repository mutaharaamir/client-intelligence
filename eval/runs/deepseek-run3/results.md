# Eval results (case matrix)

Provider: openai (deepseek-chat) via https://api.deepseek.com

| case | client | trigger | numbers | citations | sections | must_cite | headline | gaps | removed | flagged | tokens in/out | cost $ | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ✅ | ✅ | – | 1 | 2 | 21549/2974 |  | 15.63 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 3 | 21554/3250 |  | 15.14 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | – | 4 | 3 | 18028/2515 |  | 13.32 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 2 | 1 | 18870/2881 |  | 11.7 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 2 | 1 | 16778/2125 |  | 10.96 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 2 | 15935/2415 |  | 12.29 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ✅ | – | – | 1 | 2 | 18705/2727 |  | 12.61 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ❌ | ✅ | – | ✅ | 0 | 2 | 13470/2126 |  | 11.96 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 3 | 2 | 14212/1895 |  | 9.86 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ❌ | – | – | 14 | 1 | 17077/2116 |  | 12.1 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 6 | 21469/2693 |  | 12.63 |

## Failures and removals

- **R1** verifier removed (Support & relationship): "Latency is the dominant theme: {{support.category.latency_recent}} latency tickets in the recent window, including a rep" — unknown fact id(s): ticket:T-0269.csat
- **R1** semantic flag (Headline): 85% utilisation is cited as evidence of 'broadly flat' pre-match usage, but 'broadly flat' is not supported by the cited fact, and the note's positivity is separate from the utilisation figure.
- **R1** semantic flag (Support & relationship): The notes do not say the client confirms the issue is unresolved; that linkage to the open P1 ticket is not in the cited evidence.
- **C001-renewal** semantic flag (Headline): Calls 85% utilisation 'no overage headroom'; the evidence shows 85% utilisation, not overage or lack of headroom.
- **C001-renewal** semantic flag (Usage vs contract): Calls 85% utilisation 'no headroom' and asserts zero months over volume as data, but utilisation at 85% does not establish that and the note is interpretive.
- **C001-renewal** semantic flag (Relationship & support): Describes 4 latency tickets as 'repeat P1 issues...and an outage'; of the cited tickets only two are P1 latency, one is a single P1 outage, and one is a P2 data accuracy ticket, overstating the latency/P1 pattern.
- **R3** verifier removed (Headline): "Do not walk in with the +10% story unchallenged: STREAM usage is {{usage.STREAM.yoy_pct}} year on year, and the renewal " — number(s) not from a fact: +10%
- **R3** verifier removed (Where things stand): "No drafted-but-unsigned contracts exist, so nothing is sitting in their legal queue that you can point to." — no citation
- **R3** verifier removed (Usage and support): "Support gives you nothing to defend: {{support.open_count}} open tickets, {{support.p1_recent}} P1 and {{support.p2_rece" — number(s) not from a fact: 12
- **R3** verifier removed (What they told us): "The latest note ({{note:N-006}}, {{notes.latest_age_days}} old) records the commercial director saying streaming usage i" — unknown fact id(s): note:N-006
- **R3** semantic flag (Where things stand): The €23,500 is the absolute uplift, not current ARR; the sentence calls it current ARR.
- **R3** semantic flag (What they told us): The note says the client said streaming usage is 'up massively,' but the cited data shows STREAM down -22.6%, so framing the note as matching/consistent is unsupported.
- **R3** semantic flag (Also worth a look): The cited fact is estimated overage over the last 12 months, not from a single month above included volume.
- **C003-renewal** verifier removed (Usage vs contract): "STREAM is the problem line: usage is down {{usage.STREAM.yoy_pct}} year on year, utilisation is {{usage.STREAM.utilisati" — number(s) not from a fact: 12
- **C003-renewal** verifier removed (Relationship & support): "Support is clean and stable: {{support.open_count}} open tickets, {{support.p1_12m}} P1s in the last 12 months and avera" — number(s) not from a fact: 12, 12
- **C003-renewal** semantic flag (Relationship & support): Presents the note's claim that the client is happy and renewal basically agreed as data, when it is only the note author's account and contradicts the -22.6% STREAM usage evidence.
- **C007-renewal** verifier removed (Headline): "The +5.8% uplift to {{contract.renewal_opp.amount_eur}} is supportable on LIVE_DATA demand ({{usage.LIVE_DATA.yoy_pct}} " — number(s) not from a fact: +5.8%
- **C007-renewal** verifier removed (Usage vs contract): "Utilisation cannot be quoted: included volume for the recent window is unknown for all three lines because no signed con" — no citation
- **C007-renewal** semantic flag (Also worth a look): Evidence only covers STREAM's score and peer share; nothing supports FAN_INSIGHTS having a 3.6 score or 80% peer share, nor that both are absent from the product set.
- **C007-at_risk** verifier removed (Usage trend): "Utilisation cannot be read right now — it is unknown for all three products because the unsigned contract leaves no incl" — no citation
- **C007-at_risk** semantic flag (Risk assessment): Evidence is a single meeting note and cannot support the sweeping claim that "no competitor mention appears anywhere in the notes or tickets."
- **C007-at_risk** semantic flag (Support & relationship): The cited fact only gives average resolution days; the claim that the ticket was an access issue is not supported by any cited evidence.
- **R4** verifier removed (Usage vs contract): "No product has been above included volume in the last year: {{usage.STATS_ARCHIVE.months_over_included_12m}}, {{usage.ST" — number(s) not from a fact: €0
- **R4** semantic flag (Usage vs contract): The evidence only shows 91% utilisation and no overage facts; calling it 'the only tight line' and asserting 'generated no overage' is not supported by the cited facts.
- **R4** semantic flag (Recommended next steps): Says the expected close date is 'after the notice deadline' but 2027-01-15 is after 2026-12-02 — that part is fine; however it treats the close date as the signature deadline which contradicts 'before' sequencing, but evidence-wise the dates are consistent — no flag warranted.
- **C005-meeting_prep** sections: Where things stand; Usage and support; What they told us
- **C005-meeting_prep** semantic flag (Headline): The text says overage is 'accruing' and frames 97% utilisation with €510 overage, but the evidence is historical overage over the last 12 months, not accruing overage against the 44 included per month.
- **C005-meeting_prep** semantic flag (Headline): Claims about usage direction (up modestly, STATS_ARCHIVE slightly down, no open tickets/opportunities) are not supported by the cited evidence, which only includes the meeting-note age.
- **C004-upsell** verifier removed (Headline): "There is no volume story: LIVE_DATA is far inside its included volume with zero months over included volume and no overa" — no citation
- **C004-upsell** verifier removed (Headline): "Nothing blocks expansion on support — no tickets and no open issues — but this is a two-month-old account with no notes " — no citation
- **C004-upsell** verifier removed (Recommended next steps): "Log a meeting note from this call; there are currently no notes on record, so this will be the first relationship eviden" — no citation
- **C004-upsell** semantic flag (Headline): Evidence only lists the two product records; it does not support that they are 'standard for this segment' or that 'every other Fantasy & Gaming client holds both'.
- **C004-upsell** semantic flag (New products (white space)): Renders peer adoption as '+100.0%', which reads as growth, when the fact is a share of peers holding the product (100%).
- **R2** must_cite: none of ['calc:usage.STREAM.utilisation_recent', 'calc:usage.STREAM.est_overage_eur_12m', 'calc:usage.STREAM.months_over_included_12m']
- **R2** verifier removed (Headline): "Pitch a larger STREAM commitment first: STREAM is running at 133% of included volume, months over included volume in the" — no citation; number(s) not from a fact: 133%, €98,560
- **R2** verifier removed (Headline): "WIDGETS is the strongest new-product fit: peers in the Broadcaster segment mostly hold it and the client asked about emb" — no citation
- **R2** verifier removed (Headline): "No open critical tickets and CSAT is high, but the ticket count jumped versus the prior window, including a P1 outage on" — no citation
- **R2** verifier removed (Recommended next steps): "Build a STREAM upsell proposal before the meeting: model a bigger monthly included volume against the 133% utilisation a" — no citation; number(s) not from a fact: 133%, €98,560
- **R2** verifier removed (Growth signals in usage): "STREAM is the clear volume-upsell candidate: usage is at 133% of included volume in the recent window, over included vol" — no citation; number(s) not from a fact: 133%, 10, 12, €98,560
- **R2** verifier removed (Growth signals in usage): "STREAM growth is real, not just seasonal: usage is up 25.2% year on year and up 28.6% versus the previous window." — no citation; number(s) not from a fact: 25.2%, 28.6%
- **R2** verifier removed (Growth signals in usage): "LIVE_DATA and STATS_ARCHIVE are close to their included volume but have never gone over in the last year, so they are no" — no citation
- **R2** verifier removed (Growth signals in usage): "No other product is paying overage: LIVE_DATA and STATS_ARCHIVE overage is €0 for the last 12 months, so the whole overa" — no citation; number(s) not from a fact: €0, 12
- **R2** verifier removed (New products (white space)): "WIDGETS ranks first with a fit score of 8.6: it is typically sold to Broadcasters, 80% of their segment peers hold it, i" — number(s) not from a fact: 8.6, 80%
- **R2** verifier removed (New products (white space)): "FAN_INSIGHTS is a weaker option: fit score 2.8, only 40% of segment peers hold it, and the only opportunity for it was l" — number(s) not from a fact: 2.8, 40%
- **R2** verifier removed (New products (white space)): "ODDS_PRE, ODDS_LIVE and INTEGRITY are not sold to Broadcasters and no peers in the segment hold them, so they are not wo" — no citation
- **R2** verifier removed (Pipeline & blockers): "There is no open pipeline at all: 0 open opportunities, so any upsell starts from zero and needs a proposal created afte" — no citation; number(s) not from a fact: 0
- **R2** verifier removed (Pipeline & blockers): "Tickets jumped 400% in the last 90 days versus the 90 days before, including a P1 outage on STREAM, though all are now c" — no citation; number(s) not from a fact: 400%, 90, 90, 4.6
- **R2** verifier removed (Pipeline & blockers): "No tickets are currently open, so there is no live support issue blocking expansion." — no citation
- **R2** semantic flag (Recommended next steps): The cited ticket is only about a STREAM P1 outage; there is no evidence of a recent ticket increase.
- **R5** semantic flag (Growth signals in usage): Calls ODDS_LIVE overage 'by far the largest of any product' but evidence provides no comparison across products.
- **R5** semantic flag (Growth signals in usage): Claims WIDGETS has 'the most persistent overage' but evidence provides no cross-product comparison of months over.
- **R5** semantic flag (New products (white space)): Calls STREAM 'the only strong white-space candidate' but evidence gives no comparison to other products' scores.
- **R5** semantic flag (New products (white space)): States FAN_INSIGHTS also scores 1 and has no fit/adoption, but evidence only cites STATS_ARCHIVE.
- **R5** semantic flag (Pipeline & blockers): Describes the closed-won O-0008 as an ODDS_LIVE volume expansion, but evidence shows it is a LIVE_DATA upsell.
- **R5** semantic flag (New products (white space)): Claims no missing prerequisites and no lost STREAM deals, but the cited evidence (product:STREAM) does not support this.
