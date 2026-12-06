"""support_summary: ticket volume, severity, open tickets and CSAT, recent window vs the one before."""

from __future__ import annotations

import pandas as pd

from ..loader import cite
from ..models import DataIssue, Fact, ToolResult
from .contract import held_products
from .registry import ToolContext, register


@register("support_summary")
def support_summary(ctx: ToolContext) -> ToolResult:
    w = int(ctx.th["support_window_days"])
    as_of = ctx.as_of_ts
    t = ctx.data["tickets"]
    t = t[t["client_id"] == ctx.client_id]
    recent = t[(t["opened_date"] > as_of - pd.Timedelta(days=w)) & (t["opened_date"] <= as_of)]
    prev = t[
        (t["opened_date"] > as_of - pd.Timedelta(days=2 * w))
        & (t["opened_date"] <= as_of - pd.Timedelta(days=w))
    ]
    last12 = t[t["opened_date"] > as_of - pd.Timedelta(days=365)]
    open_t = t[t["status"] == "open"]
    held, _ = held_products(ctx)

    def ids(df):
        return [cite("tickets", i) for i in df["ticket_id"]]

    facts: list[Fact] = []
    issues: list[DataIssue] = []

    def add(key, value, unit, label, rows, note=None):
        facts.append(
            Fact(fact_id=f"support.{key}", value=value, unit=unit, label=label, source_rows=rows, note=note)
        )

    add("window_days", w, "days", "Support comparison window (days)", [])
    add("tickets_recent", len(recent), "count", f"Tickets opened in the last {w} days", ids(recent))
    add("tickets_previous", len(prev), "count", f"Tickets opened in the {w} days before that", ids(prev))
    add(
        "tickets_change_pct",
        round((len(recent) / len(prev) - 1) * 100) if len(prev) else None,
        "pct",
        f"Change in ticket count, last {w} days vs previous {w}",
        ids(recent) + ids(prev),
        note=None if len(prev) else "no tickets in previous window",
    )
    add("tickets_12m", len(last12), "count", "Tickets opened in the last 12 months", ids(last12))
    add("tickets_all_time", len(t), "count", "Tickets on record (all time)", ids(t))
    for pr in ["P1", "P2"]:
        add(
            f"{pr.lower()}_recent",
            int((recent["priority"] == pr).sum()),
            "count",
            f"{pr} tickets in the last {w} days",
            ids(recent[recent["priority"] == pr]),
        )
        add(
            f"{pr.lower()}_12m",
            int((last12["priority"] == pr).sum()),
            "count",
            f"{pr} tickets in the last 12 months",
            ids(last12[last12["priority"] == pr]),
        )
    add("open_count", len(open_t), "count", "Tickets currently open", ids(open_t))
    for cat, g in recent.groupby("category"):
        add(
            f"category.{cat.replace(' ', '_').lower()}_recent",
            len(g),
            "count",
            f"{cat} tickets in the last {w} days",
            ids(g),
        )

    min_n = int(ctx.th["min_csat_responses"])
    for key, df, lab in [
        ("recent", recent, f"last {w} days"),
        ("12m", last12, "last 12 months"),
        ("previous", prev, f"previous {w} days"),
    ]:
        rated = df[df["csat_score"].notna()]
        n = len(rated)
        add(f"csat_n_{key}", n, "count", f"CSAT responses, {lab}", ids(rated))
        add(
            f"csat_avg_{key}",
            round(float(rated["csat_score"].mean()), 2) if n else None,
            "score",
            f"Average CSAT (1-5), {lab}",
            ids(rated),
            note=None if n >= min_n else f"only {n} response(s); not reliable" if n else "no responses",
        )
    closed = recent[recent["closed_date"].notna()]
    add(
        "avg_resolution_days_recent",
        round(float((closed["closed_date"] - closed["opened_date"]).dt.days.mean()), 1)
        if len(closed)
        else None,
        "days",
        f"Average days to close, tickets opened in the last {w} days",
        ids(closed),
    )

    if len(t) and t["csat_score"].notna().sum() < min_n:
        issues.append(
            DataIssue(
                client_id=ctx.client_id,
                kind="sparse_csat",
                table="tickets",
                detail=f"only {int(t['csat_score'].notna().sum())} CSAT responses on record",
                severity="info",
                affects=["support"],
            )
        )

    def row(r):
        return {
            "cite": cite("tickets", r.ticket_id),
            "opened": r.opened_date.date().isoformat(),
            "status": r.status,
            "priority": r.priority,
            "category": r.category,
            "product_id": r.product_id,
            "subject": r.subject,
            "csat": None if pd.isna(r.csat_score) else int(r.csat_score),
        }

    notable = last12[(last12["priority"].isin(["P1", "P2"])) | (last12["status"] == "open")].sort_values(
        "opened_date", ascending=False
    )
    unheld = t[~t["product_id"].isin(held)]
    data = {
        "open_tickets": [row(r) for r in open_t.itertuples()],
        "notable_tickets_12m": [row(r) for r in notable.head(8).itertuples()],
        "tickets_about_products_not_held": [row(r) for r in unheld.itertuples()],
        "recent_by_category": recent["category"].value_counts().to_dict(),
    }
    return ToolResult(
        tool="support_summary",
        client_id=ctx.client_id,
        facts=facts,
        data=data,
        rows_used=ids(t),
        issues=issues,
    )
