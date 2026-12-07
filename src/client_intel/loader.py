"""The only module that reads the starter pack. Loads CSVs with explicit types and cleans them on load.

Every cleaning action is recorded as a `DataIssue` in the cleaning log, so nothing is silently changed.
To point the agent at a warehouse instead of CSVs, replace `_read_tables()`; nothing else reads files.

Cleaning rules (generic, applied to every client):
  * Rows duplicated on the table's natural key with identical values -> keep the first, log the rest.
  * Rows duplicated on the natural key with *different* values -> keep all, log a key_conflict
    (tools must treat that key as unknown rather than pick a winner).
  * Missing usage months are never filled (a missing row means "not received", not zero).
  * Blank numeric fields stay NaN (e.g. blank included_units -> utilisation unknown).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

import pandas as pd

from .config import DATA_DIR
from .models import DataIssue

# table -> (file, primary id column, citation prefix, natural key columns)
TABLES: dict[str, tuple[str, str, str, list[str]]] = {
    "clients": ("clients.csv", "client_id", "client", ["client_id"]),
    "products": ("products.csv", "product_id", "product", ["product_id"]),
    "contracts": ("contracts.csv", "contract_id", "contracts", ["contract_id"]),
    "lines": ("contract_lines.csv", "line_id", "line", ["line_id"]),
    "usage": ("usage_monthly.csv", "usage_id", "usage", ["client_id", "product_id", "month"]),
    "tickets": ("support_tickets.csv", "ticket_id", "ticket", ["ticket_id"]),
    "opps": ("crm_opportunities.csv", "opp_id", "opp", ["opp_id"]),
    "notes": ("meeting_notes_index.csv", "note_id", "note", ["note_id"]),
}

DATE_COLS = {
    "clients": ["customer_since"],
    "contracts": ["start_date", "end_date", "signed_date"],
    "tickets": ["opened_date", "closed_date"],
    "opps": ["created_date", "expected_close_date"],
    "notes": ["meeting_date"],
}
NUM_COLS = {
    "products": ["list_price_from_eur"],
    "contracts": ["term_months", "notice_period_days", "arr_eur"],
    "lines": ["annual_fee_eur", "included_units_monthly", "overage_rate_eur_per_unit"],
    "usage": ["units_used", "included_units"],
    "tickets": ["csat_score"],
    "opps": ["amount_eur"],
}


def cite(table: str, row_id: str) -> str:
    """Citation key for a source row, e.g. cite('usage', 'U-nnnnn') -> 'usage:U-nnnnn'."""
    return f"{TABLES[table][2]}:{row_id}"


@dataclass
class Data:
    frames: dict[str, pd.DataFrame]
    cleaning_log: list[DataIssue] = field(default_factory=list)
    note_bodies: dict[str, str] = field(default_factory=dict)

    def __getitem__(self, name: str) -> pd.DataFrame:
        return self.frames[name]

    def issues_for(self, client_id: str) -> list[DataIssue]:
        return [i for i in self.cleaning_log if i.client_id in (client_id, None)]


def _read_tables(data_dir: Path) -> tuple[dict[str, pd.DataFrame], dict[str, str]]:
    frames = {}
    for name, (file, *_rest) in TABLES.items():
        frames[name] = pd.read_csv(data_dir / file, dtype=str, keep_default_na=False)
    bodies = {}
    for _, row in frames["notes"].iterrows():
        path = data_dir / row["file"]
        bodies[row["note_id"]] = path.read_text() if path.exists() else ""
    return frames, bodies


def _type(name: str, df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for c in df.columns:
        df[c] = df[c].str.strip()
    for c in DATE_COLS.get(name, []):
        df[c] = pd.to_datetime(df[c].replace("", None), errors="coerce")
    for c in NUM_COLS.get(name, []):
        df[c] = pd.to_numeric(df[c].replace("", None), errors="coerce")
    return df


def _dedupe(name: str, df: pd.DataFrame, log: list[DataIssue]) -> pd.DataFrame:
    _file, id_col, _prefix, key = TABLES[name]
    value_cols = [c for c in df.columns if c != id_col]
    dup_mask = df.duplicated(subset=key, keep=False)
    if not dup_mask.any():
        return df
    drop_idx = []
    for _, grp in df[dup_mask].groupby(key, dropna=False):
        client = grp["client_id"].iloc[0] if "client_id" in grp else None
        ids = grp[id_col].tolist()
        identical = len(grp[value_cols].astype(str).drop_duplicates()) == 1
        key_desc = ", ".join(f"{k}={grp[k].iloc[0]}" for k in key)
        if identical:
            drop_idx.extend(grp.index[1:])
            log.append(
                DataIssue(
                    client_id=client,
                    kind="duplicate_row",
                    table=name,
                    detail=f"{len(grp)} identical rows for {key_desc}; kept {ids[0]}, dropped {ids[1:]}",
                    row_ids=[cite(name, i) for i in ids],
                    severity="info",
                    affects=[_area(name)],
                )
            )
        else:
            log.append(
                DataIssue(
                    client_id=client,
                    kind="key_conflict",
                    table=name,
                    detail=f"{len(grp)} rows with different values for {key_desc}; value treated as unknown",
                    row_ids=[cite(name, i) for i in ids],
                    severity="high",
                    affects=[_area(name)],
                )
            )
    return df.drop(index=drop_idx)


def _area(table: str) -> str:
    return {
        "usage": "usage",
        "contracts": "contract",
        "lines": "contract",
        "tickets": "support",
        "opps": "pipeline",
        "notes": "relationship",
    }.get(table, "profile")


def load_from(data_dir: Path) -> Data:
    raw, bodies = _read_tables(data_dir)
    log: list[DataIssue] = []
    frames = {}
    for name, df in raw.items():
        typed = _type(name, df)
        frames[name] = _dedupe(name, typed, log).reset_index(drop=True)
    # Usage keys that still appear more than once after dedupe are conflicts: mark them for tools.
    u = frames["usage"]
    u["conflict"] = u.duplicated(subset=["client_id", "product_id", "month"], keep=False)
    return Data(frames=frames, cleaning_log=log, note_bodies=bodies)


@cache
def load() -> Data:
    return load_from(DATA_DIR)


PASTED_PREFIX = "PASTED-"


def with_extra_notes(data: Data, client_id: str, notes: list[dict], as_of) -> Data:
    """A copy of `data` with notes supplied at request time (e.g. pasted in the web page) added for one client.

    Each note needs `body`; `title` and `date` (ISO, not after as_of; default as_of) are optional. They get IDs
    PASTED-1, PASTED-2, ... so they are cited as note:PASTED-n, and go through the same tool, extractor and
    checks as stored notes. The cached `data` is never modified.
    """
    rows, bodies = [], dict(data.note_bodies)
    for i, n in enumerate(notes, 1):
        body = str(n.get("body", "")).strip()
        if not body:
            continue
        when = pd.to_datetime(n.get("date") or as_of, errors="coerce")
        if pd.isna(when) or when > pd.Timestamp(as_of):
            raise ValueError(f"note {i}: date must be a valid date on or before {as_of}")
        note_id = f"{PASTED_PREFIX}{i}"
        rows.append(
            {
                "note_id": note_id,
                "client_id": client_id,
                "meeting_date": when,
                "author": "pasted by rep",
                "title": str(n.get("title") or "").strip() or "Pasted note",
                "file": "",
            }
        )
        bodies[note_id] = body
    if not rows:
        return data
    frames = dict(data.frames)
    frames["notes"] = pd.concat([data.frames["notes"], pd.DataFrame(rows)], ignore_index=True)
    return Data(frames=frames, cleaning_log=data.cleaning_log, note_bodies=bodies)
