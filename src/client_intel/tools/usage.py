"""usage_trend: per-product monthly consumption, seasonal-aware trends, utilisation and overage.

Windows (all full months before as_of):
  recent   = last N months            (N = thresholds.recent_months)
  last_year= the same N months one year earlier   -> yoy_pct (primary metric; usage is seasonal)
  previous = the N months before `recent`         -> vs_prev_pct (secondary; distorted by seasonality)
A comparison is only computed when every month in both windows has data. Missing months are never treated
as zero; they make the comparison unknown and are reported as gaps.
"""

from __future__ import annotations

import pandas as pd

from ..loader import cite
from ..models import DataIssue, Fact, ToolResult
from .contract import held_products
from .registry import ToolContext, register


def month_list(end_exclusive: pd.Period, n: int) -> list[str]:
    return [str(end_exclusive - i) for i in range(n, 0, -1)]


def _rate_for(ctx: ToolContext, product: str, month: str) -> float | None:
    """Overage rate from the signed contract line covering that month."""
    k, ln = ctx.data["contracts"], ctx.data["lines"]
    m = pd.Period(month, "M").to_timestamp()
    cov = k[
        (k["client_id"] == ctx.client_id)
        & (k["status"] != "pending_signature")
        & (k["start_date"] <= m)
        & (k["end_date"] >= m)
    ]
    rows = ln[ln["contract_id"].isin(cov["contract_id"]) & (ln["product_id"] == product)]
    return None if rows.empty else float(rows["overage_rate_eur_per_unit"].iloc[0])


@register("usage_trend")
def usage_trend(ctx: ToolContext) -> ToolResult:
    n = int(ctx.th["recent_months"])
    u = ctx.data["usage"]
    u = u[u["client_id"] == ctx.client_id]
    products = ctx.data["products"].set_index("product_id")
    held, _ = held_products(ctx)
    as_of_m = pd.Period(ctx.as_of, "M")
    recent = month_list(as_of_m, n)
    last_year = [str(pd.Period(m, "M") - 12) for m in recent]
    previous = month_list(as_of_m - n, n)
    last12 = month_list(as_of_m, 12)

    facts: list[Fact] = []
    issues: list[DataIssue] = []
    series: dict[str, list[dict]] = {}
    summary: list[dict] = []

    def add(key, value, unit, label, rows, note=None, uu=None):
        facts.append(
            Fact(
                fact_id=f"usage.{key}",
                value=value,
                unit=unit,
                label=label,
                source_rows=rows,
                note=note,
                usage_unit=uu,
            )
        )

    add("window.recent", f"{recent[0]} to {recent[-1]}", "text", "Recent usage window", [])
    add("window.last_year", f"{last_year[0]} to {last_year[-1]}", "text", "Same months last year", [])
    add("window.previous", f"{previous[0]} to {previous[-1]}", "text", "Previous window", [])

    for p in sorted(set(u["product_id"]) | held):
        pu = u[(u["product_id"] == p) & (~u["conflict"])].set_index("month").sort_index()
        unit_name = products.loc[p, "usage_unit"] if p in products.index else "units"
        pname = products.loc[p, "product_name"] if p in products.index else p
        if pu.empty:
            add(f"{p}.months_of_data", 0, "count", f"{p}: months of usage data", [])
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="no_usage_data",
                    table="usage",
                    detail=f"{p} is on the contract but has no usage rows",
                    affects=["usage"],
                )
            )
            continue
        ids = {m: cite("usage", r) for m, r in pu["usage_id"].items()}
        series[p] = [
            {
                "month": m,
                "units_used": r.units_used,
                "included_units": None if pd.isna(r.included_units) else r.included_units,
                "cite": ids[m],
            }
            for m, r in pu.iterrows()
        ]
        months = list(pu.index)
        first, last = months[0], months[-1]
        span = [str(x) for x in pd.period_range(first, str(as_of_m - 1), freq="M")]
        missing = [m for m in span if m not in ids]
        add(f"{p}.months_of_data", len(months), "count", f"{p}: months of usage data", list(ids.values()))
        add(
            f"{p}.first_month",
            first,
            "month",
            f"{p}: first month with usage data",
            [ids[first]],
        )
        add(f"{p}.latest_month", last, "month", f"{p}: latest month with usage data", [ids[last]])
        add(
            f"{p}.latest_units",
            float(pu.loc[last, "units_used"]),
            "units",
            f"{p}: units used in latest month",
            [ids[last]],
            uu=unit_name,
        )
        if missing:
            add(
                f"{p}.missing_months",
                ", ".join(missing),
                "text",
                f"{p}: months with no data (unknown, not zero)",
                [],
            )
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="missing_month",
                    table="usage",
                    detail=f"{p}: no usage rows for {', '.join(missing)} (unknown, not zero)",
                    affects=["usage"],
                )
            )
        if len(months) < int(ctx.th["short_history_months"]):
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="short_history",
                    table="usage",
                    detail=f"{p}: only {len(months)} months of usage; year-on-year trend not available",
                    severity="warn",
                    affects=["usage"],
                )
            )

        def window_sum(ms, pu=pu, ids=ids):
            if all(m in ids for m in ms):
                return float(pu.loc[ms, "units_used"].sum()), [ids[m] for m in ms]
            return None, [ids[m] for m in ms if m in ids]

        r_sum, r_rows = window_sum(recent)
        ly_sum, ly_rows = window_sum(last_year)
        pv_sum, pv_rows = window_sum(previous)
        add(
            f"{p}.recent_units",
            r_sum,
            "units",
            f"{p}: units used {recent[0]} to {recent[-1]}",
            r_rows,
            uu=unit_name,
            note=None if r_sum is not None else "missing months in window",
        )
        add(
            f"{p}.last_year_units",
            ly_sum,
            "units",
            f"{p}: units used {last_year[0]} to {last_year[-1]}",
            ly_rows,
            uu=unit_name,
            note=None if ly_sum is not None else "no data for the same months last year",
        )
        yoy = round((r_sum / ly_sum - 1) * 100, 1) if r_sum is not None and ly_sum else None
        add(
            f"{p}.yoy_pct",
            yoy,
            "pct",
            f"{p}: change vs same months last year",
            r_rows + ly_rows,
            note=None if yoy is not None else "not computable (short history or missing months)",
        )
        vs_prev = round((r_sum / pv_sum - 1) * 100, 1) if r_sum is not None and pv_sum else None
        add(
            f"{p}.vs_prev_pct",
            vs_prev,
            "pct",
            f"{p}: change vs previous {n} months (seasonal, use with care)",
            r_rows + pv_rows,
            note=None if vs_prev is not None else "not computable",
        )

        # utilisation over the recent window (only if included volume is known for every month)
        rw = pu.loc[[m for m in recent if m in ids]]
        if len(rw) == n and rw["included_units"].notna().all() and rw["included_units"].sum() > 0:
            util = round(float(rw["units_used"].sum() / rw["included_units"].sum()), 2)
            add(
                f"{p}.utilisation_recent",
                util,
                "ratio",
                f"{p}: used / included volume, {recent[0]} to {recent[-1]}",
                r_rows,
            )
        else:
            util = None
            add(
                f"{p}.utilisation_recent",
                None,
                "ratio",
                f"{p}: used / included volume, recent window",
                r_rows,
                note="included volume unknown for some months (no signed contract line covered them)",
            )
        blank_inc = [m for m in pu.index if pd.isna(pu.loc[m, "included_units"])]
        if blank_inc:
            issues.append(
                DataIssue(
                    client_id=ctx.client_id,
                    kind="usage_without_contract",
                    table="usage",
                    detail=f"{p}: usage recorded with no contract line covering {', '.join(blank_inc)}",
                    row_ids=[ids[m] for m in blank_inc],
                    severity="high",
                    affects=["usage", "contract"],
                )
            )

        # overage over the last 12 months
        w12 = pu.loc[[m for m in last12 if m in ids]]
        over = w12[w12["included_units"].notna() & (w12["units_used"] > w12["included_units"])]
        add(
            f"{p}.months_over_included_12m",
            len(over),
            "count",
            f"{p}: months above included volume (last 12 months)",
            [ids[m] for m in w12.index],
        )
        est = 0.0
        unknown_rate = False
        for m, r in over.iterrows():
            rate = _rate_for(ctx, p, m)
            if rate is None:
                unknown_rate = True
                continue
            est += (r.units_used - r.included_units) * rate
        add(
            f"{p}.est_overage_eur_12m",
            round(est) if not unknown_rate else None,
            "eur",
            f"{p}: estimated overage charges, last 12 months (excess units x contract overage rate)",
            [ids[m] for m in over.index],
            note="overage rate unknown for some months" if unknown_rate else None,
        )

        summary.append(
            {
                "product_id": p,
                "product_name": pname,
                "usage_unit": unit_name,
                "held": p in held,
                "yoy_pct": yoy,
                "utilisation_recent": util,
                "months_of_data": len(months),
            }
        )

    return ToolResult(
        tool="usage_trend",
        client_id=ctx.client_id,
        facts=facts,
        issues=issues,
        data={"summary": summary, "monthly_series": series},
        rows_used=[r["cite"] for s in series.values() for r in s],
    )
