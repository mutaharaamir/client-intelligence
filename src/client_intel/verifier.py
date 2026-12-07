"""Verifier.

Deterministic checks (gate): a bullet that fails is REMOVED from the briefing and listed in verification.md,
a separate file next to the briefing. There is no repair loop: removal keeps the briefing safe (nothing
unsupported reaches the rep), listing keeps it honest (nothing is hidden), and no second LLM round keeps runs
cheap and deterministic.
  1. every {{placeholder}} resolves to a fact in the evidence
  2. no literal numbers in the prose. Allowed: P1-P4 priority labels, cited record IDs, dates that appear in
     the evidence, and numbers written as whole numbers in the text of a record the bullet cites (e.g. a
     quote). Digits inside that record's dates and IDs do not count
  3. every bullet has at least one citation (placeholders count), and every citation exists in the evidence
  4. required sections are present (missing ones are flagged; nothing to remove)

Semantic check (advisory): one LLM call asks whether each statement is supported by its cited evidence.
It only FLAGS (shown with a warning marker); it never removes, because an LLM judge can be wrong too.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .config import AS_OF, prompt
from .facts import FactTable
from .llm import LLM, complete_json
from .models import Bullet, Draft

PLACEHOLDER = re.compile(r"\{\{\s*([^{}\s]+)\s*\}\}")
NUMBER = re.compile(r"(?<![A-Za-z])[-+−]?€?\d[\d,.:/-]*%?")
PRIORITY = re.compile(r"\bP[1-4]\b")
DATE = re.compile(r"\b\d{4}-\d{2}(?:-\d{2})?\b")
RECORD_ID = re.compile(r"\b[A-Z]{1,2}-\d{3,5}\b")


@dataclass
class Removed:
    where: str
    text: str
    reasons: list[str]


@dataclass
class VerificationReport:
    checked: int = 0
    removed: list[Removed] = field(default_factory=list)
    missing_sections: list[str] = field(default_factory=list)
    flags: list[dict] = field(default_factory=list)  # semantic: {id, where, text, problem}
    flags_ignored: list[dict] = field(default_factory=list)  # flags whose own text says there's no problem
    semantic_ran: bool = False

    @property
    def passed(self) -> int:
        return self.checked - len(self.removed)

    def summary(self) -> str:
        s = f"{self.checked} statements checked, {self.passed} passed, {len(self.removed)} removed"
        s += f", {len(self.flags)} flagged" if self.semantic_ran else ", semantic check not run"
        if self.missing_sections:
            s += f", {len(self.missing_sections)} required section(s) missing"
        return s


# The checker sometimes flags a statement while its own reason says it's fine ("...not a mismatch — no flag").
SELF_CLEARED = re.compile(r"\bno flag\b|\bnot a mismatch\b|\bno mismatch\b|\bno issue\b", re.IGNORECASE)


def bullet_citations(b: Bullet, facts: FactTable) -> list[str]:
    cites = [facts.facts[p].citation for p in PLACEHOLDER.findall(b.text) if p in facts.facts]
    return list(dict.fromkeys(cites + b.cites))


def normalise_cites(b: Bullet, facts: FactTable) -> Bullet:
    """Format repair only: models sometimes cite a fact as `usage.X.yoy_pct`, `{{usage.X.yoy_pct}}` or
    `[calc:usage.X.yoy_pct]`. If the id is a real fact, rewrite it to that fact's citation. Anything else is
    left as written, so a made-up citation still fails the check."""
    out = []
    for c in b.cites:
        c2 = c.strip().strip("[]{} ")
        fid = c2.removeprefix("calc:")
        out.append(facts.facts[fid].citation if fid in facts.facts else c2)
    return b.model_copy(update={"cites": list(dict.fromkeys(out))})


def _norm_number(tok: str) -> str:
    """Normalise a number token for comparison: '€1,200' == '1200', '+20%' == '20%' == '20'."""
    t = tok.strip(".,:/-").replace("−", "-").replace("€", "").replace(",", "").lstrip("+-")
    return t.removesuffix("%")


def cited_numbers(text: str) -> set[str]:
    """Whole numbers written in the text of cited records (e.g. a figure quoted in a meeting note).
    Dates and record IDs are removed first, so their digits never count: '3' does not match '2023-02-01'."""
    text = RECORD_ID.sub(" ", DATE.sub(" ", text))
    return {_norm_number(t) for t in NUMBER.findall(text) if re.search(r"\d", t)}


def check_bullet(
    b: Bullet, facts: FactTable, row_text: dict[str, str], evidence_dates: set[str]
) -> list[str]:
    reasons = []
    placeholders = PLACEHOLDER.findall(b.text)
    unknown = [p for p in placeholders if p not in facts.facts]
    if unknown:
        reasons.append(f"unknown fact id(s): {', '.join(unknown)}")
    bad_cites = [c for c in b.cites if not facts.is_valid_citation(c)]
    if bad_cites:
        reasons.append(f"citation(s) not in evidence: {', '.join(bad_cites)}")
    if not placeholders and not [c for c in b.cites if facts.is_valid_citation(c)]:
        reasons.append("no citation")
    prose = PLACEHOLDER.sub(" ", b.text)
    prose = PRIORITY.sub(" ", prose)
    for rid in RECORD_ID.findall(prose):
        if any(c.endswith(":" + rid) for c in b.cites) or any(
            c.endswith(":" + rid) for c in facts.valid_rows
        ):
            prose = prose.replace(rid, " ")
    quoted = cited_numbers(" ".join(row_text.get(c, "") for c in b.cites))
    literals = []
    for tok in NUMBER.findall(prose):
        t = tok.strip(".,:/-")
        if not re.search(r"\d", t):
            continue
        if DATE.fullmatch(t.lstrip("+-−")) and t.lstrip("+-−") in evidence_dates:
            continue
        if _norm_number(t) in quoted:
            continue
        literals.append(t)
    if literals:
        reasons.append(f"number(s) not from a fact: {', '.join(literals)}")
    return reasons


def verify(
    draft: Draft, facts: FactTable, row_text: dict[str, str], required_sections: list[str]
) -> tuple[Draft, VerificationReport]:
    """Apply deterministic checks. Returns the cleaned draft and a report."""
    rep = VerificationReport()
    evidence_dates = {str(f.value) for f in facts.facts.values() if f.unit in ("date", "month") and f.value}
    evidence_dates |= set(DATE.findall(" ".join(row_text.values())))

    def filt(where: str, bullets: list[Bullet]) -> list[Bullet]:
        kept = []
        for b in bullets:
            b = normalise_cites(b, facts)
            rep.checked += 1
            reasons = check_bullet(b, facts, row_text, evidence_dates)
            if reasons:
                rep.removed.append(Removed(where=where, text=b.text, reasons=reasons))
            else:
                kept.append(b)
        return kept

    out = Draft(
        headline=filt("Headline", draft.headline),
        check_before_you_go=filt("Check before you go", draft.check_before_you_go),
        next_steps=filt("Recommended next steps", draft.next_steps),
        appendix=filt("Also worth a look", draft.appendix),
    )
    for s in draft.sections:
        out.sections.append(s.model_copy(update={"bullets": filt(s.title, s.bullets)}))
    present = {s.title.strip().lower() for s in draft.sections}
    rep.missing_sections = [t for t in required_sections if t.strip().lower() not in present]
    if not draft.headline:
        rep.missing_sections.insert(0, "Headline")
    return out, rep


def semantic_check(
    llm: LLM, draft: Draft, facts: FactTable, row_text: dict[str, str], rep: VerificationReport, render_text
) -> list:
    """Advisory LLM check. Adds flags to the report; returns LLM responses for the trace."""
    statements = []
    index = {}
    for where, b in iter_bullets(draft):
        sid = f"s{len(statements) + 1}"
        index[sid] = (where, b)
        ev_facts = [
            {"id": p, "label": facts.facts[p].label, "value": facts.display(p), "note": facts.facts[p].note}
            for p in PLACEHOLDER.findall(b.text)
            if p in facts.facts
        ]
        ev_rows = [
            {"cite": c, "text": row_text.get(c, "")[:600]} for c in b.cites if not c.startswith("calc:")
        ]
        ev_rows += [
            {"cite": c, "fact": facts.facts[c[5:]].label, "value": facts.display(c[5:])}
            for c in b.cites
            if c.startswith("calc:") and c[5:] in facts.facts
        ]
        statements.append(
            {"id": sid, "text": render_text(b.text), "evidence": {"facts": ev_facts, "records": ev_rows}}
        )
    if not statements:
        rep.semantic_ran = True
        return []
    obj, responses = complete_json(
        llm,
        "semantic_verifier",
        prompt("semantic_verifier"),
        {"as_of": AS_OF.isoformat(), "statements": statements},
        max_tokens=4000,
    )
    for f in obj.get("flags", []) if isinstance(obj, dict) else []:
        sid = f.get("id")
        if sid in index:
            where, b = index[sid]
            flag = {"id": sid, "where": where, "text": b.text, "problem": str(f.get("problem", ""))}
            (rep.flags_ignored if SELF_CLEARED.search(flag["problem"]) else rep.flags).append(flag)
    rep.semantic_ran = True
    return responses


def iter_bullets(d: Draft):
    for b in d.headline:
        yield "Headline", b
    for s in d.sections:
        for b in s.bullets:
            yield s.title, b
    for b in d.check_before_you_go:
        yield "Check before you go", b
    for b in d.next_steps:
        yield "Recommended next steps", b
    for b in d.appendix:
        yield "Also worth a look", b
