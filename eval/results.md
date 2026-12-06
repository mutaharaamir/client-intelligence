# Eval results (case matrix)

Provider: fake (fake-deterministic)

| case | client | trigger | numbers | citations | sections | must_cite | headline | gaps | removed | flagged | tokens in/out | cost $ | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | C001 | at_risk | ✅ | ✅ | ✅ | ❌ | ❌ | – | 0 | 0 | 9567/273 |  | 0.08 |
| C001-renewal | C001 | renewal | ✅ | ✅ | ✅ | ❌ | – | – | 0 | 0 | 9569/275 |  | 0.03 |
| R3 | C003 | meeting_prep | ✅ | ✅ | ✅ | ❌ | – | – | 0 | 0 | 8458/257 |  | 0.03 |
| C003-renewal | C003 | renewal | ✅ | ✅ | ✅ | ❌ | – | – | 0 | 0 | 8559/276 |  | 0.03 |
| C007-renewal | C007 | renewal | ✅ | ✅ | ✅ | ✅ | – | ✅ | 0 | 0 | 6735/260 |  | 0.02 |
| C007-at_risk | C007 | at_risk | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 0 | 6696/259 |  | 0.02 |
| R4 | C011 | renewal | ✅ | ✅ | ✅ | ❌ | – | – | 0 | 0 | 8353/276 |  | 0.03 |
| C005-meeting_prep | C005 | meeting_prep | ✅ | ✅ | ✅ | ✅ | – | ✅ | 0 | 0 | 8109/256 |  | 0.03 |
| C004-upsell | C004 | upsell | ✅ | ✅ | ✅ | – | – | ✅ | 0 | 0 | 7433/210 |  | 0.04 |
| R2 | C002 | upsell | ✅ | ✅ | ✅ | ❌ | – | – | 0 | 0 | 9942/250 |  | 0.05 |
| R5 | C009 | upsell | ✅ | ✅ | ✅ | ✅ | – | – | 0 | 0 | 10414/250 |  | 0.06 |

## Failures and removals

- **R1** must_cite: none of ['calc:contract.renewal_opp.vs_current_arr_pct', 'calc:contract.renewal_opp.vs_current_arr_eur', 'opp:O-0001']
- **R1** headline: headline lacks any of ['high']
- **C001-renewal** must_cite: none of ['calc:contract.renewal_opp.vs_current_arr_pct', 'calc:contract.renewal_opp.vs_current_arr_eur', 'opp:O-0001']; none of ['note:N-003']
- **R3** must_cite: none of ['calc:usage.STREAM.yoy_pct']; none of ['note:N-006']; none of ['calc:contract.renewal_opp.amount_eur', 'calc:contract.renewal_opp.vs_current_arr_pct', 'opp:O-0003']
- **C003-renewal** must_cite: none of ['calc:contract.renewal_opp.vs_current_arr_pct', 'calc:contract.renewal_opp.amount_eur', 'opp:O-0003']
- **R4** must_cite: none of ['calc:contract.renewal_opp.amount_eur', 'calc:contract.renewal_opp.vs_current_arr_pct', 'opp:O-0010']
- **R2** must_cite: none of ['calc:usage.STREAM.utilisation_recent', 'calc:usage.STREAM.est_overage_eur_12m', 'calc:usage.STREAM.months_over_included_12m']
