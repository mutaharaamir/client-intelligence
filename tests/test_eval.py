"""The eval's independent number scan must catch numbers that are not in the evidence."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("number_scan", ROOT / "eval" / "number_scan.py")
ns = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ns)

EV = {
    "request": {"as_of": "2026-11-01"},
    "facts": {
        "a": {"value": -40.0, "display": "-40.0%", "citation": "calc:a"},
        "b": {"value": 752000, "display": "€752,000", "citation": "contracts:K-0002"},
    },
}


def test_scan_accepts_evidence_numbers():
    md = "- Usage **-40.0%** [calc:a]; ARR **€752,000** [contracts:K-0002], as of 2026-11-01."
    assert ns.scan(md, EV) == []


def test_scan_catches_invented_number_and_date():
    md = "- Usage fell 35% and ARR is €800,000 by 2027-03-01 [calc:a]"
    toks = {b["token"] for b in ns.scan(md, EV)}
    assert {"35%", "€800,000", "2027-03-01"} <= toks


def test_scan_ignores_numbers_inside_citations():
    assert ns.scan("- see [usage:U-12345]", EV) == []


SOURCES = "\n## Sources\n| # | Source | Value | What it is | Input rows |\n|---|---|---|---|---|\n| 1 | `calc:a` | -40.0% | x | usage:U-1, usage:U-2 +4 more |\n| 2 | `contracts:K-0002` | | y | |\n"


def test_scan_ignores_numbered_markers_with_a_source():
    md = "- Usage **-40.0%** [1]; ARR **€752,000** [2].\n" + SOURCES
    assert ns.parse_sources(md) == {1: "calc:a", 2: "contracts:K-0002"}
    assert ns.scan(md, EV) == []


def test_scan_flags_marker_without_a_source():
    md = "- Usage **-40.0%** [1], see also [77].\n" + SOURCES
    assert {b["token"] for b in ns.scan(md, EV)} == {"77"}
