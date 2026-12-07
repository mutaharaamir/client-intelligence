"""Tool tests. Expected values were computed independently during data profiling (scratch pandas scripts),
not by running these tools, so the tests check the implementation rather than restate it."""

import pytest

from client_intel.loader import load
from client_intel.tools import REGISTRY, resolve_client, run_tool


def facts(tool, cid):
    r = run_tool(tool, cid)
    assert r.ok, r.error
    return {f.fact_id: f for f in r.facts}, r


# ---------- loader / cleaning ----------
def test_cleaning_log_catches_planted_duplicates():
    log = load().cleaning_log
    dropped = {(i.table, i.client_id) for i in log if i.kind == "duplicate_row"}
    assert (
        ("usage", "C006") in dropped and ("contracts", "C006") in dropped and ("tickets", "C010") in dropped
    )
    assert len(load()["usage"]) == 1990 and len(load()["contracts"]) == 45 and len(load()["tickets"]) == 288


# ---------- resolve ----------
@pytest.mark.parametrize(
    "q,cid",
    [
        ("C009", "C009"),
        ("c009", "C009"),
        ("Halden Bet", "C001"),
        ("Brenmoor League", "C003"),
        ("oakhurst cricket board", "C011"),
    ],
)
def test_resolve(q, cid):
    r = resolve_client(q)
    assert r.status == "resolved" and r.client_id == cid


def test_resolve_ambiguous_and_missing():
    assert resolve_client("Media").status == "ambiguous"
    assert resolve_client("Totally Unknown Co").status in {"not_found", "ambiguous"}


# ---------- contract ----------
def test_contract_c001_deadlines_and_renewal_gap():
    f, _ = facts("contract_status", "C001")
    assert f["contract.in_force"].value is True
    assert f["contract.arr_eur"].value == 752000
    assert f["contract.notice_deadline"].value == "2026-12-02"
    assert f["contract.days_to_notice_deadline"].value == 31
    assert f["contract.renewal_opp.amount_eur"].value == 541500
    assert f["contract.renewal_opp.vs_current_arr_pct"].value == pytest.approx(-28.0, abs=0.1)
    assert f["contract.arr_change_pct_last_renewal"].value == pytest.approx(8.7, abs=0.1)


def test_contract_c007_lapsed_with_pending():
    f, r = facts("contract_status", "C007")
    assert f["contract.in_force"].value is False
    assert f["contract.last_contract_end_date"].value == "2026-09-30"
    assert f["contract.pending_count"].value == 1
    assert "contract.arr_eur" not in f  # pending ARR must not be reported as current
    assert any(i.kind == "no_contract_in_force" for i in r.issues)


def test_contract_dedupe_does_not_double_count_c006():
    f, _ = facts("contract_status", "C006")
    assert f["contract.arr_eur"].value == 176000


def test_passed_notice_deadline_is_days_since_not_negative_c003():
    # K-0005 ends 2026-12-31 with 90 days' notice: deadline 2026-10-02, 30 days before as_of.
    f, _ = facts("contract_status", "C003")
    assert f["contract.notice_deadline"].value == "2026-10-02"
    assert f["contract.notice_deadline_passed"].value is True
    assert f["contract.days_since_notice_deadline"].value == 30
    assert "contract.days_to_notice_deadline" not in f


def test_overdue_opportunity_is_days_past_not_negative_c007():
    # O-0005 is still in Negotiation; its expected close 2026-09-30 is 32 days before as_of.
    f, _ = facts("opportunities", "C007")
    assert f["opp.O-0005.days_past_expected_close"].value == 32
    assert "opp.O-0005.days_to_expected_close" not in f


# ---------- usage ----------
def test_usage_c001_in_play_decline():
    f, _ = facts("usage_trend", "C001")
    assert f["usage.ODDS_LIVE.yoy_pct"].value == pytest.approx(-40.0, abs=0.5)
    assert f["usage.LIVE_DATA.yoy_pct"].value == pytest.approx(-36, abs=1)
    assert f["usage.ODDS_LIVE.utilisation_recent"].value == pytest.approx(0.58, abs=0.01)


def test_usage_c003_streaming_decline_contradicts_note():
    f, _ = facts("usage_trend", "C003")
    assert f["usage.STREAM.yoy_pct"].value == pytest.approx(-23, abs=1)


def test_usage_c002_streaming_overage():
    f, _ = facts("usage_trend", "C002")
    assert f["usage.STREAM.utilisation_recent"].value == pytest.approx(1.33, abs=0.01)
    assert f["usage.STREAM.months_over_included_12m"].value >= 3
    assert f["usage.STREAM.est_overage_eur_12m"].value > 0


def test_usage_c005_missing_month_is_gap_not_zero():
    f, r = facts("usage_trend", "C005")
    assert "2026-03" in f["usage.STREAM.missing_months"].value
    assert any(i.kind == "missing_month" for i in r.issues)


def test_usage_c004_short_history_has_no_yoy():
    f, r = facts("usage_trend", "C004")
    assert f["usage.LIVE_DATA.yoy_pct"].value is None
    assert f["usage.LIVE_DATA.months_of_data"].value == 2
    assert any(i.kind == "short_history" for i in r.issues)


def test_usage_c007_blank_included_units_flags_no_contract():
    f, r = facts("usage_trend", "C007")
    assert f["usage.LIVE_DATA.utilisation_recent"].value is None
    assert any(i.kind == "usage_without_contract" for i in r.issues)


def test_usage_c006_duplicate_month_counted_once():
    f, _ = facts("usage_trend", "C006")
    # recent window Aug-Oct 2026; Aug appears twice in raw data with 2176 units
    raw = load()["usage"]
    rows = raw[
        (raw.client_id == "C006")
        & (raw.product_id == "LIVE_DATA")
        & raw.month.isin(["2026-08", "2026-09", "2026-10"])
    ]
    assert len(rows) == 3
    assert f["usage.LIVE_DATA.recent_units"].value == rows.units_used.sum()


# ---------- support ----------
def test_support_c001():
    f, r = facts("support_summary", "C001")
    assert f["support.open_count"].value == 2
    assert f["support.tickets_recent"].value == 7 and f["support.tickets_previous"].value == 2
    assert f["support.csat_avg_12m"].value == pytest.approx(2.22, abs=0.01)


def test_support_ticket_about_unheld_product():
    _, r = facts("support_summary", "C002")
    assert any(t["product_id"] == "WIDGETS" for t in r.data["tickets_about_products_not_held"])


# ---------- whitespace ----------
def test_whitespace_c002_widgets_ranks_first_fan_insights_flagged_lost():
    _, r = facts("whitespace", "C002")
    cands = r.data["candidates"]
    assert cands[0]["product_id"] == "WIDGETS"
    fan = next(c for c in cands if c["product_id"] == "FAN_INSIGHTS")
    assert fan["lost_opps"]


def test_whitespace_prerequisite_parsed():
    _, r = facts("whitespace", "C003")  # a league holding no live data feed
    odds_live = next(c for c in r.data["candidates"] if c["product_id"] == "ODDS_LIVE")
    assert "LIVE_DATA" in odds_live["prerequisites_missing"]


# ---------- notes / quality ----------
def test_notes_and_quality():
    f, _ = facts("meeting_notes", "C001")
    assert f["notes.count"].value == 3
    _, r = facts("meeting_notes", "C004")
    assert any(i.kind == "no_notes" for i in r.issues)
    _, r = facts("data_quality", "C005")
    assert any(i.kind == "history_truncated" for i in r.issues)


# ---------- every tool, every client ----------
@pytest.mark.parametrize("tool", sorted(REGISTRY))
def test_every_tool_runs_for_every_client_and_cites_rows(tool):
    for cid in load()["clients"]["client_id"]:
        r = run_tool(tool, cid)
        assert r.ok, f"{tool} failed for {cid}: {r.error}"
        for fct in r.facts:
            if fct.value is not None and not fct.fact_id.startswith(("usage.window", "support.window")):
                assert fct.source_rows, f"{tool}/{cid}: {fct.fact_id} has no source rows"


def test_no_negative_day_counts_for_any_client():
    """A negative day count renders as e.g. 'passed -31 days ago'; tools must emit a 'days since' fact."""
    for cid in load()["clients"]["client_id"]:
        for tool in sorted(REGISTRY):
            for fct in run_tool(tool, cid).facts:
                if fct.unit == "days" and fct.value is not None:
                    assert fct.value >= 0, f"{tool}/{cid}: {fct.fact_id} = {fct.value}"
