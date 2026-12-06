"""Fact table: flattens every tool output into fact_id -> Fact, formats values for display, and knows which
citations are valid. The writer only ever sees fact IDs + labels + display strings; code renders numbers."""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from .models import DataIssue, Fact, ToolResult


def fmt(f: Fact) -> str:
    """Human display string for a fact value. Deterministic; the same string is stored in evidence.json."""
    v = f.value
    if v is None:
        return "unknown"
    if f.unit == "bool":
        return "yes" if v else "no"
    if f.unit in ("text", "date", "month"):
        return str(v)
    if isinstance(v, float) and math.isnan(v):
        return "unknown"
    if f.unit == "eur":
        return f"{'-' if v < 0 else ''}€{abs(v):,.0f}"
    if f.unit == "pct":
        return f"{v:+.1f}%" if abs(v) < 1000 else f"{v:+,.0f}%"
    if f.unit == "ratio":
        return f"{v * 100:.0f}%"
    if f.unit == "days":
        return f"{int(v)} days" if abs(int(v)) != 1 else f"{int(v)} day"
    if f.unit == "units":
        unit = f" {f.usage_unit}" if f.usage_unit else ""
        return f"{v:,.0f}{unit}"
    if f.unit == "score":
        return f"{v:.2f}".rstrip("0").rstrip(".")
    if f.unit == "count":
        return f"{v:,.0f}" if float(v).is_integer() else f"{v:,.1f}"
    return str(v)


@dataclass
class FactTable:
    facts: dict[str, Fact] = field(default_factory=dict)
    valid_rows: set[str] = field(default_factory=set)
    issues: list[DataIssue] = field(default_factory=list)
    tool_errors: dict[str, str] = field(default_factory=dict)

    @classmethod
    def build(cls, results: list[ToolResult]) -> FactTable:
        t = cls()
        for r in results:
            if not r.ok:
                t.tool_errors[r.tool] = r.error or "unknown error"
                continue
            for f in r.facts:
                t.facts[f.fact_id] = f
                t.valid_rows.update(f.source_rows)
            t.valid_rows.update(r.rows_used)
            t.valid_rows.update(_cites_in(r.data))
            t.issues.extend(r.issues)
        t.issues = _dedupe_issues(t.issues)
        for i in t.issues:
            t.valid_rows.update(i.row_ids)
        return t

    def display(self, fact_id: str) -> str:
        return fmt(self.facts[fact_id])

    def is_valid_citation(self, c: str) -> bool:
        if c.startswith("calc:"):
            return c[5:] in self.facts
        return c in self.valid_rows

    def listing(self, include_none: bool = True) -> list[dict]:
        """Compact list for prompts: id, label, display value, and a note when the value is unknown."""
        out = []
        for f in self.facts.values():
            if f.value is None and not include_none:
                continue
            row = {"id": f.fact_id, "label": f.label, "value": fmt(f)}
            if f.note:
                row["note"] = f.note
            out.append(row)
        return out

    def to_evidence(self) -> dict:
        return {
            "facts": {
                k: {**f.model_dump(), "display": fmt(f), "citation": f.citation}
                for k, f in self.facts.items()
            },
            "issues": [i.model_dump() for i in self.issues],
            "tool_errors": self.tool_errors,
        }


def _cites_in(obj) -> set[str]:
    out: set[str] = set()
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "cite" and isinstance(v, str):
                out.add(v)
            else:
                out |= _cites_in(v)
    elif isinstance(obj, list):
        for v in obj:
            out |= _cites_in(v)
    return out


def _dedupe_issues(issues: list[DataIssue]) -> list[DataIssue]:
    seen, out = set(), []
    for i in issues:
        key = (i.kind, i.detail)
        if key not in seen:
            seen.add(key)
            out.append(i)
    return out
