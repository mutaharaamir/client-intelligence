"""Rendering: placeholders -> values + citations, code-built sections (snapshot, sources), confidence levels
computed from data issues, and the separate verification report (verification.md). That report holds the
ancillary detail, so the briefing itself stays rep-facing: what the verifier removed or flagged, and the
data gaps & confidence section.

Citations in the briefing are numbered markers ([1], [2], ...) assigned in order of first appearance; the same
source always gets the same number. The Sources section at the end maps each number to its citation
(`calc:<fact_id>` or `table:ID`), and the same map is saved in evidence.json under "sources".
"""

from __future__ import annotations

from collections.abc import Callable, Iterable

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


SOURCE_KIND = {
    "client": "Client record",
    "product": "Product",
    "contracts": "Contract",
    "line": "Contract line",
    "usage": "Monthly usage row",
    "ticket": "Support ticket",
    "opp": "CRM opportunity",
    "note": "Meeting note",
}


def _cell(s: str) -> str:
    return " ".join(str(s).split()).replace("|", "\\|")


class Citations:
    """Numbers citations in order of first appearance and builds the Sources section.

    Call `mark()` in the same order the briefing is assembled, so [1] is the first source a reader meets.
    """

    def __init__(self, facts: FactTable, row_text: dict[str, str]):
        self.facts = facts
        self.row_text = row_text
        self.order: dict[str, int] = {}

    def mark(self, cite: str) -> str:
        n = self.order.setdefault(cite, len(self.order) + 1)
        return f"[{n}]"

    def marks(self, cites: Iterable[str]) -> str:
        return "".join(self.mark(c) for c in dict.fromkeys(cites))

    def describe(self, cite: str) -> str:
        if cite == "rep_context":
            return "The rep's context in the request"
        table = cite.split(":", 1)[0]
        kind = SOURCE_KIND.get(table, table)
        text = " ".join(self.row_text.get(cite, "").split())
        if not text:
            return kind
        if table == "note":
            return f"{kind}: {text.split('): ', 1)[0]})" if "): " in text else f"{kind}: {text[:120]}"
        if table == "product":
            return f"{kind}: {text}"
        return text if len(text) <= 160 else text[:157] + "…"

    def entries(self) -> list[dict]:
        out = []
        for cite, n in self.order.items():
            e = {"n": n, "cite": cite, "value": None, "description": self.describe(cite), "input_rows": []}
            fid = cite.removeprefix("calc:")
            if cite.startswith("calc:") and fid in self.facts.facts:
                f = self.facts.facts[fid]
                e.update(value=self.facts.display(fid), description=f.label, input_rows=list(f.source_rows))
            out.append(e)
        return out

    def section(self) -> str:
        entries = self.entries()
        if not entries:
            return "- No sources cited."
        lines = [
            "*`calc:` sources are values computed by a tool; their input rows are listed here and in full in "
            "evidence.json → facts. Other sources are rows in the starter data.*",
            "",
            "| # | Source | Value | What it is | Input rows |",
            "|---|---|---|---|---|",
        ]
        for e in entries:
            rows = e["input_rows"]
            inputs = ", ".join(rows[:3]) + (f" +{len(rows) - 3} more" if len(rows) > 3 else "")
            lines.append(
                f"| {e['n']} | `{e['cite']}` | {_cell(e['value'] or '')} | {_cell(e['description'])} | {_cell(inputs)} |"
            )
        return "\n".join(lines)


def render_value(text: str, facts: FactTable, mark: Callable[[str], str] | None = None) -> str:
    """Substitute {{fact_id}} with the bold display value and its citation.

    With `mark` (the briefing), the citation is a numbered marker. Without it (the semantic check's input),
    the raw citation is shown inline so the checker can see which fact backs the value.
    """

    def sub(m):
        fid = m.group(1)
        if fid not in facts.facts:
            return m.group(0)
        f = facts.facts[fid]
        cite = mark(f.citation) if mark else f"[{f.citation}]"
        return f"**{facts.display(fid)}** {cite}"

    return PLACEHOLDER.sub(sub, text)


def render_bullet(b: Bullet, facts: FactTable, cit: Citations, flag: str | None = None) -> str:
    text = render_value(b.text, facts, cit.mark)
    in_text = {facts.facts[p].citation for p in PLACEHOLDER.findall(b.text) if p in facts.facts}
    cites = cit.marks(c for c in b.cites if c not in in_text)
    warn = " ⚠" if flag else ""  # the reason is in verification.md (and on hover in the web page)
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


def snapshot(facts: FactTable, cit: Citations) -> str:
    """Code-rendered account table. Values in a row are followed by that row's citation markers (deduplicated)."""
    F = facts.facts

    def row(label, template, ids):
        ids = [i for i in ids if i in F]
        if not ids:
            return None
        vals = {i: facts.display(i) for i in ids}
        text = template.format(*[vals.get(i, "—") for i in ids])
        cites = cit.marks(F[i].citation for i in ids)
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
            )
            if "contract.days_to_notice_deadline" in F
            else row(
                "Auto-renew / notice deadline",
                "auto-renew {} · notice by {} (**passed** {} ago)",
                ["contract.auto_renew", "contract.notice_deadline", "contract.days_since_notice_deadline"],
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


def overall_confidence(conf: dict) -> str:
    """Lowest area level, ignoring Unknown (notes-only areas)."""
    return min(
        (lvl for lvl, _ in conf.values() if lvl != "Unknown"), key=lambda x: RANK[x], default="Unknown"
    )


def _code_ids(ids: Iterable[str]) -> str:
    return " ".join(f"`{i}`" for i in dict.fromkeys(ids))


def gaps_section(facts: FactTable, conf: dict, marks: Callable[[Iterable[str]], str] = _code_ids) -> str:
    """Data gaps & confidence: per-area levels and every data issue with its source rows."""
    lines = []
    if conf:
        overall = overall_confidence(conf)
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
        rows = marks(i.row_ids[:4])
        more = f" (+{len(i.row_ids) - 4} more)" if len(i.row_ids) > 4 else ""
        lines.append(f"- **{i.severity}** · {i.kind.replace('_', ' ')}: {i.detail} {rows}{more}")
    for tool, err in facts.tool_errors.items():
        lines.append(f"- **high** · {tool} unavailable: {err}")
    if not issues and not facts.tool_errors:
        lines.append("- No data quality issues found for this client.")
    return "\n".join(lines)


def render_verification(
    client_name: str,
    client_id: str,
    trigger: str,
    rep: VerificationReport,
    results: dict[str, ToolResult] | None = None,
    facts: FactTable | None = None,
) -> str:
    """verification.md: the ancillary detail kept out of the rep-facing briefing. What the verifier removed or
    flagged, then (when facts are given) the data gaps & confidence section, citing source rows by ID."""
    lines = [
        f"# Verification report: {client_name} — {trigger.replace('_', ' ')}",
        f"*As of {AS_OF.isoformat()} · client {client_id} · companion to briefing.md*",
        "",
        "## Checks on the briefing",
        "Removed statements never reach the briefing. Flagged statements stay in it, marked ⚠; the reasons are below.",
        "",
        f"{rep.summary()}.",
        "",
    ]
    for r in rep.removed:
        lines.append(f'- Removed from *{r.where}*: "{r.text}" — {"; ".join(r.reasons)}')
    for s in rep.missing_sections:
        lines.append(f"- Required section missing from the draft: *{s}*")
    for f in rep.flags:
        lines.append(f"- ⚠ Flagged in *{f['where']}* (not removed): {f['problem']}")
    for f in rep.flags_ignored:
        lines.append(f"- Ignored a checker flag in *{f['where']}* that contradicted itself: {f['problem']}")
    if not (rep.removed or rep.missing_sections or rep.flags):
        lines.append("- All statements passed.")
    if facts is not None:
        lines += ["", "## Data gaps & confidence", gaps_section(facts, confidence(results or {}, facts))]
    return "\n".join(lines) + "\n"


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
    row_text: dict[str, str],
) -> tuple[str, list[dict], list[str]]:
    """Returns (markdown, sources, flag_reasons). Sections are assembled in reading order so citation numbers
    follow first appearance. flag_reasons holds the semantic check's reason for each ⚠ in the order the marks
    appear, so a viewer can show it on hover."""
    all_flags = {f["text"]: f["problem"] for f in rep.flags}
    flag_reasons: list[str] = []

    class _Flags:  # records each reason as its bullet is rendered, keeping reading order
        def get(self, text: str) -> str | None:
            reason = all_flags.get(text)
            if reason:
                flag_reasons.append(reason)
            return reason

    flags = _Flags()
    cit = Citations(facts, row_text)
    conf = confidence(results, facts)
    out = [
        f"# {client_name} — {trigger.replace('_', ' ')} briefing",
        f"*As of {AS_OF.isoformat()} · client {client_id} · generated with {model_label} · verification: {rep.summary()} · data confidence: {overall_confidence(conf)} (details in verification.md)*",
        "",
        f"> **Rep's question:** {question}"
        + (f"  \n> **Rep's context:** {rep_context}" if rep_context else ""),
        "",
        "## Headline",
        *[render_bullet(b, facts, cit, flags.get(b.text)) for b in draft.headline],
        "",
        "## Account snapshot",
        snapshot(facts, cit),
        "",
    ]
    for s in draft.sections:
        body = [render_bullet(b, facts, cit, flags.get(b.text)) for b in s.bullets] or [
            "- (nothing verifiable to report)"
        ]
        out += [f"## {s.title}", *body, ""]
    out += [
        "## Check before you go",
        *(
            [render_bullet(b, facts, cit, flags.get(b.text)) for b in draft.check_before_you_go]
            or ["- No conflicts found between notes, your context and the data."]
        ),
        "",
    ]
    out += [
        "## Recommended next steps",
        *[render_bullet(b, facts, cit, flags.get(b.text)) for b in draft.next_steps],
        "",
    ]
    if draft.appendix:
        out += [
            "## Appendix: also worth a look",
            *[render_bullet(b, facts, cit, flags.get(b.text)) for b in draft.appendix],
            "",
        ]
    out += ["## Sources", cit.section(), ""]
    out += [
        "---",
        "*Citations: `[n]` refers to entry n under Sources. Numbers follow first appearance, and the same "
        "source always has the same number.*",
    ]
    return "\n".join(out) + "\n", cit.entries(), flag_reasons
