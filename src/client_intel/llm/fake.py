"""Deterministic offline 'model' for tests and keyless demo runs (LLM_PROVIDER=fake).

It produces structurally valid outputs from the payload it is given, so the whole pipeline (planner, writer,
verifier, renderer) runs end to end without a key. It is not meant to write a good briefing.
"""

from __future__ import annotations

import json

from .client import LLMResponse

SECTION_PREFIXES = [
    (
        ("renewal", "where things stand", "risk"),
        (
            "contract.days_to_notice_deadline",
            "contract.days_since_notice_deadline",
            "contract.renewal_opp.vs_current_arr_pct",
            "contract.end_date",
            "contract.in_force",
        ),
    ),
    (("usage", "growth"), (".yoy_pct", ".utilisation_recent")),
    (("support", "relationship"), ("support.tickets_recent", "support.csat_avg_12m", "support.open_count")),
    (("white space", "new products"), (".score",)),
    (("pipeline", "told us"), ("opp.open_count", "notes.count")),
]


def _pick(facts: list[dict], needles: tuple[str, ...], n: int = 3) -> list[dict]:
    out = [f for f in facts if f["value"] != "unknown" and any(x in f["id"] for x in needles)]
    return out[:n]


def fake_complete(task: str, user: str) -> LLMResponse:
    p = json.loads(user.split("\n\nYour previous reply")[0])
    task = task.split(":")[0]
    if task == "extractor":
        out = {"claims": []}
    elif task == "planner":
        out = {
            "focus": "deterministic offline plan",
            "lead_findings": [],
            "rep_claims": [],
            "extra_tools": [],
        }
    elif task == "semantic_verifier":
        out = {"flags": []}
    elif task == "writer":
        facts = p["facts"]
        sections = []
        for s in p["sections"]:
            title = s["title"].lower()
            needles = next(
                (nd for keys, nd in SECTION_PREFIXES if any(k in title for k in keys)), ("profile.",)
            )
            picks = _pick(facts, needles) or _pick(facts, ("profile.",), 1)
            sections.append(
                {
                    "title": s["title"],
                    "bullets": [{"text": f"Figure: {{{{{f['id']}}}}}.", "cites": []} for f in picks],
                }
            )
        checks = [c for c in p.get("claim_checks", []) if c["verdict"] == "contradicted"]
        out = {
            "headline": [
                {"text": "Offline run: segment {{profile.segment}}, tier {{profile.tier}}.", "cites": []}
            ],
            "sections": sections,
            "check_before_you_go": [
                {
                    "text": "Check: " + " ".join(f"{{{{{fid}}}}}" for fid in c["fact_ids"]),
                    "cites": [c["source"]],
                }
                for c in checks
            ],
            "next_steps": [
                {
                    "text": "Confirm the account owner {{profile.account_owner}} has reviewed this.",
                    "cites": [],
                }
            ],
            "appendix": [],
        }
    else:
        out = {}
    text = json.dumps(out)
    return LLMResponse(
        text=text, input_tokens=len(user) // 4, output_tokens=len(text) // 4, model="fake-deterministic"
    )
