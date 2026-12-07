"""opportunities and meeting_notes."""

from __future__ import annotations

import pandas as pd

from ..loader import cite
from ..models import DataIssue, Fact, ToolResult
from .contract import OPEN_STAGES
from .registry import ToolContext, register


@register("opportunities")
def opportunities(ctx: ToolContext) -> ToolResult:
    o = ctx.data["opps"]
    o = o[o["client_id"] == ctx.client_id].sort_values("created_date")
    as_of = ctx.as_of_ts
    cutoff = as_of - pd.Timedelta(days=int(ctx.th["recent_closed_opp_days"]))
    facts: list[Fact] = []
    issues: list[DataIssue] = []
    open_rows, closed_rows = [], []
    for r in o.itertuples():
        src = [cite("opps", r.opp_id)]
        key = f"opp.{r.opp_id}"
        is_open = r.stage in OPEN_STAGES
        if not is_open and r.expected_close_date < cutoff:
            continue
        facts += [
            Fact(
                fact_id=f"{key}.amount_eur",
                value=r.amount_eur,
                unit="eur",
                label=f"{r.opp_type} opportunity{' for ' + r.product_id if r.product_id else ''}: "
                f"{'proposed new ARR' if r.opp_type == 'renewal' else 'expected annual value'}",
                source_rows=src,
                derived=False,
            ),
            Fact(
                fact_id=f"{key}.expected_close_date",
                value=r.expected_close_date.date().isoformat(),
                unit="date",
                label="Expected close date",
                source_rows=src,
                derived=False,
            ),
        ]
        rec = {
            "cite": src[0],
            "type": r.opp_type,
            "product_id": r.product_id or None,
            "stage": r.stage,
            "created": r.created_date.date().isoformat(),
            "expected_close": r.expected_close_date.date().isoformat(),
            "owner": r.owner,
            "next_step": r.next_step,
            "fact_prefix": key,
        }
        if is_open:
            days = (r.expected_close_date - as_of).days
            # Never a negative day count: an overdue opportunity gets a "days past" fact instead.
            facts.append(
                Fact(
                    fact_id=f"{key}.days_to_expected_close",
                    value=days,
                    unit="days",
                    label="Days until expected close",
                    source_rows=src,
                )
                if days >= 0
                else Fact(
                    fact_id=f"{key}.days_past_expected_close",
                    value=-days,
                    unit="days",
                    label="Days since the expected close date passed (still open)",
                    source_rows=src,
                )
            )
            if days < 0:
                issues.append(
                    DataIssue(
                        client_id=ctx.client_id,
                        kind="overdue_opportunity",
                        table="opps",
                        detail=f"{r.opp_id} still {r.stage} but expected close date passed",
                        row_ids=src,
                        severity="info",
                        affects=["pipeline"],
                    )
                )
            open_rows.append(rec)
        else:
            closed_rows.append(rec)
    facts.append(
        Fact(
            fact_id="opp.open_count",
            value=len(open_rows),
            unit="count",
            label="Open opportunities",
            source_rows=[r["cite"] for r in open_rows],
        )
    )
    return ToolResult(
        tool="opportunities",
        client_id=ctx.client_id,
        facts=facts,
        issues=issues,
        data={"open": open_rows, "closed_last_12m": closed_rows},
        rows_used=[cite("opps", i) for i in o["opp_id"]],
    )


@register("meeting_notes")
def meeting_notes(ctx: ToolContext) -> ToolResult:
    n = ctx.data["notes"]
    n = n[n["client_id"] == ctx.client_id].sort_values("meeting_date", ascending=False)
    stale = int(ctx.th["stale_note_days"])
    notes = []
    for r in n.itertuples():
        age = (ctx.as_of_ts - r.meeting_date).days
        notes.append(
            {
                "cite": cite("notes", r.note_id),
                "date": r.meeting_date.date().isoformat(),
                "age_days": age,
                "dated": age > stale,
                "title": r.title,
                "author": r.author,
                "body": ctx.data.note_bodies.get(r.note_id, ""),
            }
        )
    ids = [x["cite"] for x in notes]
    facts = [
        Fact(
            fact_id="notes.count",
            value=len(notes),
            unit="count",
            label="Meeting notes on record",
            source_rows=ids,
        )
    ]
    issues = []
    if notes:
        facts += [
            Fact(
                fact_id="notes.latest_date",
                value=notes[0]["date"],
                unit="date",
                label="Most recent meeting note",
                source_rows=[ids[0]],
                derived=False,
            ),
            Fact(
                fact_id="notes.latest_age_days",
                value=notes[0]["age_days"],
                unit="days",
                label="Days since most recent meeting note",
                source_rows=[ids[0]],
            ),
        ]
        if notes[0]["dated"]:
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="stale_notes",
                    table="notes",
                    detail=f"most recent note is {notes[0]['age_days']} days old",
                    row_ids=[ids[0]],
                    severity="info",
                    affects=["relationship"],
                )
            )
    else:
        issues.append(
            DataIssue(
                client_id=ctx.client_id,
                kind="no_notes",
                table="notes",
                detail="no meeting notes on record; relationship context unknown",
                severity="info",
                affects=["relationship"],
            )
        )
    return ToolResult(
        tool="meeting_notes",
        client_id=ctx.client_id,
        facts=facts,
        data={"notes": notes},
        rows_used=ids,
        issues=issues,
    )
