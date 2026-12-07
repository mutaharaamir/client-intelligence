"""The local web UI: page and API served, a run through the fake model, and the Markdown converter."""

import json
import threading
import urllib.request

import pytest

from client_intel.ui import make_server, md_to_html


@pytest.fixture
def server(monkeypatch, tmp_path):
    monkeypatch.setenv("LLM_PROVIDER", "fake")
    srv = make_server(port=0, out_root=tmp_path)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}", tmp_path
    srv.shutdown()
    srv.server_close()


def _get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.status, r.read().decode()


def _post(url, body):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def test_page_and_meta(server):
    base, _ = server
    status, page = _get(base + "/")
    assert status == 200 and 'id="form"' in page
    meta = json.loads(_get(base + "/api/meta")[1])
    assert len(meta["clients"]) == 25
    assert {t["name"] for t in meta["triggers"]} == {"renewal", "meeting_prep", "upsell", "at_risk"}
    assert meta["provider"] and meta["provider_error"] is None


def test_brief_runs_end_to_end(server):
    base, out = server
    r = _post(base + "/api/brief", {"client": "Halden Bet", "trigger": "at_risk", "context": ""})
    assert r["status"] == "ok"
    assert "<h2>Headline</h2>" in r["briefing_html"] and 'id="src-1"' in r["briefing_html"]
    assert r["verification_html"].startswith("<h1>Verification report")
    run_dir = out / f"{r['client_id']}_at_risk"
    assert (run_dir / "briefing.md").exists() and (run_dir / "verification.md").exists()


def test_ambiguous_client_returns_candidates(server):
    base, _ = server
    r = _post(base + "/api/brief", {"client": "Media", "trigger": "renewal"})
    assert r["status"] == "ambiguous" and len(r["candidates"]) >= 2


def test_bad_trigger_is_an_error_not_a_crash(server):
    base, _ = server
    r = _post(base + "/api/brief", {"client": "Halden Bet", "trigger": "nope"})
    assert r["status"] == "error" and "nope" in r["error"]


def test_md_to_html_subset():
    md = (
        "# Title\n*As of 2026-11-01*\n\n> **Q:** why?  \n> **C:** none\n\n## Headline\n"
        "- Usage is **-22.6%** [1] ⚠ *misstates it*\n- Uses `code` & <tag>\n\n"
        "## Sources\n| # | Citation |\n|---|---|\n| 1 | `calc:x` |\n\n---\n"
    )
    h = md_to_html(md)
    assert "<h1>Title</h1>" in h and "<em>As of 2026-11-01</em>" in h
    assert "<blockquote><strong>Q:</strong> why?<br><strong>C:</strong> none</blockquote>" in h
    assert '<a class="cite" href="#src-1" data-n="1">[1]</a>' in h
    assert '<span class="flag">⚠ misstates it</span>' in h
    assert "<code>code</code> &amp; &lt;tag&gt;" in h
    assert '<tr id="src-1"><td>1</td><td><code>calc:x</code></td></tr>' in h
    assert "<hr>" in h


def test_bare_flag_mark_gets_its_reason():
    h = md_to_html("- Usage is up [1] ⚠\n- Fine [2]\n- Also odd ⚠", ["first <reason>", "second"])
    assert h.count('class="flagmark"') == 2
    assert 'data-reason="first &lt;reason&gt;"' in h and 'data-reason="second"' in h
    assert "first" not in md_to_html("- Usage is up ⚠")  # no reasons given: plain mark


def test_pasted_note_added_for_this_run_only():
    from datetime import date

    from client_intel.loader import load, with_extra_notes
    from client_intel.tools import run_tool

    base = load()
    n_before = len(base["notes"])
    data = with_extra_notes(
        base, "C001", [{"title": "Call", "date": "2026-10-30", "body": "Usage is up."}], date(2026, 11, 1)
    )
    notes = run_tool("meeting_notes", "C001", data).data["notes"]
    pasted = [n for n in notes if n["cite"] == "note:PASTED-1"]
    assert pasted and pasted[0]["body"] == "Usage is up." and pasted[0]["date"] == "2026-10-30"
    assert notes[0]["cite"] == "note:PASTED-1"  # newest first
    assert len(load()["notes"]) == n_before and "PASTED-1" not in load().note_bodies  # cache untouched
    with pytest.raises(ValueError):
        with_extra_notes(base, "C001", [{"date": "2026-12-01", "body": "future"}], date(2026, 11, 1))


def test_brief_with_pasted_note(server):
    base, out = server
    note = {"title": "Quick call", "date": "2026-10-28", "body": "They said streaming is growing fast."}
    r = _post(base + "/api/brief", {"client": "C003", "trigger": "meeting_prep", "notes": [note]})
    assert r["status"] == "ok"
    ev = json.loads((out / "C003_meeting_prep" / "evidence.json").read_text())
    assert "note:PASTED-1" in json.dumps(ev)
    bad = _post(
        base + "/api/brief",
        {"client": "C003", "trigger": "meeting_prep", "notes": [{**note, "date": "2027-01-01"}]},
    )
    assert bad["status"] == "error" and "date" in bad["error"]


def test_pasted_note_claim_is_checked_against_data(monkeypatch, tmp_path):
    # The fake model extracts no claims, so feed one in as if the extractor read it from the pasted note.
    import client_intel.orchestrator as orch
    from client_intel.llm import LLM
    from client_intel.models import Claim

    monkeypatch.setenv("LLM_PROVIDER", "fake")
    claim = Claim(
        source="note:PASTED-1", topic="usage", product_id="STREAM", direction="up", quote="growing fast"
    )
    monkeypatch.setattr(orch, "extract_claims", lambda *a, **k: ([claim], [], []))
    note = {"title": "Quick call", "date": "2026-10-28", "body": "They said streaming is growing fast."}
    r = orch.run(
        "C003",
        "meeting_prep",
        "",
        llm=LLM(use_cache=False),
        out_dir=tmp_path,
        semantic=False,
        log=lambda *_: None,
        extra_notes=[note],
    )
    ev = json.loads((r.out_dir / "evidence.json").read_text())
    check = next(c for c in ev["claim_checks"] if c["claim"]["source"] == "note:PASTED-1")
    assert check["verdict"] == "contradicted" and check["dated"] is False
    md = (r.out_dir / "briefing.md").read_text()
    assert "note:PASTED-1" in md.split("## Sources")[1]  # cited in the briefing, listed under Sources
