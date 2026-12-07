"""LLM step: write the briefing as structured JSON with {{fact_id}} placeholders and row citations."""

from __future__ import annotations

from pydantic import ValidationError

from .config import AS_OF, prompt
from .facts import FactTable
from .llm import LLM, complete_json
from .models import Bullet, Conflict, Draft, Plan, Section, ToolResult


def build_records(results: dict[str, ToolResult]) -> dict:
    """Non-numeric records the writer may cite (trimmed to what a one-page briefing can use)."""

    def data(name):
        r = results.get(name)
        return r.data if r and r.ok else {}

    c, s, o, n, w = (
        data(x)
        for x in ("contract_status", "support_summary", "opportunities", "meeting_notes", "whitespace")
    )
    rec = {
        "contracts": c.get("contracts", []),
        "current_contract_lines": c.get("current_lines", []),
        "open_tickets": s.get("open_tickets", []),
        "notable_tickets_last_12_months": s.get("notable_tickets_12m", []),
        "tickets_about_products_not_held": s.get("tickets_about_products_not_held", []),
        "open_opportunities": o.get("open", []),
        "closed_opportunities_last_12_months": o.get("closed_last_12m", []),
        "meeting_notes": n.get("notes", []),
        "usage_summary": data("usage_trend").get("summary", []),
    }
    if w:
        rec["white_space"] = {
            "segment": w.get("segment"),
            "held_products": w.get("held_products"),
            "scoring_method": w.get("method"),
            "candidates": w.get("candidates", [])[:5],
        }
    return rec


def write_draft(
    llm: LLM,
    sp: dict,
    plan: Plan,
    facts: FactTable,
    results: dict[str, ToolResult],
    checks: list[Conflict],
    rep_context: str,
) -> tuple[Draft, list, list[str]]:
    payload = {
        "as_of": AS_OF.isoformat(),
        "trigger": sp["trigger"],
        "question": sp["question"],
        "emphasis": sp["emphasis"],
        "key_questions": sp["key_questions"],
        "sections": [s for s in sp["sections"] if s["title"] in sp["trigger_sections"]],
        "rep_context": rep_context or "",
        "plan": plan.model_dump(exclude={"rep_claims"}),
        "facts": facts.listing(),
        "records": build_records(results),
        "claim_checks": [
            {
                "source": c.claim.source,
                "quote": c.claim.quote,
                "topic": c.claim.topic,
                "verdict": c.verdict,
                "fact_ids": c.fact_ids,
                "explanation": c.explanation,
                "dated": c.dated,
            }
            for c in checks
        ],
        "data_issues": [f"{i.kind}: {i.detail}" for i in facts.issues],
    }
    obj, responses = complete_json(llm, "writer", prompt("writer"), payload, max_tokens=8000)
    draft, dropped = salvage_draft(obj)
    if not any([draft.headline, draft.sections]):
        raise ValueError(f"writer output had no usable headline or sections; dropped: {dropped[:3]}")
    return draft, responses, dropped


BULLET_KEYS = ("headline", "check_before_you_go", "next_steps", "appendix")


def _bullet(item) -> Bullet | None:
    """Validate one bullet. Format repairs only (a bare string becomes a bullet with no citations, a single
    citation string becomes a list); the verifier still checks every bullet that comes out of here."""
    if isinstance(item, str):
        item = {"text": item}
    if isinstance(item, dict) and isinstance(item.get("cites"), str):
        item = {**item, "cites": [item["cites"]]}
    try:
        return Bullet(**item) if isinstance(item, dict) else None
    except ValidationError:
        return None


def salvage_draft(obj) -> tuple[Draft, list[str]]:
    """Turn the writer's reply into a Draft, keeping every bullet that validates.

    A reply that validates as a whole is used as is. Otherwise each section and each bullet is validated on
    its own, so one malformed bullet costs that bullet, not the whole list it sits in. Returns the draft and
    a description of everything dropped, which the orchestrator reports in verification.md."""
    if not isinstance(obj, dict):
        return Draft(), [f"reply was a {type(obj).__name__}, not a JSON object"]
    try:
        return Draft(**obj), []
    except ValidationError:
        pass
    draft, dropped = Draft(), []

    def bullets(items, where: str) -> list[Bullet]:
        if not isinstance(items, list):
            dropped.append(f"{where}: expected a list of bullets, got {type(items).__name__}")
            return []
        out = []
        for i, item in enumerate(items):
            b = _bullet(item)
            if b is None:
                dropped.append(f"{where}, item {i + 1}: malformed bullet {str(item)[:120]!r}")
            else:
                out.append(b)
        return out

    for key in BULLET_KEYS:
        if key in obj:
            setattr(draft, key, bullets(obj[key], key))
    sections = obj.get("sections", [])
    if not isinstance(sections, list):
        dropped.append(f"sections: expected a list, got {type(sections).__name__}")
        sections = []
    for i, sec in enumerate(sections):
        title = sec.get("title") if isinstance(sec, dict) else None
        if not isinstance(title, str) or not title.strip():
            dropped.append(f"sections, item {i + 1}: section without a title {str(sec)[:120]!r}")
            continue
        draft.sections.append(Section(title=title, bullets=bullets(sec.get("bullets", []), title)))
    return draft, dropped
