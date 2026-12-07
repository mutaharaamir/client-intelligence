# Halden Bet — at risk briefing
*As of 2026-11-01 · client C001 · generated with openai (deepseek-chat) via https://api.deepseek.com · verification: 21 statements checked, 20 passed, 1 removed, 1 flagged*

> **Rep's question:** Is this account at risk, why, and what should I do?  
> **Rep's context:** Usage feels down and they have been complaining.

## Headline
- High risk. The open renewal sits at **-28.0%** [calc:contract.renewal_opp.vs_current_arr_pct] against current ARR (**-€210,500** [calc:contract.renewal_opp.vs_current_arr_eur]), the notice deadline is **31 days** [calc:contract.days_to_notice_deadline] away on **2026-12-02** [calc:contract.notice_deadline], and the account auto-renews unless notice is given. [opp:O-0001]
- Hard data backs the churn story: ODDS_LIVE usage is **-40.0%** [calc:usage.ODDS_LIVE.yoy_pct] year on year, LIVE_DATA **-36.3%** [calc:usage.LIVE_DATA.yoy_pct], and support has deteriorated — **7** [calc:support.tickets_recent] tickets in the recent window versus **2** [calc:support.tickets_previous] before, with **4** [calc:support.p1_recent] P1s and average CSAT of **1.25** [calc:support.csat_avg_recent].
- Retention lever is scope, not the whole book: ODDS_PRE is essentially flat (**-1.2%** [calc:usage.ODDS_PRE.yoy_pct]) and up **+24.2%** [calc:usage.ODDS_PRE.vs_prev_pct] on the prior quarter at **85%** [calc:usage.ODDS_PRE.utilisation_recent] utilisation, so fight to keep pre-match and live data while repricing the in-play odds line.

## Account snapshot
| | |
|---|---|
| Segment / tier | Sportsbook · Strategic [client:C001] |
| Country / owner | GB · Maya Lindgren [client:C001] |
| Customer since | 2021-02-01 [client:C001] |
| Contract in force | K-0002, 2025-02-01 to 2027-01-31 [contracts:K-0002] |
| Current ARR | €752,000 [contracts:K-0002] |
| Auto-renew / notice deadline | auto-renew yes · notice by 2026-12-02 (31 days away) [contracts:K-0002] [calc:contract.notice_deadline] [calc:contract.days_to_notice_deadline] |
| Products on contract | 4 [calc:contract.products_held_count] |
| Open renewal opportunity | €541,500 (Negotiation), -28.0% vs current ARR [opp:O-0001] [calc:contract.renewal_opp.vs_current_arr_pct] |

## Risk assessment
- Risk level: high. The renewal in Negotiation is proposed at **€541,500** [opp:O-0001], below current ARR of **€752,000** [contracts:K-0002], and the client's own next step is a request for reduced in-play scope.
- Contract **K-0002** [contracts:K-0002] ends **2027-01-31** [contracts:K-0002] (**91 days** [calc:contract.days_to_end]) and auto-renews unless notice is given by **2026-12-02** [calc:contract.notice_deadline] — the drop has to be arrested before that date, not at end of term.
- Notes name a competitor: head of trading says they have been trialling another in-play odds supplier for two leagues since the summer. That is a note claim, not something the data can confirm. [note:N-003]
- The last renewal grew ARR (**+8.7%** [calc:contract.arr_change_pct_last_renewal] over the previous contract), so a cut back now would reverse the account's trajectory. [contracts:K-0001]

## Usage trend
- Real-time products are where the decline is: ODDS_LIVE down **-40.0%** [calc:usage.ODDS_LIVE.yoy_pct] year on year and LIVE_DATA down **-36.3%** [calc:usage.LIVE_DATA.yoy_pct] against the same months last year.
- Both are well under their included volume — ODDS_LIVE at **58%** [calc:usage.ODDS_LIVE.utilisation_recent] and LIVE_DATA at **59%** [calc:usage.LIVE_DATA.utilisation_recent] — so the client is paying for headroom it isn't using, which is exactly the argument procurement will use to cut scope.
- Pre-match is stable-to-growing: ODDS_PRE is **-1.2%** [calc:usage.ODDS_PRE.yoy_pct] year on year and **+24.2%** [calc:usage.ODDS_PRE.vs_prev_pct] versus the previous window, running at **85%** [calc:usage.ODDS_PRE.utilisation_recent] utilisation with no months over included volume.
- STREAM is only modestly down (**-9.7%** [calc:usage.STREAM.yoy_pct] year on year, **+23.2%** [calc:usage.STREAM.vs_prev_pct] sequentially) at **56%** [calc:usage.STREAM.utilisation_recent] utilisation — low churn risk on its own.

## Support & relationship
- Ticket volume exploded: **7** [calc:support.tickets_recent] opened in the recent window versus **2** [calc:support.tickets_previous] in the window before (**+250.0%** [calc:support.tickets_change_pct]), including **4** [calc:support.p1_recent] P1s, weighted to latency.
- CSAT has collapsed: **1.25** [calc:support.csat_avg_recent] average across the recent window against **2.22** [calc:support.csat_avg_12m] over the last year — the low scores come from the in-play incidents. [ticket:T-0269] [ticket:T-0255] [ticket:T-0249]
- **2** [calc:support.open_count] tickets are still open, including a P1 in-play latency spike on ODDS_LIVE and a data accuracy issue on LIVE_DATA — these are live, unresolved proof points the client will raise. [ticket:T-0284] [ticket:T-0279]

## Check before you go
- Your gut says usage feels down. It is down hard on real-time (ODDS_LIVE **-40.0%** [calc:usage.ODDS_LIVE.yoy_pct], LIVE_DATA **-36.3%** [calc:usage.LIVE_DATA.yoy_pct]) but roughly flat on pre-match (**-1.2%** [calc:usage.ODDS_PRE.yoy_pct]) — don't concede the whole book on the strength of the in-play dip. [rep_context]

## Recommended next steps
- Before anything else, get sign-off on a retained-scope option that keeps ODDS_PRE and LIVE_DATA intact and reprices ODDS_LIVE to a realistic committed volume — the client is already asking for exactly that, so land our version of it ahead of **2026-12-02** [calc:contract.notice_deadline]. [opp:O-0001] [note:N-003] ⚠ *The cited records say the client is asking for reduced in-play scope, not a retained-scope option keeping ODDS_PRE and LIVE_DATA intact and repricing ODDS_LIVE.*
- Escalate the open P1 in-play latency ticket and the open LIVE_DATA data accuracy ticket to a named engineer with a written fix date, and send the client the incident summary they asked for in June. [ticket:T-0284] [ticket:T-0279] [note:N-002]
- Re-run the service-credit conversation the client requested in June; nothing on record shows it was closed out, and it is cheap goodwill ahead of negotiation. [note:N-002]
- Quantify the switching risk in the room: ask directly how far the rival supplier trial has gone, on which leagues, and what it would take to keep those leagues — the note only says two leagues, no commercial detail. [note:N-003]
- Target the renewal opportunity to close well before **2027-01-15** [opp:O-0001] (**75 days** [calc:opp.O-0001.days_to_expected_close] out) so a signed order is in hand before the notice clock runs down.

## Data gaps & confidence
**Overall confidence: High** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | High | no issues found |
| Contract | High | history truncated |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **info** · history truncated: customer since 2021-02-01 but earliest contract on file starts 2023-02-01; earlier contract history not available [client:C001] [contracts:K-0001]

## Verification notes
21 statements checked, 20 passed, 1 removed, 1 flagged.
- Removed from *Support & relationship*: "Notes say the tone was noticeably cooler in the June service call and that the client asked for a written explanation and service credits. Notes also claim they remain positive on live data and pre-match — treat that as the 25-day-old view it is." — number(s) not from a fact: 25
- ⚠ Flagged in *Recommended next steps* (not removed): The cited records say the client is asking for reduced in-play scope, not a retained-scope option keeping ODDS_PRE and LIVE_DATA intact and repricing ODDS_LIVE.

---
*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); `[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*
