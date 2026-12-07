"""Verifier, comparator and end-to-end (fake LLM) tests."""

import json

import pytest

from client_intel.comparator import check_claims
from client_intel.facts import FactTable, fmt
from client_intel.llm import LLM, detect_provider
from client_intel.models import Bullet, Claim, Draft, Section
from client_intel.orchestrator import ResolutionError, run
from client_intel.tools import run_tool
from client_intel.verifier import verify

TOOLS = [
    "client_profile",
    "contract_status",
    "usage_trend",
    "support_summary",
    "opportunities",
    "meeting_notes",
    "data_quality",
]


@pytest.fixture(scope="module")
def c001():
    results = {t: run_tool(t, "C001") for t in TOOLS}
    return FactTable.build(list(results.values())), results


def _verify(facts, bullets, row_text=None):
    d = Draft(
        headline=[Bullet(text="Headline {{contract.arr_eur}}")],
        sections=[Section(title="S", bullets=bullets)],
    )
    return verify(d, facts, row_text or {}, ["S"])


# ---------- verifier ----------
def test_verifier_keeps_grounded_bullet(c001):
    facts, _ = c001
    clean, rep = _verify(facts, [Bullet(text="In-play usage is {{usage.ODDS_LIVE.yoy_pct}} year on year.")])
    assert len(clean.sections[0].bullets) == 1 and not rep.removed


def test_verifier_removes_literal_number(c001):
    facts, _ = c001
    clean, rep = _verify(facts, [Bullet(text="Usage fell 40% {{usage.ODDS_LIVE.yoy_pct}}.")])
    assert not clean.sections[0].bullets
    assert "number" in rep.removed[0].reasons[0]


def test_verifier_removes_unknown_placeholder(c001):
    facts, _ = c001
    clean, rep = _verify(facts, [Bullet(text="Churn probability is {{risk.churn_probability}}.")])
    assert not clean.sections[0].bullets and "unknown fact" in rep.removed[0].reasons[0]


def test_verifier_removes_uncited_and_fake_citation(c001):
    facts, _ = c001
    clean, rep = _verify(
        facts, [Bullet(text="The client is unhappy."), Bullet(text="They love us.", cites=["note:N-999"])]
    )
    assert not clean.sections[0].bullets and len(rep.removed) == 2


def test_verifier_normalises_bare_fact_id_citations_but_not_fake_ones(c001):
    # Found on the first real-model run: the writer put fact ids in `cites` instead of row citations.
    facts, _ = c001
    ok = Bullet(text="Usage is down {{usage.ODDS_LIVE.yoy_pct}}.", cites=["usage.ODDS_LIVE.yoy_pct"])
    ok2 = Bullet(text="Usage is down {{usage.ODDS_LIVE.yoy_pct}}.", cites=["{{usage.ODDS_LIVE.yoy_pct}}"])
    bad = Bullet(text="Usage is down {{usage.ODDS_LIVE.yoy_pct}}.", cites=["usage.ODDS_LIVE.made_up"])
    clean, rep = _verify(facts, [ok, ok2, bad])
    assert len(clean.sections[0].bullets) == 2 and len(rep.removed) == 1
    assert clean.sections[0].bullets[0].cites == ["calc:usage.ODDS_LIVE.yoy_pct"]


def test_contradiction_restored_when_writer_bullet_removed(fake_llm, tmp_path, monkeypatch):
    # If the writer raised a contradiction in a bullet the verifier then removed, code must still add it.
    import client_intel.orchestrator as orch

    real_write = orch.write_draft

    def broken_writer(*a, **k):
        draft, resp, dropped = real_write(*a, **k)
        draft.check_before_you_go = [
            Bullet(text="Streaming is up 99% per the note {{usage.STREAM.yoy_pct}}.", cites=["note:N-006"])
        ]
        return draft, resp, dropped

    claim = Claim(
        source="note:N-006", topic="usage", product_id="STREAM", direction="up", quote="up massively"
    )
    monkeypatch.setattr(orch, "extract_claims", lambda *a, **k: ([claim], [], []))
    monkeypatch.setattr(orch, "write_draft", broken_writer)
    r = run("C003", "meeting_prep", "", llm=fake_llm, out_dir=tmp_path, semantic=False, log=lambda *_: None)
    md = (r.out_dir / "briefing.md").read_text()
    check = md.split("## Check before you go")[1].split("## ")[0]
    ev = json.loads((r.out_dir / "evidence.json").read_text())
    cited = {s["cite"] for s in ev["sources"] if f"[{s['n']}]" in check}
    assert "up 99%" not in check and {"note:N-006", "calc:usage.STREAM.yoy_pct"} <= cited


def test_note_rows_citable_for_every_trigger(fake_llm, tmp_path):
    # The extractor reads notes for every trigger, so note rows must always be valid citations.
    from client_intel.config import triggers

    for t in triggers():
        r = run("C002", t, "", llm=fake_llm, out_dir=tmp_path / t, semantic=False, log=lambda *_: None)
        ev = json.loads((r.out_dir / "evidence.json").read_text())
        assert "meeting_notes" in ev["tool_outputs"], t


def test_verifier_allows_numbers_quoted_from_cited_note(c001):
    facts, results = c001
    note = results["meeting_notes"].data["notes"][-1]  # any real note
    row_text = {note["cite"]: "renewal basically agreed at around +10%, pending board"}
    clean, rep = _verify(
        facts, [Bullet(text='Notes say renewal is "around +10%".', cites=[note["cite"]])], row_text
    )
    assert clean.sections[0].bullets, rep.removed


def test_verifier_rejects_digits_taken_from_dates_and_ids_in_cited_text(c001):
    """Regression: a substring match let '3' and '2' through because they occur inside a cited record's
    dates and ID. Only whole numbers written in the record's text may be repeated."""
    facts, results = c001
    k = results["contract_status"].data["contracts"][0]["cite"]
    row_text = {k: "renewal contract, status expired, 2023-02-01 to 2025-01-31, auto-renew Y, K-0001"}
    clean, rep = _verify(
        facts, [Bullet(text="Renewal is 3 months late and worth 2 million.", cites=[k])], row_text
    )
    assert not clean.sections[0].bullets
    assert "3" in rep.removed[0].reasons[0] and "2" in rep.removed[0].reasons[0]


def test_verifier_allows_evidence_dates_and_priorities(c001):
    facts, _ = c001
    t = run_tool("support_summary", "C001").data["open_tickets"][0]
    clean, rep = _verify(
        facts,
        [
            Bullet(
                text="An open P1 ticket needs closing before 2026-12-02.",
                cites=[t["cite"], "calc:contract.notice_deadline"],
            )
        ],
    )
    assert clean.sections[0].bullets, rep.removed


def test_verifier_flags_missing_required_section(c001):
    facts, _ = c001
    d = Draft(headline=[Bullet(text="x {{contract.arr_eur}}")], sections=[])
    _, rep = verify(d, facts, {}, ["Renewal position"])
    assert rep.missing_sections == ["Renewal position"]


# ---------- formatting ----------
def test_fmt(c001):
    facts, _ = c001
    assert fmt(facts.facts["contract.arr_eur"]) == "€752,000"
    assert fmt(facts.facts["usage.ODDS_LIVE.yoy_pct"]) == "-40.0%"
    assert fmt(facts.facts["contract.days_to_notice_deadline"]) == "31 days"


# ---------- comparator ----------
def test_comparator_flags_note_contradicting_data():
    results = [run_tool(t, "C003") for t in ["usage_trend", "contract_status"]]
    facts = FactTable.build(results)
    up = Claim(source="note:x", topic="usage", product_id="STREAM", direction="up", quote="up massively")
    ten = Claim(source="note:x", topic="contract", stated_magnitude_pct=10, quote="around +10%")
    out = check_claims([up, ten], facts, {})
    assert out[0].verdict == "contradicted"
    assert out[1].verdict == "supported"  # CRM renewal opp is +10.0% vs ARR


def test_comparator_rep_context_growth_claim():
    facts = FactTable.build([run_tool("usage_trend", "C009")])
    c = Claim(source="rep_context", topic="usage", direction="up", quote="growing fast")
    assert check_claims([c], facts, {})[0].verdict == "supported"


def test_comparator_uncheckable_competitor():
    facts = FactTable.build([run_tool("usage_trend", "C001")])
    c = Claim(source="note:x", topic="competitor", quote="trialling another supplier")
    assert check_claims([c], facts, {})[0].verdict == "uncheckable"


# ---------- LLM layer ----------
def test_no_key_gives_actionable_message(monkeypatch, tmp_path):
    for k in [
        "ANTHROPIC_API_KEY",
        "OPENAI_API_KEY",
        "GEMINI_API_KEY",
        "OPENROUTER_API_KEY",
        "LLM_PROVIDER",
        "LLM_BASE_URL",
    ]:
        monkeypatch.setenv(k, "")
    monkeypatch.setattr("client_intel.llm.client.REPO_ROOT", tmp_path)  # no .env
    with pytest.raises(Exception, match="No LLM API key found"):
        detect_provider()


def test_provider_detected_from_named_key(monkeypatch, tmp_path):
    for k in [
        "ANTHROPIC_API_KEY",
        "GEMINI_API_KEY",
        "OPENROUTER_API_KEY",
        "LLM_PROVIDER",
        "LLM_MODEL",
        "LLM_BASE_URL",
    ]:
        monkeypatch.setenv(k, "")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.setattr("client_intel.llm.client.REPO_ROOT", tmp_path)
    cfg = detect_provider()
    assert cfg.name == "openai" and cfg.model


# ---------- end to end ----------
@pytest.fixture
def fake_llm(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "fake")
    return LLM(use_cache=False)


@pytest.mark.parametrize(
    "cid,trigger", [("C001", "at_risk"), ("C007", "renewal"), ("C004", "upsell"), ("C005", "meeting_prep")]
)
def test_end_to_end_fake(fake_llm, tmp_path, cid, trigger):
    r = run(cid, trigger, "", llm=fake_llm, out_dir=tmp_path, log=lambda *_: None)
    md = r.briefing_path.read_text()
    for heading in [
        "## Headline",
        "## Account snapshot",
        "## Check before you go",
        "## Recommended next steps",
    ]:
        assert heading in md
    # ancillary detail lives in verification.md, not the rep-facing briefing
    assert "## Verification notes" not in md and "## Data gaps & confidence" not in md
    assert "data confidence:" in md.splitlines()[1]
    vmd = r.verification_path.read_text()
    assert vmd.startswith("# Verification report") and "## Data gaps & confidence" in vmd
    ev = json.loads(r.evidence_path.read_text())
    assert ev["facts"] and "issues" in ev
    trace = json.loads(r.trace_path.read_text())
    assert any(s["name"].startswith("tool:") for s in trace["stages"])
    assert "{{" not in md  # every placeholder rendered


def test_unresolvable_client_stops(fake_llm, tmp_path):
    with pytest.raises(ResolutionError):
        run("Media", "renewal", llm=fake_llm, out_dir=tmp_path, log=lambda *_: None)


# ---------- numbered citations ----------
def test_citations_numbered_by_first_appearance_and_reused(c001):
    from client_intel.render import Citations, render_bullet

    facts, _ = c001
    fid = next(k for k in facts.facts if k.startswith("usage.") and k.endswith(".yoy_pct"))
    cit = Citations(facts, {"note:N-001": "Kick-off (2026-01-01): long body text"})
    first = render_bullet(Bullet(text=f"Usage {{{{{fid}}}}}.", cites=["note:N-001"]), facts, cit)
    again = render_bullet(Bullet(text=f"Still {{{{{fid}}}}}.", cites=[]), facts, cit)
    assert first == f"- Usage **{facts.display(fid)}** [1]. [2]"
    assert again == f"- Still **{facts.display(fid)}** [1]."
    e = {x["n"]: x for x in cit.entries()}
    assert e[1]["cite"] == facts.facts[fid].citation and e[1]["value"] == facts.display(fid)
    assert e[1]["input_rows"] == facts.facts[fid].source_rows
    assert e[2] == {
        "n": 2,
        "cite": "note:N-001",
        "value": None,
        "description": "Meeting note: Kick-off (2026-01-01)",
        "input_rows": [],
    }


def test_briefing_markers_resolve_through_sources(fake_llm, tmp_path):
    import re

    r = run("C003", "meeting_prep", "", llm=fake_llm, out_dir=tmp_path, semantic=False, log=lambda *_: None)
    md = r.briefing_path.read_text()
    ev = json.loads(r.evidence_path.read_text())
    body, sources_md = md.split("## Sources")
    used = {int(n) for n in re.findall(r"\[(\d+)\]", body)}
    assert used and used == {s["n"] for s in ev["sources"]}  # every marker has a source, none unused
    assert [s["n"] for s in ev["sources"]] == list(range(1, len(used) + 1))
    first_seen = [int(n) for n in re.findall(r"\[(\d+)\]", body)]
    # numbered by first appearance
    assert sorted(dict.fromkeys(first_seen)) == list(dict.fromkeys(first_seen))
    assert not re.search(r"\[(calc|contracts|usage|note|ticket|opp):", body)  # no inline citation ids left
    for s in ev["sources"]:
        assert f"| {s['n']} | `{s['cite']}` |" in sources_md


# ---------- writer salvage ----------
def test_salvage_keeps_valid_bullets_when_one_is_malformed():
    """Regression (DeepSeek run 3, C005): one malformed bullet used to drop the whole sections list."""
    from client_intel.writer import salvage_draft

    obj = {
        "headline": [{"text": "ok {{contract.arr_eur}}"}],
        "sections": [
            {"title": "A", "bullets": [{"text": "kept {{contract.arr_eur}}"}, {"cites": ["x"]}]},
            {"bullets": [{"text": "no title"}]},
            {
                "title": "B",
                "bullets": ["bare string", {"text": "one cite", "cites": "calc:contract.arr_eur"}],
            },
        ],
        "next_steps": [42],
    }
    d, dropped = salvage_draft(obj)
    assert [s.title for s in d.sections] == ["A", "B"]
    assert [b.text for b in d.sections[0].bullets] == ["kept {{contract.arr_eur}}"]
    assert d.sections[1].bullets[0].text == "bare string" and d.sections[1].bullets[0].cites == []
    assert d.sections[1].bullets[1].cites == ["calc:contract.arr_eur"]
    assert d.headline and not d.next_steps
    assert len(dropped) == 3  # the text-less bullet, the untitled section, the number in next_steps


def test_salvage_passes_valid_reply_through_unchanged():
    from client_intel.writer import salvage_draft

    obj = {"headline": [{"text": "x", "cites": ["a"]}], "sections": [{"title": "S", "bullets": []}]}
    d, dropped = salvage_draft(obj)
    assert d == Draft(**obj) and dropped == []


def test_malformed_writer_items_reported_and_raw_reply_traced(fake_llm, tmp_path, monkeypatch):
    import client_intel.orchestrator as orch

    real_write = orch.write_draft

    def sloppy_writer(*a, **k):
        draft, resp, _ = real_write(*a, **k)
        return draft, resp, ["sections, item 2: section without a title {}"]

    monkeypatch.setattr(orch, "write_draft", sloppy_writer)
    r = run("C001", "renewal", "", llm=fake_llm, out_dir=tmp_path, semantic=False, log=lambda *_: None)
    assert "malformed writer output" in (r.out_dir / "verification.md").read_text()
    trace = json.loads((r.out_dir / "trace.json").read_text())
    writer = next(s for s in trace["stages"] if s["name"] == "llm:writer")
    assert writer["llm_calls"][0]["reply"]


def test_flags_show_as_bare_mark_and_self_cleared_flags_are_ignored(fake_llm, tmp_path, monkeypatch):
    # The semantic check's reasons stay out of the briefing (a bare ⚠ only); a flag whose own reason says
    # there's no problem is ignored, but still listed in verification.md.
    import client_intel.verifier as ver

    real = ver.complete_json

    def fake_semantic(llm, task, *a, **k):
        if task != "semantic_verifier":
            return real(llm, task, *a, **k)
        flags = [
            {"id": "s1", "problem": "Overstates the trend in the cited figure."},
            {"id": "s2", "problem": "Looks odd but not a mismatch on its face — no flag."},
        ]
        return {"flags": flags}, []

    monkeypatch.setattr(ver, "complete_json", fake_semantic)
    r = run("C001", "at_risk", "", llm=fake_llm, out_dir=tmp_path, log=lambda *_: None)
    md = r.briefing_path.read_text()
    assert md.count(" ⚠") == 1 and "Overstates" not in md and "no flag" not in md
    ev = json.loads(r.evidence_path.read_text())
    assert ev["verification"]["flag_reasons_in_briefing_order"] == [
        "Overstates the trend in the cited figure."
    ]
    assert len(ev["verification"]["semantic_flags_ignored"]) == 1
    vmd = r.verification_path.read_text()
    assert "Overstates the trend" in vmd and "contradicted itself" in vmd
    assert "1 flagged" in md.splitlines()[1]
