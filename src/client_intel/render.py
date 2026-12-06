"""Rendering: placeholders -> values + citations, code-built sections (snapshot, gaps & confidence,
verification notes), and confidence levels computed from data issues."""

from __future__ import annotations

from .config import AS_OF
from .facts import FactTable
from .models import Bullet, Conflict, DataIssue, Draft, ToolResult
from .verifier import PLACEHOLDER, VerificationReport

AREAS = {
    "usage_trend": "Usage",
    "contract_status": "Contract",
    "support_summary": "Support",
    "opportunities": "Pipeline",
    "meeting_notes": "Relationship (notes)",
    "whitespace": "White space",
}
ISSUE_AREA = {
    "usage": "Usage",
    "contract": "Contract",
    "support": "Support",
    "pipeline": "Pipeline",
    "relationship": "Relationship (notes)",
}
RANK = {"High": 3, "Medium": 2, "Low": 1, "Unknown": 0}


def build_row_text(results: dict[str, ToolResult], rep_context: str) -> dict[str, str]:
    """Text of citable records, used by the verifier (quotes) and the semantic check."""
    rt: dict[str, str] = {}
    for r in results.values():
        if not r.ok:
            continue
        d = r.data
        for n in d.get("notes", []):
            rt[n["cite"]] = f"{n['title']} ({n['date']}): {n['body']}"
        for key in ("open_tickets", "notable_tickets_12m", "tickets_about_products_not_held"):
            for t in d.get(key, []):
                rt[t["cite"]] = (
                    f"{t['priority']} {t['category']} ticket on {t['product_id']}, opened {t['opened']}, {t['status']}: {t['subject']}"
                )
        for key in ("open", "closed_last_12m"):
            for o in d.get(key, []):
                rt[o["cite"]] = (
                    f"{o['type']} opportunity {o.get('product_id') or ''} stage {o['stage']}, expected close {o['expected_close']}: {o['next_step']}"
                )
        for c in d.get("contracts", []):
            rt[c["cite"]] = (
                f"{c['type']} contract, status {c['status']}, {c['start']} to {c['end']}, auto-renew {c['auto_renew']}, signed {c['signed']}"
            )
        for c in d.get("candidates", []):
            rt[c["cite"]] = f"{c['product_name']}"
            for t in c.get("demand_tickets", []):
                rt.setdefault(t["cite"], t["subject"])
            for o in c.get("lost_opps", []) + c.get("open_opps", []):
                rt.setdefault(o["cite"], o.get("reason") or o.get("next_step") or "")
    if rep_context:
        rt["rep_context"] = rep_context
    return rt


def conflict_bullets(draft: Draft, checks: list[Conflict]) -> list[Bullet]:
    """Deterministic fallback: any contradicted claim the writer did not raise gets a templated bullet."""
    raised = {c for b in draft.check_before_you_go for c in b.cites}
    raised |= {p for b in draft.check_before_you_go for p in PLACEHOLDER.findall(b.text)}
    out = []
    for c in checks:
        if c.verdict != "contradicted":
            continue
        src = c.claim.source
        if src in raised and any(f in raised for f in c.fact_ids):
            continue
        who = "Your request" if src == "rep_context" else "A meeting note" + (" (dated)" if c.dated else "")
        figs = ", ".join(f"{{{{{f}}}}}" for f in c.fact_ids)
        out.append(
            Bullet(
                text=f'{who} says "{c.claim.quote}", but the data shows {figs}. Check which is right before relying on it.',
                cites=[src],
            )
        )
    return out


def render_value(text: str, facts: FactTable) -> str:
    def sub(m):
        fid = m.group(1)
        if fid not in facts.facts:
            return m.group(0)
        f = facts.facts[fid]
        return f"**{facts.display(fid)}** [{f.citation}]"

    return PLACEHOLDER.sub(sub, text)


def render_bullet(b: Bullet, facts: FactTable, flag: str | None = None) -> str:
    text = render_value(b.text, facts)
    extra = [c for c in b.cites if f"[{c}]" not in text]
    cites = " ".join(f"[{c}]" for c in dict.fromkeys(extra))
    warn = f" ⚠ *{flag}*" if flag else ""
    return f"- {text}{(' ' + cites) if cites else ''}{warn}"


def confidence(results: dict[str, ToolResult], facts: FactTable) -> dict[str, tuple[str, list[str]]]:
    """Per-area confidence from data issues + tool errors. Deterministic; same rules for every client."""
    out: dict[str, tuple[str, list[str]]] = {}
    for tool, area in AREAS.items():
        if tool not in results:
            continue
        r = results[tool]
        if not r.ok:
            out[area] = ("Low", [f"analysis unavailable: {r.error}"])
            continue
        level, why = "High", []
        for i in facts.issues:
            if area not in {ISSUE_AREA.get(a) for a in i.affects} and not (
                area == "White space" and "contract" in i.affects
            ):
                continue
            if i.kind == "no_notes":
                level, why = "Unknown", ["no meeting notes on record"]
                break
            sev = {"high": "Low", "warn": "Medium", "info": "High"}[i.severity]
            if RANK[sev] < RANK[level]:
                level = sev
            if i.severity != "info" or i.kind in ("stale_notes", "history_truncated", "duplicate_row"):
                why.append(i.kind.replace("_", " "))
        out[area] = (level, list(dict.fromkeys(why)))
    return out


def snapshot(facts: FactTable) -> str:
    """Code-rendered account table. Values in a row are followed by that row's citations (deduplicated)."""
    F = facts.facts

    def row(label, template, ids):
        ids = [i for i in ids if i in F]
        if not ids:
            return None
        vals = {i: facts.display(i) for i in ids}
        text = template.format(*[vals.get(i, "—") for i in ids])
        cites = " ".join(f"[{c}]" for c in dict.fromkeys(F[i].citation for i in ids))
        return (label, f"{text} {cites}")

    rows = [
        row("Segment / tier", "{} · {}", ["profile.segment", "profile.tier"]),
        row("Country / owner", "{} · {}", ["profile.country", "profile.account_owner"]),
        row("Customer since", "{}", ["profile.customer_since"]),
    ]
    if F.get("contract.in_force") and F["contract.in_force"].value:
        rows += [
            row(
                "Contract in force",
                "{}, {} to {}",
                ["contract.id", "contract.start_date", "contract.end_date"],
            ),
            row("Current ARR", "{}", ["contract.arr_eur"]),
            row(
                "Auto-renew / notice deadline",
                "auto-renew {} · notice by {} ({} away)",
                ["contract.auto_renew", "contract.notice_deadline", "contract.days_to_notice_deadline"],
            ),
            row("Products on contract", "{}", ["contract.products_held_count"]),
        ]
    else:
        rows += [row("Contract in force", "**none** (in force: {})", ["contract.in_force"])]
        rows += [
            row(
                "Last signed contract",
                "{}, ended {}, ARR {}",
                [
                    "contract.last_contract_id",
                    "contract.last_contract_end_date",
                    "contract.last_contract_arr_eur",
                ],
            )
        ]
    if F.get("contract.pending_count") and F["contract.pending_count"].value:
        rows += [
            row(
                "Pending (unsigned)",
                "{} contract(s), ARR {}",
                ["contract.pending_count", "contract.pending.arr_eur"],
            )
        ]
    rows += [
        row(
            "Open renewal opportunity",
            "{} ({}), {} vs current ARR",
            [
                "contract.renewal_opp.amount_eur",
                "contract.renewal_opp.stage",
                "contract.renewal_opp.vs_current_arr_pct",
            ],
        )
    ]
    rows = [r for r in rows if r]
    return "| | |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows)


def gaps_section(results: dict[str, ToolResult], facts: FactTable, conf: dict) -> str:
    lines = []
    if conf:
        overall = min(
            (lvl for lvl, _ in conf.values() if lvl != "Unknown"), key=lambda x: RANK[x], default="Unknown"
        )
        lines.append(
            f"**Overall confidence: {overall}** (lowest of the areas below; notes-only areas excluded)\n"
        )
        lines.append("| Area | Confidence | Why |\n|---|---|---|")
        for area, (lvl, why) in conf.items():
            lines.append(f"| {area} | {lvl} | {'; '.join(why) or 'no issues found'} |")
        lines.append("")
    issues: list[DataIssue] = sorted(
        facts.issues, key=lambda i: {"high": 0, "warn": 1, "info": 2}[i.severity]
    )
    for i in issues:
        rows = " ".join(f"[{r}]" for r in i.row_ids[:4])
        more = f" (+{len(i.row_ids) - 4} more)" if len(i.row_ids) > 4 else ""
        lines.append(f"- **{i.severity}** · {i.kind.replace('_', ' ')}: {i.detail} {rows}{more}")
    for tool, err in facts.tool_errors.items():
        lines.append(f"- **high** · {tool} unavailable: {err}")
    if not issues and not facts.tool_errors:
        lines.append("- No data quality issues found for this client.")
    return "\n".join(lines)


def verification_section(rep: VerificationReport) -> str:
    lines = [f"{rep.summary()}."]
    for r in rep.removed:
        lines.append(f'- Removed from *{r.where}*: "{r.text}" — {"; ".join(r.reasons)}')
    for s in rep.missing_sections:
        lines.append(f"- Required section missing from the draft: *{s}*")
    for f in rep.flags:
        lines.append(f"- ⚠ Flagged in *{f['where']}* (not removed): {f['problem']}")
    if not (rep.removed or rep.missing_sections or rep.flags):
        lines.append("- All statements passed.")
    return "\n".join(lines)


def render_markdown(
    *,
    client_id: str,
    client_name: str,
    trigger: str,
    question: str,
    model_label: str,
    draft: Draft,
    facts: FactTable,
    results: dict[str, ToolResult],
    rep: VerificationReport,
    rep_context: str,
) -> str:
    flags = {f["text"]: f["problem"] for f in rep.flags}
    conf = confidence(results, facts)
    out = [
        f"# {client_name} — {trigger.replace('_', ' ')} briefing",
        f"*As of {AS_OF.isoformat()} · client {client_id} · generated with {model_label} · verification: {rep.summary()}*",
        "",
        f"> **Rep's question:** {question}"
        + (f"  \n> **Rep's context:** {rep_context}" if rep_context else ""),
        "",
        "## Headline",
        *[render_bullet(b, facts, flags.get(b.text)) for b in draft.headline],
        "",
        "## Account snapshot",
        snapshot(facts),
        "",
    ]
    for s in draft.sections:
        body = [render_bullet(b, facts, flags.get(b.text)) for b in s.bullets] or [
            "- (nothing verifiable to report)"
        ]
        out += [f"## {s.title}", *body, ""]
    out += [
        "## Check before you go",
        *(
            [render_bullet(b, facts, flags.get(b.text)) for b in draft.check_before_you_go]
            or ["- No conflicts found between notes, your context and the data."]
        ),
        "",
    ]
    out += [
        "## Recommended next steps",
        *[render_bullet(b, facts, flags.get(b.text)) for b in draft.next_steps],
        "",
    ]
    out += ["## Data gaps & confidence", gaps_section(results, facts, conf), ""]
    out += ["## Verification notes", verification_section(rep), ""]
    if draft.appendix:
        out += [
            "## Appendix: also worth a look",
            *[render_bullet(b, facts, flags.get(b.text)) for b in draft.appendix],
            "",
        ]
    out += [
        "---",
        "*Citations: `[calc:…]` = value computed by a tool (inputs listed in evidence.json → facts); "
        "`[table:ID]` = source row in the starter data; `[rep_context]` = the rep's own request.*",
    ]
    return "\n".join(out) + "\n"
