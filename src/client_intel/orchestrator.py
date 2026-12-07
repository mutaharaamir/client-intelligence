"""The orchestrator: one fixed DAG, explicit stages, every stage traced.

  preflight -> resolve -> trigger config -> [tools ∥ notes extractor] -> planner -> extra tools
  -> fact table -> claim checks -> writer -> verifier (deterministic, then semantic) -> render

Where the LLM is used (and only there): extractor, planner, writer, semantic verifier.
Everything numeric is computed by tools; the LLM only plans, interprets and writes.
"""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from . import tools  # noqa: F401  (registers tools)
from .comparator import check_claims
from .config import AS_OF, OUT_DIR
from .extractor import extract_claims
from .facts import FactTable
from .llm import LLM
from .loader import load, with_extra_notes
from .models import Draft, ToolResult
from .planner import llm_plan, static_plan
from .render import build_row_text, conflict_bullets, render_markdown, render_value, render_verification
from .tools import resolve_client, run_tool
from .trace import Tracer
from .verifier import Removed, semantic_check, verify
from .writer import write_draft


class ResolutionError(ValueError):
    pass


@dataclass
class RunResult:
    client_id: str
    client_name: str
    trigger: str
    out_dir: Path
    briefing_path: Path
    evidence_path: Path
    trace_path: Path
    verification_path: Path
    summary: str
    totals: dict
    verification: dict


def run(
    client: str,
    trigger: str,
    rep_context: str = "",
    *,
    llm: LLM | None = None,
    use_cache: bool = True,
    out_dir: Path | None = None,
    semantic: bool = True,
    log=print,
    extra_notes: list[dict] | None = None,
) -> RunResult:
    llm = llm or LLM(use_cache=use_cache)
    tr = Tracer(llm.cfg)
    data = load()

    with tr.stage("preflight", provider=llm.label):
        llm.preflight()
    log(f"✓ Using {llm.label}")

    with tr.stage("resolve_client", query=client) as s:
        res = resolve_client(client, data)
        s.info.update(res.model_dump())
    if res.status != "resolved":
        cands = "; ".join(f"{c[0]} {c[1]} ({c[2]:.2f})" for c in res.candidates) or "none"
        raise ResolutionError(f"Could not resolve client {client!r} ({res.status}). Candidates: {cands}")
    cid, cname = res.client_id, res.client_name
    if res.method == "fuzzy":
        log(f"  Resolved {client!r} -> {cid} {cname} (match {res.score:.2f})")
    if extra_notes:  # notes supplied with the request (web page); a copy, the cached data is untouched
        data = with_extra_notes(data, cid, extra_notes, AS_OF)

    with tr.stage("trigger_config", trigger=trigger) as s:
        sp = static_plan(trigger)
        s.info["required_tools"] = sp["required_tools"]

    # ---- parallel: deterministic tools + LLM notes extractor --------------------------------------------
    results: dict[str, ToolResult] = {}

    def tool_job(name):
        with tr.stage(f"tool:{name}") as st:
            r = run_tool(name, cid, data)
            st.info.update(
                {"ok": r.ok, "facts": len(r.facts), "rows_used": len(r.rows_used), "error": r.error}
            )
            return name, r

    def extractor_job():
        with tr.stage("llm:extractor") as st:
            notes = run_tool("meeting_notes", cid, data)
            claims, responses, warnings = extract_claims(llm, notes, data)
            tr.llm(st, responses)
            st.info.update({"claims": len(claims), "warnings": warnings})
            return claims, notes

    with tr.stage("parallel_tools_and_extractor") as s, ThreadPoolExecutor(max_workers=8) as pool:
        futs = [pool.submit(tool_job, n) for n in sp["required_tools"]]
        fx = pool.submit(extractor_job)
        for f in futs:
            name, r = f.result()
            results[name] = r
        note_claims, notes_result = fx.result()
        # The extractor always reads the notes, so their rows must always be citable evidence, even for
        # triggers where meeting_notes is not a required tool (found on the first real-model run: upsell).
        results.setdefault("meeting_notes", notes_result)
        s.info["tools"] = list(results)

    facts = FactTable.build(list(results.values()))

    with tr.stage("llm:planner") as s:
        plan, responses, warnings = llm_plan(llm, sp, facts, rep_context, len(note_claims))
        tr.llm(s, responses)
        s.info.update({"plan": plan.model_dump(), "warnings": warnings})

    if plan.extra_tools:
        with tr.stage("extra_tools", tools=plan.extra_tools):
            for name in plan.extra_tools:
                results[name] = tool_job(name)[1]

    with tr.stage("fact_table") as s:
        facts = FactTable.build(list(results.values()))
        if rep_context:
            facts.valid_rows.add("rep_context")
        s.info.update(
            {"facts": len(facts.facts), "issues": len(facts.issues), "tool_errors": facts.tool_errors}
        )

    with tr.stage("claim_checks") as s:
        note_dates = (
            {n["cite"]: n["date"] for n in results["meeting_notes"].data.get("notes", [])}
            if results.get("meeting_notes") and results["meeting_notes"].ok
            else {}
        )
        checks = check_claims(note_claims + plan.rep_claims, facts, note_dates)
        s.info["verdicts"] = [
            {"source": c.claim.source, "quote": c.claim.quote, "verdict": c.verdict} for c in checks
        ]

    with tr.stage("llm:writer") as s:
        draft, responses, dropped = write_draft(llm, sp, plan, facts, results, checks, rep_context)
        tr.llm(s, responses)
        s.info["malformed_items_dropped"] = dropped

    row_text = build_row_text(results, rep_context)
    with tr.stage("verify:deterministic") as s:
        clean, report = verify(draft, facts, row_text, sp["trigger_sections"])
        # Fallback AFTER verification: any contradiction the writer did not raise, or raised in a bullet the
        # verifier removed, gets a templated bullet. These go through the same checks.
        added = conflict_bullets(clean, checks)
        if added:
            extra, extra_rep = verify(Draft(check_before_you_go=added), facts, row_text, [])
            clean.check_before_you_go += extra.check_before_you_go
            report.checked += extra_rep.checked
            report.removed += extra_rep.removed
        # Items the writer returned in a shape that could not be read: reported like removed bullets, so
        # nothing the writer said disappears without a trace in verification.md.
        for d in dropped:
            report.checked += 1
            report.removed.append(Removed(where="Writer reply", text=d, reasons=["malformed writer output"]))
        s.info.update({"summary": report.summary(), "conflict_bullets_added_by_code": len(added)})

    if semantic:
        with tr.stage("llm:semantic_verifier") as s:
            responses = semantic_check(llm, clean, facts, row_text, report, lambda t: render_value(t, facts))
            tr.llm(s, responses)
            s.info["flags"] = len(report.flags)

    with tr.stage("render") as s:
        md, sources, flag_reasons = render_markdown(
            client_id=cid,
            client_name=cname,
            trigger=trigger,
            question=sp["question"],
            model_label=llm.label,
            draft=clean,
            facts=facts,
            results=results,
            rep=report,
            rep_context=rep_context,
            row_text=row_text,
        )
        out = out_dir or (OUT_DIR / f"{cid}_{trigger}")
        out.mkdir(parents=True, exist_ok=True)
        evidence = {
            "request": {
                "client_query": client,
                "client_id": cid,
                "client_name": cname,
                "trigger": trigger,
                "rep_context": rep_context,
                "as_of": AS_OF.isoformat(),
            },
            "plan": {"static": sp, "llm": plan.model_dump()},
            "claim_checks": [c.model_dump() for c in checks],
            **facts.to_evidence(),
            "tool_outputs": {k: v.model_dump(exclude={"facts", "issues"}) for k, v in results.items()},
            "sources": sources,  # [n] markers in briefing.md -> citation, value, description, input rows
            "draft_before_verification": draft.model_dump(),
            "verification": {
                "summary": report.summary(),
                "removed": [r.__dict__ for r in report.removed],
                "missing_sections": report.missing_sections,
                "semantic_flags": report.flags,
                "semantic_flags_ignored": report.flags_ignored,
                "flag_reasons_in_briefing_order": flag_reasons,  # one per ⚠ in briefing.md
            },
        }
        (out / "briefing.md").write_text(md)
        (out / "verification.md").write_text(render_verification(cname, cid, trigger, report, results, facts))
        (out / "evidence.json").write_text(json.dumps(evidence, indent=2, default=str, ensure_ascii=False))
    (out / "trace.json").write_text(json.dumps(tr.to_dict(), indent=2, default=str))

    t = tr.totals()
    cost = f"${t['cost_usd']:.4f}" if t["cost_usd"] is not None else "cost unknown (no price configured)"
    summary = (
        f"{cid} {trigger}: {report.summary()} | {t['llm_calls']} LLM calls ({t['llm_calls_cached']} cached), "
        f"{t['input_tokens']}+{t['output_tokens']} tokens, {cost}, {t['seconds']}s"
    )
    return RunResult(
        cid,
        cname,
        trigger,
        out,
        out / "briefing.md",
        out / "evidence.json",
        out / "trace.json",
        out / "verification.md",
        summary,
        t,
        evidence["verification"],
    )
