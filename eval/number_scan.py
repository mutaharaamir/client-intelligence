"""Independent unsupported-number scan.

Deliberately shares NO code with the agent (no imports from client_intel): it reads only the rendered
briefing.md and the saved evidence.json, so it tests the verifier and renderer instead of trusting them.

Rule: every number that appears in the briefing (outside citation brackets) must appear somewhere in the
evidence file — as a fact's display string, a raw value, or inside evidence text (issue details, record text,
the request). Dates are matched as strings; other numbers are compared numerically after normalising
currency symbols, thousands separators, signs and percent signs.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

CITATION = re.compile(r"\[[a-z_]+:[^\]]+\]|\[rep_context\]")
DATE = re.compile(r"\b\d{4}-\d{2}(?:-\d{2})?\b")
NUM = re.compile(r"[-+−]?€?\d[\d,]*(?:\.\d+)?%?")


def _norm(tok: str) -> float | None:
    t = tok.replace("−", "-").replace("€", "").replace(",", "").replace("%", "").replace("+", "")
    try:
        return round(float(t), 6)
    except ValueError:
        return None


def _strings(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v)
    elif obj is not None:
        yield str(obj)


def evidence_numbers(ev: dict) -> tuple[set[float], set[str]]:
    nums: set[float] = set()
    dates: set[str] = set()
    for s in _strings(ev):
        dates.update(DATE.findall(s))
        for tok in NUM.findall(DATE.sub(" ", s)):
            v = _norm(tok)
            if v is not None:
                nums.add(v)
                nums.add(abs(v))
    return nums, dates


def scan(briefing_md: str, evidence: dict) -> list[dict]:
    """Return unsupported numbers as [{line_no, token, line}]."""
    nums, dates = evidence_numbers(evidence)
    bad = []
    for i, line in enumerate(briefing_md.splitlines(), 1):
        text = CITATION.sub(" ", line)
        for d in DATE.findall(text):
            if d not in dates:
                bad.append({"line_no": i, "token": d, "line": line.strip()})
        text = DATE.sub(" ", text)
        text = re.sub(r"\bP[1-4]\b", " ", text)  # ticket priority labels
        text = re.sub(
            r"\b[A-Z]{1,2}-\d{3,5}\b",
            lambda m: " " if m.group(0) in json.dumps(evidence) else m.group(0),
            text,
        )
        for tok in NUM.findall(text):
            v = _norm(tok)
            if v is None:
                continue
            if v not in nums and abs(v) not in nums:
                bad.append({"line_no": i, "token": tok, "line": line.strip()})
    return bad


def main() -> int:
    run_dir = Path(sys.argv[1])
    bad = scan((run_dir / "briefing.md").read_text(), json.loads((run_dir / "evidence.json").read_text()))
    for b in bad:
        print(f"line {b['line_no']}: {b['token']!r} not in evidence  | {b['line'][:120]}")
    print(f"{len(bad)} unsupported number(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
