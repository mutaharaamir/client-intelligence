"""whitespace: products the client does not hold, with the evidence for (and against) each.

Score (transparent, additive; documented so a rep can see why something ranks high):
  +2   product is typically sold to the client's segment
  +2 x share of segment peers that hold it (0..1)
  +1   per held product it is "often bought with" (either direction)
  +2   per demand signal (support ticket about it, open opportunity for it)
  -2   prerequisite product not held
  -1   an opportunity for it was lost in the last 12 months
"""

from __future__ import annotations

import re

import pandas as pd

from ..loader import cite
from ..models import Fact, ToolResult
from .contract import OPEN_STAGES, in_force
from .registry import ToolContext, register


def _held_by_client(ctx: ToolContext) -> dict[str, set[str]]:
    """client_id -> products on its contract in force (falls back to latest signed contract)."""
    k, ln = ctx.data["contracts"], ctx.data["lines"]
    out = {}
    for cid, ks in k.groupby("client_id"):
        cur = in_force(ks, ctx.as_of_ts)
        if cur.empty:
            cur = ks[ks["status"] != "pending_signature"].sort_values("start_date").tail(1)
        out[cid] = set(ln[ln["contract_id"].isin(cur["contract_id"])]["product_id"])
    return out


def _prerequisites(products: pd.DataFrame) -> dict[str, list[str]]:
    """Parse 'Requires the <product name>' from product descriptions."""
    by_name = {
        n.lower(): pid for pid, n in zip(products["product_id"], products["product_name"], strict=True)
    }
    out: dict[str, list[str]] = {}
    for pid, desc in zip(products["product_id"], products["description"], strict=True):
        for m in re.finditer(r"[Rr]equires the ([^.]+)", desc):
            name = m.group(1).strip().lower()
            if name in by_name:
                out.setdefault(pid, []).append(by_name[name])
    return out


@register("whitespace")
def whitespace(ctx: ToolContext) -> ToolResult:
    products = ctx.data["products"]
    clients = ctx.data["clients"]
    seg = clients.loc[clients["client_id"] == ctx.client_id, "segment"].iloc[0]
    holdings = _held_by_client(ctx)
    held = holdings.get(ctx.client_id, set())
    peers = [c for c in clients[clients["segment"] == seg]["client_id"] if c != ctx.client_id]
    prereq = _prerequisites(products)
    tickets = ctx.data["tickets"]
    tickets = tickets[tickets["client_id"] == ctx.client_id]
    opps = ctx.data["opps"]
    opps = opps[opps["client_id"] == ctx.client_id]
    lost_cutoff = ctx.as_of_ts - pd.Timedelta(days=int(ctx.th["recent_closed_opp_days"]))

    facts: list[Fact] = []
    candidates = []
    for p in products.itertuples():
        if p.product_id in held:
            continue
        pid = p.product_id
        psrc = [cite("products", pid)]
        typical = [s.strip() for s in p.typical_segments.split(";")]
        fit = seg in typical
        peer_hold = [c for c in peers if pid in holdings.get(c, set())]
        share = len(peer_hold) / len(peers) if peers else None
        related = sorted(
            h
            for h in held
            if h in p.often_bought_with.split(";")
            or pid in products.set_index("product_id").loc[h, "often_bought_with"].split(";")
        )
        req = prereq.get(pid, [])
        req_missing = [r for r in req if r not in held]
        t = tickets[tickets["product_id"] == pid]
        o_open = opps[(opps["product_id"] == pid) & opps["stage"].isin(OPEN_STAGES)]
        o_lost = opps[(opps["product_id"] == pid) & (opps["stage"] == "Closed Lost")]
        o_lost_recent = o_lost[o_lost["expected_close_date"] >= lost_cutoff]
        score = (
            (2 if fit else 0)
            + 2 * (share or 0)
            + len(related)
            + 2 * (len(t) + len(o_open))
            - 2 * len(req_missing)
            - len(o_lost_recent)
        )
        score = round(score, 2)

        key = f"whitespace.{pid}"
        peer_rows = psrc + [cite("clients", c) for c in peers]
        facts += [
            Fact(
                fact_id=f"{key}.score",
                value=score,
                unit="score",
                label=f"{pid}: white-space fit score (see method)",
                source_rows=psrc,
            ),
            Fact(
                fact_id=f"{key}.segment_fit",
                value=fit,
                unit="bool",
                label=f"{pid}: typically sold to the {seg} segment",
                source_rows=psrc,
                derived=False,
            ),
            Fact(
                fact_id=f"{key}.peer_share_pct",
                value=None if share is None else round(share * 100),
                unit="pct",
                label=f"{pid}: share of other {seg} clients holding it",
                source_rows=peer_rows,
            ),
            Fact(
                fact_id=f"{key}.peer_count",
                value=len(peer_hold),
                unit="count",
                label=f"{pid}: other {seg} clients holding it",
                source_rows=peer_rows,
            ),
            Fact(
                fact_id=f"{key}.segment_peers",
                value=len(peers),
                unit="count",
                label=f"Other clients in the {seg} segment",
                source_rows=peer_rows,
            ),
            Fact(
                fact_id=f"{key}.list_price_from_eur",
                value=p.list_price_from_eur,
                unit="eur",
                label=f"{pid}: indicative entry price per year",
                source_rows=psrc,
                derived=False,
            ),
            Fact(
                fact_id=f"{key}.demand_tickets",
                value=len(t),
                unit="count",
                label=f"{pid}: support tickets about it from this client",
                source_rows=[cite("tickets", i) for i in t["ticket_id"]],
            ),
        ]
        candidates.append(
            {
                "product_id": pid,
                "product_name": p.product_name,
                "score": score,
                "segment_fit": fit,
                "peer_share_pct": None if share is None else round(share * 100),
                "related_held_products": related,
                "prerequisites": req,
                "prerequisites_missing": req_missing,
                "demand_tickets": [
                    {
                        "cite": cite("tickets", r.ticket_id),
                        "subject": r.subject,
                        "opened": r.opened_date.date().isoformat(),
                    }
                    for r in t.itertuples()
                ],
                "open_opps": [
                    {"cite": cite("opps", r.opp_id), "stage": r.stage, "next_step": r.next_step}
                    for r in o_open.itertuples()
                ],
                "lost_opps": [
                    {
                        "cite": cite("opps", r.opp_id),
                        "closed": r.expected_close_date.date().isoformat(),
                        "reason": r.next_step,
                    }
                    for r in o_lost.itertuples()
                ],
                "cite": psrc[0],
            }
        )
    candidates.sort(key=lambda c: -c["score"])
    return ToolResult(
        tool="whitespace",
        client_id=ctx.client_id,
        facts=facts,
        data={
            "segment": seg,
            "held_products": sorted(held),
            "candidates": candidates,
            "method": __doc__.split("Score", 1)[1].strip(),
        },
        rows_used=[c["cite"] for c in candidates],
    )
