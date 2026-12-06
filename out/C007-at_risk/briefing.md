# Varrow Racing Authority — at risk briefing
*As of 2026-11-01 · client C007 · generated with claude_cli (haiku) · verification: 22 statements checked, 21 passed, 1 removed, 1 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?

## Headline
- Risk level: high. The driver is a commercial lapse, not product dissatisfaction. No signed contract is in force today, the last one ended **32 days** [calc:contract.days_since_last_contract_end] ago, and usage continues without contract cover.
- The **€200,000** [contracts:K-0045] renewal is stalled in Negotiation. Its start date, **2026-10-01** [contracts:K-0045], passed **31 days** [calc:contract.pending.days_past_start] ago with no signature, and the expected close was **2026-09-30** [opp:O-0005].
- Act this week: secure signature on the pending contract with a dated plan, and find out why INTEGRITY usage is falling, at **-6.0%** [calc:usage.INTEGRITY.yoy_pct] year on year, before it turns into churn.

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

## Risk assessment
- The strongest signal is the lapse. A signed contract in force today: **no** [calc:contract.in_force]. The last one, **K-0011** [contracts:K-0011], ended **2026-09-30** [contracts:K-0011] at **€189,000** [contracts:K-0011] ARR.
- The data shows no contract line covering the current period, and the pending contract is unsigned. Included volume is therefore unknown (**unknown** [calc:usage.INTEGRITY.utilisation_recent] for INTEGRITY), so the exposure is live, not just paperwork. [contracts:K-0045]
- The renewal uplift is **+5.8%** [calc:contract.renewal_opp.vs_current_arr_pct] (**€11,000** [calc:contract.renewal_opp.vs_current_arr_eur]) over current ARR. A change that small makes price an unlikely cause of the delay. The open item is the data-rights clause under legal review. [opp:O-0005]
- Notes say the renewal terms were agreed commercially and the client's legal team is reviewing the data-rights clause. The client asked for uninterrupted service after the current end date, and Tomas was to confirm an interim arrangement. These are the notes' claims, not confirmed by the data. [note:N-009]

## Usage trend
- INTEGRITY is the product to probe: **-6.0%** [calc:usage.INTEGRITY.yoy_pct] year on year, with **640 matches monitored** [calc:usage.INTEGRITY.recent_units] in the recent window against **681 matches monitored** [calc:usage.INTEGRITY.last_year_units] in the same months last year.
- INTEGRITY's rise of **+17.6%** [calc:usage.INTEGRITY.vs_prev_pct] against the window before is seasonal and should not be read as recovery.
- LIVE_DATA is the healthiest product, up **+16.9%** [calc:usage.LIVE_DATA.yoy_pct] year on year to **9,504 API calls (thousands)** [calc:usage.LIVE_DATA.recent_units] in the recent window. It is not a source of risk.
- STATS_ARCHIVE is broadly flat, at **+3.4%** [calc:usage.STATS_ARCHIVE.yoy_pct] year on year.
- Over the last year INTEGRITY exceeded included volume in **1** [calc:usage.INTEGRITY.months_over_included_12m] month, an estimated overage of **€90** [calc:usage.INTEGRITY.est_overage_eur_12m]. That is too small to explain the risk.

## Support & relationship
- Support is quiet. There were **1** [calc:support.tickets_recent] tickets in the recent window, **0** [calc:support.tickets_previous] in the window before, and **0** [calc:support.open_count] are open. Critical tickets in the recent window: **0** [calc:support.p1_recent].
- Do not read silence as health. The recent CSAT of **4** [calc:support.csat_avg_recent] rests on **1** [calc:support.csat_n_recent] response. Over the last year the average is **4.33** [calc:support.csat_avg_12m] across **3** [calc:support.csat_n_12m] responses, which is also a small sample.
- The tone of the latest meeting note is cooperative. Notes say the client wants service to continue without interruption while the review completes. [note:N-009]
- The one recent ticket closed in **3 days** [calc:support.avg_resolution_days_recent], so service issues are not the source of the lapse. ⚠ *The claim that service issues are not the source of the lapse rests on a single recent ticket's resolution time, which does not establish that service was not a factor.*

## Check before you go
- No conflicts found between notes, your context and the data.

## Recommended next steps
- This week, get a signed pending contract or a dated signing plan from Varrow's legal counsel. Its start date passed **31 days** [calc:contract.pending.days_past_start] ago, and it is **€200,000** [contracts:K-0045] ARR.
- Confirm the interim arrangement the client asked for, and put in writing that service continues while the data-rights review completes. The note assigned this action to Tomas, and the data shows no contract covering the current period. [note:N-009] [contracts:K-0045]
- Ask the client's head of data why INTEGRITY usage is **-6.0%** [calc:usage.INTEGRITY.yoy_pct] year on year, and whether a planned change in use explains it.
- Find out where the data-rights review stands. The renewal opportunity still shows Negotiation, with an expected close of **2026-09-30** [opp:O-0005], so set a new dated close.
- Log the outcome of the next call. The latest meeting note is **52 days** [calc:notes.latest_age_days] old, so the account record needs a fresh entry. [note:N-009]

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
22 statements checked, 21 passed, 1 removed, 1 flagged.
- Removed from *Risk assessment*: "No competitor mentions or open tickets appear in the record, so there is no evidence of a competing move. The risk rests on the commercial timeline." — no citation
- ⚠ Flagged in *Support & relationship* (not removed): The claim that service issues are not the source of the lapse rests on a single recent ticket's resolution time, which does not establish that service was not a factor.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
