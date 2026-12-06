"""LLM step: meeting notes -> structured claims. Claims are checked against data by comparator.py (code)."""

from __future__ import annotations

from pydantic import ValidationError

from .config import prompt
from .llm import LLM, complete_json
from .loader import Data
from .models import Claim, ToolResult


def extract_claims(llm: LLM, notes_result: ToolResult, data: Data) -> tuple[list[Claim], list, list[str]]:
    """Returns (claims, llm_responses, warnings). No notes -> no LLM call."""
    notes = notes_result.data.get("notes", []) if notes_result.ok else []
    if not notes:
        return [], [], []
    products = data["products"][["product_id", "product_name", "category"]].to_dict("records")
    payload = {
        "notes": [{k: n[k] for k in ("cite", "date", "title", "body")} for n in notes],
        "products": products,
    }
    obj, responses = complete_json(llm, "extractor", prompt("extractor"), payload)
    valid_sources = {n["cite"] for n in notes}
    valid_products = {p["product_id"] for p in products}
    claims, warnings = [], []
    for raw in obj.get("claims", []) if isinstance(obj, dict) else []:
        try:
            c = Claim(**raw)
        except ValidationError as e:
            warnings.append(f"dropped malformed claim: {e.errors()[0]['msg']}")
            continue
        if c.source not in valid_sources:
            warnings.append(f"dropped claim with unknown source {c.source!r}")
            continue
        if c.product_id and c.product_id not in valid_products:
            c.product_id = None
        body = next(n["body"] for n in notes if n["cite"] == c.source)
        if c.quote and " ".join(c.quote.split()).lower() not in " ".join(body.split()).lower():
            warnings.append(f"claim quote not found verbatim in {c.source}: {c.quote[:60]!r}")
        claims.append(c)
    return claims, responses, warnings
