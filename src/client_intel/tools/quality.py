"""data_quality: cleaning-log entries for this client plus whole-history consistency checks.

Other tools also raise issues about what they compute (missing months, short history, no contract in force,
sparse CSAT...). The "Data gaps & confidence" section of verification.md is built from the union of all of them.
"""

from __future__ import annotations

import pandas as pd

from ..loader import cite
from ..models import DataIssue, Fact, ToolResult
from .registry import ToolContext, register


@register("data_quality")
def data_quality(ctx: ToolContext) -> ToolResult:
    d = ctx.data
    cid = ctx.client_id
    issues: list[DataIssue] = [i for i in d.cleaning_log if i.client_id == cid]

    k = d["contracts"]
    k = k[k["client_id"] == cid].sort_values("start_date")
    signed = k[k["status"] != "pending_signature"]
    client = d["clients"].set_index("client_id").loc[cid]

    # contract history coverage
    if (
        not signed.empty
        and pd.notna(client.customer_since)
        and client.customer_since < signed["start_date"].min()
    ):
        issues.append(
            DataIssue(
                client_id=cid,
                kind="history_truncated",
                table="contracts",
                detail=f"customer since {client.customer_since.date()} but earliest contract on file starts "
                f"{signed['start_date'].min().date()}; earlier contract history not available",
                row_ids=[cite("clients", cid), cite("contracts", signed.iloc[0].contract_id)],
                severity="info",
                affects=["contract"],
            )
        )
    for a, b in zip(signed.itertuples(), signed.iloc[1:].itertuples(), strict=False):
        gap = (b.start_date - a.end_date).days
        if gap > 1:
            issues.append(
                DataIssue(
                    client_id=cid,
                    kind="contract_gap",
                    table="contracts",
                    detail=f"{gap - 1} days uncovered between {a.contract_id} and {b.contract_id}",
                    row_ids=[cite("contracts", a.contract_id), cite("contracts", b.contract_id)],
                    affects=["contract"],
                )
            )
        elif gap < 1:
            issues.append(
                DataIssue(
                    client_id=cid,
                    kind="contract_overlap",
                    table="contracts",
                    detail=f"{a.contract_id} and {b.contract_id} overlap",
                    severity="warn",
                    row_ids=[cite("contracts", a.contract_id), cite("contracts", b.contract_id)],
                    affects=["contract"],
                )
            )

    # ARR = sum of line fees, every contract
    ln = d["lines"]
    for r in k.itertuples():
        s = ln[ln["contract_id"] == r.contract_id]["annual_fee_eur"].sum()
        if abs(s - r.arr_eur) > 0.5:
            issues.append(
                DataIssue(
                    client_id=cid,
                    kind="arr_mismatch",
                    table="contracts",
                    detail=f"{r.contract_id}: ARR {r.arr_eur:.0f} vs sum of line fees {s:.0f}",
                    row_ids=[cite("contracts", r.contract_id)],
                    severity="high",
                    affects=["contract"],
                )
            )

    # usage referencing products never contracted
    u = d["usage"]
    u = u[u["client_id"] == cid]
    ever = set(ln[ln["contract_id"].isin(k["contract_id"])]["product_id"])
    for p in sorted(set(u["product_id"]) - ever):
        issues.append(
            DataIssue(
                client_id=cid,
                kind="usage_product_not_contracted",
                table="usage",
                detail=f"usage recorded for {p}, which is on no contract",
                severity="warn",
                affects=["usage"],
            )
        )
    if u.empty:
        issues.append(
            DataIssue(
                client_id=cid,
                kind="no_usage_data",
                table="usage",
                detail="no usage data at all",
                severity="high",
                affects=["usage"],
            )
        )

    facts = [
        Fact(
            fact_id="dq.issue_count",
            value=len(issues),
            unit="count",
            label="Data quality issues found by data_quality",
            source_rows=sorted({r for i in issues for r in i.row_ids}),
        )
    ]
    return ToolResult(
        tool="data_quality",
        client_id=cid,
        facts=facts,
        issues=issues,
        data={
            "checks_run": [
                "cleaning_log",
                "history_truncated",
                "contract_gap",
                "contract_overlap",
                "arr_mismatch",
                "usage_product_not_contracted",
                "no_usage_data",
            ]
        },
    )
