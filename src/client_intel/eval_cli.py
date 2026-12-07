"""Evaluation runner: uv run brief-eval [--run NAME] [--sweep] [--no-cache] [--only R1,R3]

Runs the cases in eval/cases.yaml (or, with --sweep, every client x every trigger with generic checks
only), then writes eval/results.md and eval/results.json. With --run NAME, everything goes to
eval/runs/NAME/ instead: results.md, results.json and the briefings under out/, so runs on different models
sit side by side.

Checks per run
  numbers     independent scan (eval/number_scan.py, no shared code): every number in briefing.md is in evidence.json
  citations   every bullet in the written sections has a citation, and every citation exists in evidence.json
  sections    all required headings present
  must_cite   per-case: the writer surfaced the key signals (citations checked, see cases.yaml)
  headline    per-case: headline contains an expected verdict word
  gaps        per-case: the data gaps section (in verification.md) discloses the planted data problem
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
import time
from functools import cache
from pathlib import Path

import yaml

from .config import OUT_DIR, REPO_ROOT, triggers
from .llm import LLM, LLMError
from .loader import load
from .orchestrator import run

EVAL_DIR = REPO_ROOT / "eval"
CODE_SECTIONS = {"Account snapshot", "Sources"}
CITE = re.compile(r"\[([a-z_]+:[^\]]+|rep_context)\]")  # old-style inline citation


@cache
def _number_scan():
    """The independent scanner module (eval/number_scan.py): scan() and parse_sources()."""
    spec = importlib.util.spec_from_file_location("number_scan", EVAL_DIR / "number_scan.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def line_cites(line: str, sources: dict[int, str]) -> list[str]:
    """Citations on a line: [n] markers resolved through the Sources table (an unmatched marker comes back as
    "[n]", which is never a valid citation), plus any old-style inline citations."""
    marker = _number_scan().MARKER
    return [sources.get(int(n), f"[{n}]") for n in marker.findall(line)] + CITE.findall(line)


def split_sections(md: str) -> dict[str, str]:
    out, cur = {}, None
    for line in md.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
            out[cur] = ""
        elif cur:
            out[cur] += line + "\n"
    return out


def valid_citations(ev: dict) -> set[str]:
    valid = {f["citation"] for f in ev["facts"].values()} | {f"calc:{k}" for k in ev["facts"]}
    s = json.dumps(ev)
    valid |= set(re.findall(r'"([a-z_]+:[A-Z0-9][A-Za-z0-9_\-]*)"', s))
    if ev["request"].get("rep_context"):
        valid.add("rep_context")
    return valid


def check_run(run_dir: Path, case: dict, trigger_sections: list[str]) -> dict:
    md = (run_dir / "briefing.md").read_text()
    ev = json.loads((run_dir / "evidence.json").read_text())
    secs = split_sections(md)
    written = {k: v for k, v in secs.items() if k not in CODE_SECTIONS}
    written_text = "\n".join(written.values())
    checks: dict[str, dict] = {}

    bad_nums = _number_scan().scan(md, ev)
    checks["numbers"] = {
        "pass": not bad_nums,
        "detail": [f"{b['token']} in: {b['line'][:100]}" for b in bad_nums],
    }

    valid = valid_citations(ev)
    sources = _number_scan().parse_sources(md)
    uncited, invalid = [], []
    for title, body in written.items():
        for line in body.splitlines():
            if (
                line.startswith("- ")
                and "No conflicts found" not in line
                and "nothing verifiable" not in line
            ):
                cites = line_cites(line, sources)
                if not cites:
                    uncited.append(f"{title}: {line[:90]}")
                invalid += [c for c in cites if c not in valid]
    checks["citations"] = {
        "pass": not uncited and not invalid,
        "detail": [f"uncited: {u}" for u in uncited] + [f"invalid: {c}" for c in invalid],
    }

    required = [
        "Headline",
        "Account snapshot",
        *trigger_sections,
        "Check before you go",
        "Recommended next steps",
        "Sources",
    ]
    missing = [r for r in required if r not in secs]
    checks["sections"] = {"pass": not missing, "detail": missing}

    if case.get("must_cite_any"):
        cited = {c for line in written_text.splitlines() for c in line_cites(line, sources)}
        miss = [g for g in case["must_cite_any"] if not cited & set(g)]
        checks["must_cite"] = {"pass": not miss, "detail": [f"none of {g}" for g in miss]}
    if case.get("headline_any"):
        h = secs.get("Headline", "").lower()
        ok = any(w.lower() in h for w in case["headline_any"])
        checks["headline"] = {
            "pass": ok,
            "detail": [] if ok else [f"headline lacks any of {case['headline_any']}"],
        }
    if case.get("gaps_contains"):
        vpath = run_dir / "verification.md"
        vsecs = split_sections(vpath.read_text()) if vpath.exists() else {}
        g = (vsecs.get("Data gaps & confidence") or secs.get("Data gaps & confidence", "")).lower()
        miss = [s for s in case["gaps_contains"] if s.lower() not in g]
        checks["gaps"] = {"pass": not miss, "detail": miss}
    return checks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="brief-eval")
    ap.add_argument("--sweep", action="store_true", help="every client x every trigger, generic checks only")
    ap.add_argument("--only", default="", help="comma-separated case ids")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--no-semantic", action="store_true")
    ap.add_argument(
        "--run", default="", help="write results and briefings to eval/runs/<name>/, e.g. deepseek"
    )
    a = ap.parse_args(argv)

    try:
        llm = LLM(use_cache=not a.no_cache)
        llm.preflight()
    except LLMError as e:
        print(e, file=sys.stderr)
        return 2
    print(f"✓ Using {llm.label}")

    if a.sweep:
        cases = [
            {"id": f"{c}-{t}", "client": c, "trigger": t, "context": ""}
            for c in load()["clients"]["client_id"]
            for t in triggers()
        ]
        out_root, results_name = OUT_DIR / "_sweep", "sweep_results"
    else:
        cases = yaml.safe_load((EVAL_DIR / "cases.yaml").read_text())["cases"]
        out_root, results_name = OUT_DIR, "results"
    results_dir = EVAL_DIR
    if a.run:
        results_dir = EVAL_DIR / "runs" / a.run
        out_root = results_dir / ("out_sweep" if a.sweep else "out")
        results_dir.mkdir(parents=True, exist_ok=True)
    if a.only:
        keep = set(a.only.split(","))
        cases = [c for c in cases if c["id"] in keep]

    rows = []
    for case in cases:
        t0 = time.time()
        try:
            r = run(
                case["client"],
                case["trigger"],
                case.get("context", ""),
                llm=llm,
                semantic=not a.no_semantic,
                out_dir=out_root / f"{case['id']}",
                log=lambda *_: None,
            )
            checks = check_run(r.out_dir, case, [s["title"] for s in triggers()[case["trigger"]]["sections"]])
            row = {
                "id": case["id"],
                "client_id": r.client_id,
                "trigger": case["trigger"],
                "ok": True,
                "checks": checks,
                "verification": r.verification["summary"],
                "removed": r.verification["removed"],
                "flags": r.verification["semantic_flags"],
                "totals": r.totals,
                "out_dir": str(r.out_dir.relative_to(REPO_ROOT)),
            }
        except Exception as e:  # noqa: BLE001 - an eval run failing is a result, not a crash
            row = {
                "id": case["id"],
                "trigger": case["trigger"],
                "ok": False,
                "error": f"{type(e).__name__}: {e}",
                "checks": {},
                "totals": {"seconds": round(time.time() - t0, 1)},
            }
        status = "PASS" if row["ok"] and all(c["pass"] for c in row["checks"].values()) else "FAIL"
        print(
            f"{status} {case['id']:<20} "
            + " ".join(f"{k}={'ok' if v['pass'] else 'X'}" for k, v in row["checks"].items())
            + (f" ERROR {row.get('error')}" if not row["ok"] else "")
        )
        rows.append(row)

    (results_dir / f"{results_name}.json").write_text(
        json.dumps({"provider": llm.label, "rows": rows}, indent=2, default=str)
    )
    results_md = results_dir / f"{results_name}.md"
    results_md.write_text(render_results(rows, llm.label, a.sweep))
    n_pass = sum(1 for r in rows if r["ok"] and all(c["pass"] for c in r["checks"].values()))
    print(f"{n_pass}/{len(rows)} runs passed all checks -> {results_md.relative_to(REPO_ROOT)}")
    return 0 if n_pass == len(rows) else 1


def render_results(rows: list[dict], provider: str, sweep: bool) -> str:
    names = ["numbers", "citations", "sections", "must_cite", "headline", "gaps"]
    lines = [
        f"# Eval results ({'sweep: every client x trigger' if sweep else 'case matrix'})",
        "",
        f"Provider: {provider}",
        "",
        "| case | client | trigger | "
        + " | ".join(names)
        + " | removed | flagged | tokens in/out | cost $ | s |",
        "|---" * (len(names) + 8) + "|",
    ]
    for r in rows:
        c = r["checks"]
        cells = [("✅" if c[n]["pass"] else "❌") if n in c else "–" for n in names]
        t = r.get("totals", {})
        cost = t.get("cost_usd")
        lines.append(
            f"| {r['id']} | {r.get('client_id', '?')} | {r['trigger']} | "
            + " | ".join(cells)
            + f" | {len(r.get('removed', []))} | {len(r.get('flags', []))} | {t.get('input_tokens', 0)}/{t.get('output_tokens', 0)}"
            f" | {'' if cost is None else f'{cost:.4f}'} | {t.get('seconds', '')} |"
        )
    total_cost = [r.get("totals", {}).get("cost_usd") for r in rows]
    if all(x is not None for x in total_cost):
        lines += ["", f"Total cost: ${sum(total_cost):.4f}"]
    lines += ["", "## Failures and removals", ""]
    for r in rows:
        if not r["ok"]:
            lines.append(f"- **{r['id']}** run error: {r['error']}")
        for n, chk in r["checks"].items():
            if not chk["pass"]:
                lines.append(f"- **{r['id']}** {n}: " + "; ".join(map(str, chk["detail"]))[:400])
        for rm in r.get("removed", []):
            lines.append(
                f'- **{r["id"]}** verifier removed ({rm["where"]}): "{rm["text"][:120]}" — {"; ".join(rm["reasons"])}'
            )
        for f in r.get("flags", []):
            lines.append(f"- **{r['id']}** semantic flag ({f['where']}): {f['problem']}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
