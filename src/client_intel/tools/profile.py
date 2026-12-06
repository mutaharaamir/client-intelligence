"""resolve_client and client_profile."""

from __future__ import annotations

import difflib
import re

from pydantic import BaseModel

from ..loader import Data, cite, load
from ..models import Fact, ToolResult
from .registry import ToolContext, register

_STOP = {"plc", "ltd", "the", "and", "&", "sport", "sports", "fc", "inc", "gmbh", "sa"}


class Resolution(BaseModel):
    status: str  # resolved | ambiguous | not_found
    query: str
    client_id: str | None = None
    client_name: str | None = None
    score: float = 0.0
    method: str = ""
    candidates: list[tuple[str, str, float]] = []


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).strip()


def _tokens(s: str) -> set[str]:
    return {t for t in _norm(s).split() if t not in _STOP}


def resolve_client(query: str, data: Data | None = None) -> Resolution:
    """Map a client ID or free-text name to a client_id. Stops (ambiguous / not_found) rather than guessing."""
    data = data or load()
    clients = data["clients"]
    q = query.strip()
    by_id = clients[clients["client_id"].str.upper() == q.upper()]
    if len(by_id) == 1:
        r = by_id.iloc[0]
        return Resolution(
            status="resolved",
            query=q,
            client_id=r.client_id,
            client_name=r.client_name,
            score=1.0,
            method="id",
        )
    exact = clients[clients["client_name"].map(_norm) == _norm(q)]
    if len(exact) == 1:
        r = exact.iloc[0]
        return Resolution(
            status="resolved",
            query=q,
            client_id=r.client_id,
            client_name=r.client_name,
            score=1.0,
            method="exact_name",
        )

    qt = _tokens(q)
    scored = []
    for r in clients.itertuples():
        ct = _tokens(r.client_name)
        seq = difflib.SequenceMatcher(None, _norm(q), _norm(r.client_name)).ratio()
        overlap = len(qt & ct) / len(qt) if qt else 0.0  # share of query tokens found in the name
        scored.append((r.client_id, r.client_name, round(max(seq, overlap * 0.95), 3)))
    scored.sort(key=lambda x: -x[2])
    best, second = scored[0], scored[1]
    if best[2] >= 0.75 and best[2] - second[2] >= 0.15:
        return Resolution(
            status="resolved",
            query=q,
            client_id=best[0],
            client_name=best[1],
            score=best[2],
            method="fuzzy",
            candidates=scored[:3],
        )
    if best[2] >= 0.5:
        return Resolution(
            status="ambiguous", query=q, score=best[2], candidates=[c for c in scored[:5] if c[2] >= 0.4]
        )
    return Resolution(status="not_found", query=q, candidates=scored[:3])


@register("client_profile")
def client_profile(ctx: ToolContext) -> ToolResult:
    c = ctx.data["clients"]
    row = c[c["client_id"] == ctx.client_id].iloc[0]
    src = [cite("clients", row.client_id)]
    tenure = (
        round((ctx.as_of_ts - row.customer_since).days / 365.25, 1)
        if row.customer_since == row.customer_since
        else None
    )

    def f(key, value, unit, label, derived=False):
        return Fact(
            fact_id=f"profile.{key}", value=value, unit=unit, label=label, source_rows=src, derived=derived
        )

    facts = [
        f("client_name", row.client_name, "text", "Client name"),
        f("segment", row.segment, "text", "Segment"),
        f("country", row.country, "text", "Country"),
        f("account_owner", row.account_owner, "text", "Account owner"),
        f("tier", row.tier, "text", "Tier"),
        f("customer_since", row.customer_since.date().isoformat(), "date", "Customer since"),
        f("tenure_years", tenure, "count", "Years as a customer", derived=True),
    ]
    return ToolResult(tool="client_profile", client_id=ctx.client_id, facts=facts, rows_used=src)
