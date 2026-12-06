"""Pydantic models for everything that crosses a stage boundary."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

FactValue = float | int | str | bool | None
Unit = Literal["eur", "pct", "count", "days", "date", "month", "ratio", "units", "score", "text", "bool"]


class Fact(BaseModel):
    """One number (or value) computed by a deterministic tool.

    `fact_id` is globally unique within a run, e.g. `usage.ODDS_LIVE.yoy_pct`.
    `source_rows` lists the starter-pack rows it came from, e.g. `usage:U-nnnnn`.
    `derived` is False only when the value is copied verbatim from a single source row.
    """

    fact_id: str
    value: FactValue
    unit: Unit
    label: str
    source_rows: list[str] = Field(default_factory=list)
    derived: bool = True
    usage_unit: str | None = None  # product usage unit when unit == "units"
    note: str | None = None  # why value is None, or a caveat

    @property
    def citation(self) -> str:
        if not self.derived and len(self.source_rows) == 1:
            return self.source_rows[0]
        return f"calc:{self.fact_id}"


class DataIssue(BaseModel):
    """A data quality finding. Collected by the loader (cleaning) and the data_quality tool."""

    client_id: str | None
    kind: str  # duplicate_row | key_conflict | missing_month | short_history | no_contract_in_force | ...
    table: str
    detail: str
    row_ids: list[str] = Field(default_factory=list)
    severity: Literal["info", "warn", "high"] = "warn"
    affects: list[str] = Field(default_factory=list)  # briefing areas: usage, contract, support, ...


class ToolResult(BaseModel):
    tool: str
    client_id: str
    ok: bool = True
    error: str | None = None
    facts: list[Fact] = Field(default_factory=list)
    data: dict[str, Any] = Field(default_factory=dict)  # structured, non-numeric payload (lists, text)
    rows_used: list[str] = Field(default_factory=list)
    issues: list[DataIssue] = Field(default_factory=list)


class Claim(BaseModel):
    """A checkable statement extracted from a meeting note or from the rep's context."""

    source: str  # e.g. "note:N-nnn" or "rep_context"
    topic: Literal["usage", "contract", "support", "competitor", "intent", "relationship", "other"]
    product_id: str | None = None
    direction: Literal["up", "down", "flat"] | None = None
    stated_magnitude_pct: float | None = None
    quote: str


class Conflict(BaseModel):
    """Result of checking one claim against the facts (deterministic, see comparator.py)."""

    claim: Claim
    fact_ids: list[str] = Field(default_factory=list)
    verdict: Literal["contradicted", "supported", "partly_supported", "uncheckable"]
    explanation: str
    dated: bool = False


class Bullet(BaseModel):
    text: str
    cites: list[str] = Field(default_factory=list)


class Section(BaseModel):
    title: str
    bullets: list[Bullet] = Field(default_factory=list)


class Draft(BaseModel):
    """Writer output. Numbers appear only as {{fact_id}} placeholders inside bullet text."""

    headline: list[Bullet] = Field(default_factory=list)
    sections: list[Section] = Field(default_factory=list)
    check_before_you_go: list[Bullet] = Field(default_factory=list)
    next_steps: list[Bullet] = Field(default_factory=list)
    appendix: list[Bullet] = Field(default_factory=list)


class Plan(BaseModel):
    focus: str = ""
    lead_findings: list[str] = Field(default_factory=list)
    rep_claims: list[Claim] = Field(default_factory=list)
    extra_tools: list[str] = Field(default_factory=list)
