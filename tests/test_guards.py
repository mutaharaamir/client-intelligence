"""Mechanical guards for the hard rules in CLAUDE.md.

These exist so that generality is enforced by a test, not just by an instruction to the coding agent.
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "starter_pack"
GUARDED_DIRS = [ROOT / "src", ROOT / "config", ROOT / "prompts"]

ROW_ID_PATTERN = re.compile(r"\b(C0\d\d|K-\d{4}|L-\d{5}|U-\d{5}|T-\d{4}|O-\d{4}|N-\d{3})\b")


def _guarded_files():
    for d in GUARDED_DIRS:
        for p in d.rglob("*"):
            if p.is_file() and p.suffix in {".py", ".yaml", ".yml", ".md", ".json"}:
                yield p


def test_no_record_ids_in_code_config_or_prompts():
    """No client/contract/usage/ticket/opp/note IDs hard-coded anywhere the agent's logic lives."""
    offenders = []
    for p in _guarded_files():
        for i, line in enumerate(p.read_text().splitlines(), 1):
            if ROW_ID_PATTERN.search(line):
                offenders.append(f"{p.relative_to(ROOT)}:{i}: {line.strip()}")
    assert not offenders, "Hard-coded record IDs found:\n" + "\n".join(offenders)


def test_no_client_names_in_code_config_or_prompts():
    names = pd.read_csv(DATA / "clients.csv")["client_name"].tolist()
    # Distinctive first word of each name (e.g. 'Halden', 'Corvane') is enough to catch special-casing.
    tokens = {n.split()[0].lower() for n in names}
    offenders = []
    for p in _guarded_files():
        text = p.read_text().lower()
        for t in tokens:
            if re.search(rf"\b{re.escape(t)}\b", text):
                offenders.append(f"{p.relative_to(ROOT)}: '{t}'")
    assert not offenders, "Client names found:\n" + "\n".join(offenders)


def test_no_date_today():
    offenders = [
        str(p.relative_to(ROOT))
        for p in (ROOT / "src").rglob("*.py")
        if re.search(r"date\.today\(\)|datetime\.now\(\)\.date\(\)", p.read_text())
    ]
    assert not offenders, f"Use config.AS_OF, not today's date: {offenders}"
