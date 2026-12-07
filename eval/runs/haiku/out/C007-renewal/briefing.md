# Varrow Racing Authority — renewal briefing
*As of 2026-11-01 · client C007 · generated with claude_cli (haiku) · verification: 19 statements checked, 19 passed, 0 removed, 1 flagged*

> **Rep's question:** The contract is coming up for renewal. What is the position and what should I propose?

## Headline
- Risk is high. No signed contract is in force, the last one ended **2026-09-30** [contracts:K-0011], and the replacement contract is still unsigned **31 days** [calc:contract.pending.days_past_start] after its start date. Get a signature and a firm close date before anything else. [contracts:K-0045] [opp:O-0005]
- Propose renewing at **€200,000** [opp:O-0005], a modest **+5.8%** [calc:contract.renewal_opp.vs_current_arr_pct] uplift on current ARR of **€189,000** [contracts:K-0011]. LIVE_DATA volume growth of **+16.9%** [calc:usage.LIVE_DATA.yoy_pct] supports it. Do not assume any uplift on the Integrity Monitoring line.
- Lead with the signature path. The customer has asked for service to continue after the end date while legal reviews the data-rights clause, so agree an interim arrangement in writing alongside a firm close date. [note:N-009] [opp:O-0005]

## Account snapshot
| | |
|---|---|
| Segment / tier | League/Federation · Core [client:C007] |
| Country / owner | FR · Tomas Ferreira [client:C007] |
| Customer since | 2021-10-01 [client:C007] |
| Contract in force | **none** (in force: no) [calc:contract.in_force] |
| Last signed contract | K-0011, ended 2026-09-30, ARR €189,000 [contracts:K-0011] |
| Pending (unsigned) | 1 contract(s), ARR €200,000 [calc:contract.pending_count] [contracts:K-0045] |
| Open renewal opportunity | €200,000 (Negotiation), +5.8% vs current ARR [opp:O-0005] [calc:contract.renewal_opp.vs_current_arr_pct] |

## Renewal position
- Whether a signed contract is in force today: **no** [calc:contract.in_force]. The last signed renewal ended **2026-09-30** [contracts:K-0011], **32 days** [calc:contract.days_since_last_contract_end] ago, at **€189,000** [contracts:K-0011] ARR, and it does not auto-renew.
- The replacement contract at **€200,000** [contracts:K-0045] (**+5.8%** [calc:contract.pending.arr_change_pct] against the last signed ARR) was due to start **2026-10-01** [contracts:K-0045]. It is still unsigned, **31 days** [calc:contract.pending.days_past_start] past that date.
- The renewal opportunity proposes **€200,000** [opp:O-0005], which is **€11,000** [calc:contract.renewal_opp.vs_current_arr_eur] above current ARR. It remains in **Negotiation** [opp:O-0005]. Its expected close was **2026-09-30** [opp:O-0005], and days until that date are now **-32 days** [calc:opp.O-0005.days_to_expected_close].

## Usage vs contract
- LIVE_DATA is the growth line at **+16.9%** [calc:usage.LIVE_DATA.yoy_pct] versus the same months last year, with no overage over the last year (**€0** [calc:usage.LIVE_DATA.est_overage_eur_12m]). Its growth supports the modest uplift on volume alone.
- Utilisation of included volume is **unknown** [calc:usage.LIVE_DATA.utilisation_recent] for LIVE_DATA, and the same on the other two lines, because no signed contract line covers these months. The uplift is therefore justified by growth, not by a measured share of entitlement. [contracts:K-0045] ⚠ *The evidence shows utilisation as unknown only for LIVE_DATA and only for some months, so the claim that it is unknown on the other two lines and for these months generally is not supported.*
- INTEGRITY is the downsell risk. It is **-6.0%** [calc:usage.INTEGRITY.yoy_pct] versus the same months last year, and it went above included volume in **1** [calc:usage.INTEGRITY.months_over_included_12m] month(s) over the last year, with estimated overage of **€90** [calc:usage.INTEGRITY.est_overage_eur_12m]. Do not assume uplift here.
- STATS_ARCHIVE is steady at **+3.4%** [calc:usage.STATS_ARCHIVE.yoy_pct] versus last year, with no overage (**€0** [calc:usage.STATS_ARCHIVE.est_overage_eur_12m]). Hold it at current terms rather than pricing it up.

## Relationship & support
- Support is quiet: **1** [calc:support.tickets_recent] ticket in the recent window against **0** [calc:support.tickets_previous] in the window before, **0** [calc:support.open_count] open now, and **0** [calc:support.p1_12m] critical-priority tickets over the last year. The average time to close recent tickets was **3 days** [calc:support.avg_resolution_days_recent].
- Satisfaction is positive over the last year, averaging **4.33** [calc:support.csat_avg_12m] from **3** [calc:support.csat_n_12m] responses. The recent score of **4** [calc:support.csat_avg_recent] rests on **1** [calc:support.csat_n_recent] response, so it is not reliable.
- Notes say commercial terms were agreed and the customer's legal team is reviewing the data-rights clause. The customer wants service to continue without interruption after the end date. That note is dated **2026-09-10** [note:N-009], **52 days** [calc:notes.latest_age_days] ago, so confirm where things stand now.
- The open renewal step is legal review of the data-rights clause, which the renewal opportunity records as its next action. [opp:O-0005]

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- Agree the interim arrangement for service after **2026-09-30** [contracts:K-0011] in writing, since the customer asked for it and no contract is in force (**no** [calc:contract.in_force]). [note:N-009]
- Get the replacement contract signed. It was due to start **2026-10-01** [contracts:K-0045] and is **31 days** [calc:contract.pending.days_past_start] past that without signature.
- Reset the renewal opportunity. It is still in **Negotiation** [opp:O-0005] and its expected close of **2026-09-30** [opp:O-0005] has passed. Clear the data-rights legal review and set a firm close date.
- Reconcile usage recorded through **2026-10** [calc:usage.LIVE_DATA.latest_month] against contract lines before discussing terms, because no signed line covers those months. [contracts:K-0045]
- Propose **€200,000** [opp:O-0005], framed on LIVE_DATA growth of **+16.9%** [calc:usage.LIVE_DATA.yoy_pct]. Hold INTEGRITY at current terms given its change of **-6.0%** [calc:usage.INTEGRITY.yoy_pct] against last year.

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today [contracts:K-0011] [contracts:K-0045]
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 [usage:U-00500]
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 [usage:U-00501]
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 [usage:U-00502]
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available [client:C007] [contracts:K-0011]
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed [opp:O-0005]

## Verification notes
19 statements checked, 19 passed, 0 removed, 1 flagged.
- ⚠ Flagged in *Usage vs contract* (not removed): The evidence shows utilisation as unknown only for LIVE_DATA and only for some months, so the claim that it is unknown on the other two lines and for these months generally is not supported.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
