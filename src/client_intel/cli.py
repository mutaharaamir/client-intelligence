"""Command line: uv run brief "<client name or ID>" <trigger> [--context "..."] [--no-cache]"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .config import triggers
from .llm import LLM, LLMError
from .orchestrator import ResolutionError, run
from .planner import UnknownTrigger


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="brief", description="Generate a cited, verified client briefing.")
    ap.add_argument("client", help="client ID (e.g. as in clients.csv) or name as you'd type it")
    ap.add_argument("trigger", help=f"one of: {', '.join(triggers())}")
    ap.add_argument("--context", default="", help="optional free-text context from the rep")
    ap.add_argument("--no-cache", action="store_true", help="ignore cached LLM responses")
    ap.add_argument("--no-semantic", action="store_true", help="skip the advisory semantic LLM check")
    ap.add_argument(
        "--out", type=Path, default=None, help="output folder (default out/<client_id>_<trigger>/)"
    )
    a = ap.parse_args(argv)
    try:
        llm = LLM(use_cache=not a.no_cache)
        r = run(a.client, a.trigger, a.context, llm=llm, out_dir=a.out, semantic=not a.no_semantic)
    except (LLMError, ResolutionError, UnknownTrigger) as e:
        print(str(e), file=sys.stderr)
        return 2
    print(f"✓ {r.summary}")
    print(
        f"  briefing: {r.briefing_path}\n  evidence: {r.evidence_path}\n  trace:    {r.trace_path}\n  verification: {r.verification_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
