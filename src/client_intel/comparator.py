"""Deterministic claim checking: claims from notes and from the rep's context vs computed facts.

usage claims    -> year-on-year change of the named product (or of every product if none is named);
                   |change| <= flat_band_pct counts as flat
contract claims -> with a stated %: open renewal opportunity vs current ARR (within flat_band_pct points)
support claims  -> ticket count change, recent window vs previous
competitor / intent / relationship / other -> uncheckable against data; passed through as context
"""

from __future__ import annotations

from datetime import date

from .config import AS_OF, thresholds
from .facts import FactTable
from .models import Claim, Conflict


def _dir(v: float, band: float) -> str:
    return "up" if v > band else "down" if v < -band else "flat"


def check_claims(claims: list[Claim], facts: FactTable, note_dates: dict[str, str]) -> list[Conflict]:
    th = thresholds()
    band = float(th["flat_band_pct"])
    out = []
    for c in claims:
        dated = False
        if c.source in note_dates:
            dated = (AS_OF - date.fromisoformat(note_dates[c.source])).days > int(th["stale_note_days"])
        out.append(_check(c, facts, band, dated))
    return out


def _check(c: Claim, facts: FactTable, band: float, dated: bool) -> Conflict:
    F = facts.facts

    def known(fid):
        return fid in F and F[fid].value is not None

    if c.topic == "usage" and c.direction:
        if c.product_id:
            ids = [f"usage.{c.product_id}.yoy_pct"]
        else:
            ids = [k for k in F if k.startswith("usage.") and k.endswith(".yoy_pct")]
        ids = [i for i in ids if known(i)]
        if not ids:
            return Conflict(
                claim=c,
                verdict="uncheckable",
                dated=dated,
                explanation="no year-on-year usage figure available to check against",
            )
        dirs = {i: _dir(float(F[i].value), band) for i in ids}
        agree = [i for i, d in dirs.items() if d == c.direction]
        if len(agree) == len(ids):
            verdict = "supported"
        elif not agree:
            verdict = "contradicted"
        else:
            verdict = "partly_supported"
        obs = ", ".join(f"{i.split('.')[1]} {facts.display(i)}" for i in ids)
        return Conflict(
            claim=c,
            fact_ids=ids,
            verdict=verdict,
            dated=dated,
            explanation=f"claim says {c.direction}; year-on-year: {obs}",
        )

    if c.topic == "contract" and c.stated_magnitude_pct is not None:
        fid = "contract.renewal_opp.vs_current_arr_pct"
        if not known(fid):
            return Conflict(
                claim=c,
                verdict="uncheckable",
                dated=dated,
                explanation="no open renewal opportunity to compare with",
            )
        actual = float(F[fid].value)
        ok = abs(actual - c.stated_magnitude_pct) <= band
        return Conflict(
            claim=c,
            fact_ids=[fid],
            verdict="supported" if ok else "contradicted",
            dated=dated,
            explanation=f"claim says {c.stated_magnitude_pct:+.0f}%; CRM renewal opportunity is {facts.display(fid)} vs current ARR",
        )

    if c.topic == "support" and c.direction:
        fid = "support.tickets_change_pct"
        if not known(fid):
            return Conflict(
                claim=c, verdict="uncheckable", dated=dated, explanation="no ticket trend available"
            )
        d = _dir(float(F[fid].value), band)
        return Conflict(
            claim=c,
            fact_ids=[fid, "support.tickets_recent", "support.tickets_previous"],
            verdict="supported" if d == c.direction else "contradicted",
            dated=dated,
            explanation=f"claim says {c.direction}; ticket count change {facts.display(fid)}",
        )

    return Conflict(
        claim=c,
        verdict="uncheckable",
        dated=dated,
        explanation=f"{c.topic} claim; not checkable against data",
    )
