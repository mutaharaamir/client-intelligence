"""contract_status: contract in force, renewal mechanics, deadlines, and the open renewal opportunity."""

from __future__ import annotations

import pandas as pd

from ..loader import cite
from ..models import DataIssue, Fact, ToolResult
from .registry import ToolContext, register

OPEN_STAGES = {"Qualification", "Proposal", "Negotiation"}


def contracts_for(ctx: ToolContext) -> pd.DataFrame:
    k = ctx.data["contracts"]
    return k[k["client_id"] == ctx.client_id].sort_values("start_date")


def in_force(contracts: pd.DataFrame, as_of: pd.Timestamp) -> pd.DataFrame:
    """Signed contracts whose term covers as_of. pending_signature is never in force."""
    return contracts[
        (contracts["status"] != "pending_signature")
        & contracts["signed_date"].notna()
        & (contracts["start_date"] <= as_of)
        & (contracts["end_date"] >= as_of)
    ]


def held_products(ctx: ToolContext) -> tuple[set[str], list[str]]:
    """Products on the contract in force (or, if none, the most recent signed contract)."""
    ks = contracts_for(ctx)
    cur = in_force(ks, ctx.as_of_ts)
    if cur.empty:
        signed = ks[ks["status"] != "pending_signature"]
        cur = signed.tail(1)
    lines = ctx.data["lines"]
    ln = lines[lines["contract_id"].isin(cur["contract_id"])]
    return set(ln["product_id"]), [cite("lines", i) for i in ln["line_id"]]


def _d(ts) -> str | None:
    return None if pd.isna(ts) else ts.date().isoformat()


@register("contract_status")
def contract_status(ctx: ToolContext) -> ToolResult:
    ks = contracts_for(ctx)
    lines = ctx.data["lines"]
    as_of = ctx.as_of_ts
    facts: list[Fact] = []
    issues: list[DataIssue] = []
    data: dict = {"contracts": []}
    rows_used = [cite("contracts", i) for i in ks["contract_id"]]

    def add(key, value, unit, label, rows, derived=True, note=None):
        facts.append(
            Fact(
                fact_id=f"contract.{key}",
                value=value,
                unit=unit,
                label=label,
                source_rows=rows,
                derived=derived,
                note=note,
            )
        )

    for r in ks.itertuples():
        data["contracts"].append(
            {
                "contract_id": r.contract_id,
                "cite": cite("contracts", r.contract_id),
                "type": r.contract_type,
                "status": r.status,
                "start": _d(r.start_date),
                "end": _d(r.end_date),
                "term_months": r.term_months,
                "auto_renew": r.auto_renew,
                "arr_eur": r.arr_eur,
                "signed": _d(r.signed_date),
            }
        )
        # status inconsistencies (generic)
        if r.status == "active" and pd.notna(r.end_date) and r.end_date < as_of:
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="status_inconsistent",
                    table="contracts",
                    detail=f"{r.contract_id} marked active but ended {_d(r.end_date)}",
                    row_ids=[cite("contracts", r.contract_id)],
                    affects=["contract"],
                )
            )

    cur = in_force(ks, as_of)
    all_rows = rows_used
    add("in_force", not cur.empty, "bool", "A signed contract is in force today", all_rows)

    if len(cur) > 1:
        issues.append(
            DataIssue(
                client_id=ctx.client_id,
                kind="overlapping_contracts",
                table="contracts",
                detail=f"{len(cur)} contracts in force at once",
                row_ids=[cite("contracts", i) for i in cur["contract_id"]],
                severity="high",
                affects=["contract"],
            )
        )

    if not cur.empty:
        c = cur.sort_values("start_date").iloc[-1]
        src = [cite("contracts", c.contract_id)]
        notice_deadline = c.end_date - pd.Timedelta(days=int(c.notice_period_days))
        add("id", c.contract_id, "text", "Contract in force", src, derived=False)
        add("arr_eur", c.arr_eur, "eur", "Current ARR (contract in force)", src, derived=False)
        add("start_date", _d(c.start_date), "date", "Current contract start", src, derived=False)
        add("end_date", _d(c.end_date), "date", "Current contract end date", src, derived=False)
        add("term_months", c.term_months, "count", "Contract term (months)", src, derived=False)
        add(
            "auto_renew",
            c.auto_renew == "Y",
            "bool",
            "Auto-renews unless notice is given",
            src,
            derived=False,
        )
        add("notice_period_days", c.notice_period_days, "days", "Notice period (days)", src, derived=False)
        add("days_to_end", (c.end_date - as_of).days, "days", "Days until contract end", src)
        add(
            "notice_deadline",
            _d(notice_deadline),
            "date",
            "Notice deadline (end date minus notice period)",
            src,
        )
        # Day counts are never negative: a passed deadline gets its own "days since" fact, so the writer
        # cannot produce "passed -31 days ago".
        days_left = (notice_deadline - as_of).days
        add("notice_deadline_passed", days_left < 0, "bool", "Notice deadline has already passed", src)
        if days_left >= 0:
            add("days_to_notice_deadline", days_left, "days", "Days until notice deadline", src)
        else:
            add(
                "days_since_notice_deadline",
                -days_left,
                "days",
                "Days since the notice deadline passed",
                src,
            )
        cl = lines[lines["contract_id"] == c.contract_id]
        data["current_lines"] = []
        for ln in cl.itertuples():
            lsrc = [cite("lines", ln.line_id)]
            p = ln.product_id
            add(f"line.{p}.annual_fee_eur", ln.annual_fee_eur, "eur", f"{p} annual fee", lsrc, derived=False)
            add(
                f"line.{p}.included_units_monthly",
                ln.included_units_monthly,
                "units",
                f"{p} included volume per month",
                lsrc,
                derived=False,
            )
            add(
                f"line.{p}.overage_rate_eur",
                ln.overage_rate_eur_per_unit,
                "eur",
                f"{p} overage price per unit",
                lsrc,
                derived=False,
            )
            data["current_lines"].append({"product_id": p, "cite": lsrc[0]})
        add(
            "products_held_count",
            len(cl),
            "count",
            "Products on the contract in force",
            src + [cite("lines", i) for i in cl["line_id"]],
        )
        line_sum = cl["annual_fee_eur"].sum()
        if abs(line_sum - c.arr_eur) > 0.5:
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="arr_mismatch",
                    table="contracts",
                    detail=f"ARR {c.arr_eur:.0f} != sum of line fees {line_sum:.0f}",
                    row_ids=src,
                    severity="high",
                    affects=["contract"],
                )
            )
        # previous contract and ARR change at last renewal
        prev = ks[(ks["end_date"] < c.start_date) & (ks["status"] != "pending_signature")]
        if not prev.empty and c.contract_type == "renewal":
            p = prev.iloc[-1]
            psrc = [cite("contracts", p.contract_id)]
            add("previous_arr_eur", p.arr_eur, "eur", "ARR of the previous contract", psrc, derived=False)
            add(
                "arr_change_pct_last_renewal",
                round((c.arr_eur / p.arr_eur - 1) * 100, 1),
                "pct",
                "ARR change at last renewal (current vs previous contract)",
                src + psrc,
            )
        current_arr, current_src = c.arr_eur, src
    else:
        # No contract in force: describe the most recent signed one.
        signed = ks[(ks["status"] != "pending_signature") & ks["signed_date"].notna()]
        current_arr, current_src = None, []
        if not signed.empty:
            last = signed.iloc[-1]
            lsrc = [cite("contracts", last.contract_id)]
            add(
                "last_contract_id",
                last.contract_id,
                "text",
                "Most recent signed contract",
                lsrc,
                derived=False,
            )
            add(
                "last_contract_end_date",
                _d(last.end_date),
                "date",
                "Most recent signed contract end date",
                lsrc,
                derived=False,
            )
            add(
                "last_contract_arr_eur",
                last.arr_eur,
                "eur",
                "ARR of the most recent signed contract",
                lsrc,
                derived=False,
            )
            if last.end_date < as_of:
                add(
                    "days_since_last_contract_end",
                    (as_of - last.end_date).days,
                    "days",
                    "Days since the last signed contract ended",
                    lsrc,
                )
            current_arr, current_src = last.arr_eur, lsrc
        issues.append(
            DataIssue(
                client_id=ctx.client_id,
                kind="no_contract_in_force",
                table="contracts",
                detail="No signed contract covers today",
                row_ids=all_rows,
                severity="high",
                affects=["contract"],
            )
        )

    # Pending (unsigned) contracts
    pend = ks[ks["status"] == "pending_signature"]
    add(
        "pending_count",
        len(pend),
        "count",
        "Contracts drafted but not signed",
        [cite("contracts", i) for i in pend["contract_id"]] or all_rows,
    )
    for p in pend.itertuples():
        psrc = [cite("contracts", p.contract_id)]
        add(
            "pending.arr_eur", p.arr_eur, "eur", "ARR of the pending (unsigned) contract", psrc, derived=False
        )
        add(
            "pending.start_date",
            _d(p.start_date),
            "date",
            "Start date of the pending contract",
            psrc,
            derived=False,
        )
        if p.start_date <= as_of:
            add(
                "pending.days_past_start",
                (as_of - p.start_date).days,
                "days",
                "Days the pending contract's start date has passed without signature",
                psrc,
            )
        if current_arr:
            add(
                "pending.arr_change_pct",
                round((p.arr_eur / current_arr - 1) * 100, 1),
                "pct",
                "Pending contract ARR vs last signed ARR",
                psrc + current_src,
            )
        break  # describe the latest pending contract; pending_count reports how many exist

    # Open renewal opportunity vs current ARR
    o = ctx.data["opps"]
    ren = o[(o["client_id"] == ctx.client_id) & (o["opp_type"] == "renewal") & (o["stage"].isin(OPEN_STAGES))]
    for r in ren.itertuples():
        osrc = [cite("opps", r.opp_id)]
        add(
            "renewal_opp.amount_eur",
            r.amount_eur,
            "eur",
            "Open renewal opportunity: proposed new ARR",
            osrc,
            derived=False,
        )
        add("renewal_opp.stage", r.stage, "text", "Open renewal opportunity stage", osrc, derived=False)
        if current_arr:
            add(
                "renewal_opp.vs_current_arr_pct",
                round((r.amount_eur / current_arr - 1) * 100, 1),
                "pct",
                "Proposed renewal ARR vs current ARR",
                osrc + current_src,
            )
            add(
                "renewal_opp.vs_current_arr_eur",
                round(r.amount_eur - current_arr),
                "eur",
                "Proposed renewal ARR minus current ARR",
                osrc + current_src,
            )
        break  # one open renewal opp per client is expected; more would be listed by the opportunities tool

    return ToolResult(
        tool="contract_status",
        client_id=ctx.client_id,
        facts=facts,
        data=data,
        rows_used=rows_used,
        issues=issues,
    )
