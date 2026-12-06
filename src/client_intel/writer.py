"""LLM step: write the briefing as structured JSON with {{fact_id}} placeholders and row citations."""

from __future__ import annotations

from pydantic import ValidationError

from .config import AS_OF, prompt
from .facts import FactTable
from .llm import LLM, complete_json
from .models import Conflict, Draft, Plan, ToolResult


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
) -> tuple[Draft, list]:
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
    try:
        draft = Draft(**obj)
    except ValidationError as e:
        # Keep what validates section by section rather than discarding the whole draft.
        draft = Draft()
        for key in ("headline", "check_before_you_go", "next_steps", "appendix", "sections"):
            try:
                setattr(draft, key, Draft(**{key: obj.get(key, [])}).__getattribute__(key))
            except (ValidationError, AttributeError):
                pass
        if not any([draft.headline, draft.sections]):
            raise ValueError(f"writer output did not match the schema: {e.errors()[:2]}") from e
    return draft, responses
