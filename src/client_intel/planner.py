"""Planning: trigger config (deterministic) + one LLM call for emphasis and rep-context claims.

The config decides which tools *must* run. The LLM can only add tools from the allow-list and pick emphasis;
it can never remove a required tool.
"""

from __future__ import annotations

from pydantic import ValidationError

from .config import AS_OF, load_yaml, prompt, triggers
from .facts import FactTable
from .llm import LLM, complete_json
from .models import Claim, Plan


class UnknownTrigger(ValueError):
    pass


def static_plan(trigger: str) -> dict:
    cfg = load_yaml("triggers.yaml")
    t = triggers().get(trigger)
    if t is None:
        raise UnknownTrigger(f"unknown trigger {trigger!r}; choose one of: {', '.join(triggers())}")
    tools = list(dict.fromkeys(cfg["common_tools"] + t["required_tools"]))
    allowed = [
        x
        for x in dict.fromkeys(t.get("optional_tools", []) + cfg.get("allowed_extra_tools", []))
        if x not in tools
    ]
    return {
        "trigger": trigger,
        "question": t["question"],
        "required_tools": tools,
        "allowed_extra_tools": allowed,
        "sections": t["sections"] + cfg["common_sections"],
        "trigger_sections": [s["title"] for s in t["sections"]],
        "emphasis": t["emphasis"],
        "key_questions": t["key_questions"],
    }


def llm_plan(
    llm: LLM, sp: dict, facts: FactTable, rep_context: str, n_note_claims: int
) -> tuple[Plan, list, list[str]]:
    payload = {
        "as_of": AS_OF.isoformat(),
        "trigger": sp["trigger"],
        "question": sp["question"],
        "rep_context": rep_context or "",
        "emphasis": sp["emphasis"],
        "key_questions": sp["key_questions"],
        "facts": facts.listing(include_none=False),
        "data_issues": [f"{i.kind}: {i.detail}" for i in facts.issues],
        "note_claims_count": n_note_claims,
        "available_extra_tools": sp["allowed_extra_tools"],
        "tools_already_run": sp["required_tools"],
    }
    obj, responses = complete_json(llm, "planner", prompt("planner"), payload, max_tokens=4000)
    warnings = []
    claims = []
    for raw in obj.get("rep_claims", []) if isinstance(obj, dict) else []:
        try:
            c = Claim(**{**raw, "source": "rep_context"})
            claims.append(c)
        except ValidationError:
            warnings.append("dropped malformed rep claim")
    extra = [t for t in obj.get("extra_tools", []) if t in sp["allowed_extra_tools"]]
    dropped = [t for t in obj.get("extra_tools", []) if t not in sp["allowed_extra_tools"]]
    if dropped:
        warnings.append(f"ignored tools not on the allow-list: {dropped}")
    plan = Plan(
        focus=str(obj.get("focus", "")),
        lead_findings=[str(x) for x in obj.get("lead_findings", [])][:4],
        rep_claims=claims,
        extra_tools=extra,
    )
    return plan, responses, warnings
