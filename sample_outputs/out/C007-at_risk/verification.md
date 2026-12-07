# Verification report: Varrow Racing Authority — at risk
*As of 2026-11-01 · client C007 · companion to briefing.md*

## Checks on the briefing
Removed statements never reach the briefing. Flagged statements stay in it, marked ⚠; the reasons are below.

21 statements checked, 18 passed, 3 removed, 1 flagged.

- Removed from *Headline*: "Usage is not the problem: LIVE_DATA is up {{usage.LIVE_DATA.yoy_pct}} year on year, STATS_ARCHIVE {{usage.STATS_ARCHIVE.yoy_pct}}, INTEGRITY {{usage.INTEGRITY.yoy_pct}}. The job is to get the signature before the +5.8% uplift or the uncovered usage turns into a dispute." — number(s) not from a fact: +5.8%
- Removed from *Risk assessment*: "No competitor is mentioned in any record, and no tickets were opened about products not held." — no citation
- Removed from *Usage trend*: "Utilisation can't be quoted: included volume is unknown for months with no signed contract line covering them, which is now the case." — no citation
- ⚠ Flagged in *Also worth a look* (not removed): The evidence is a single pending contract; nothing supports 'all three products' usage or uncovered service.

## Data gaps & confidence
**Overall confidence: Low** (lowest of the areas below; notes-only areas excluded)

| Area | Confidence | Why |
|---|---|---|
| Usage | Low | usage without contract |
| Contract | Low | history truncated; no contract in force; usage without contract |
| Support | High | no issues found |
| Pipeline | High | no issues found |
| Relationship (notes) | High | no issues found |

- **high** · no contract in force: No signed contract covers today `contracts:K-0011` `contracts:K-0045`
- **high** · usage without contract: INTEGRITY: usage recorded with no contract line covering 2026-10 `usage:U-00500`
- **high** · usage without contract: LIVE_DATA: usage recorded with no contract line covering 2026-10 `usage:U-00501`
- **high** · usage without contract: STATS_ARCHIVE: usage recorded with no contract line covering 2026-10 `usage:U-00502`
- **info** · history truncated: customer since 2021-10-01 but earliest contract on file starts 2024-10-01; earlier contract history not available `client:C007` `contracts:K-0011`
- **info** · overdue opportunity: O-0005 still Negotiation but expected close date passed `opp:O-0005`
