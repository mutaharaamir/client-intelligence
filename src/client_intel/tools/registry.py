"""Tool registry. A tool is a pure function (ToolContext) -> ToolResult, registered by name.

Adding a tool: write the function in a module under tools/, decorate it with @register("name"), import the
module in tools/__init__.py, and list the name under a trigger in config/triggers.yaml.
"""

from __future__ import annotations

import traceback
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date
from typing import Any

from ..config import AS_OF, thresholds
from ..loader import Data, load
from ..models import ToolResult


@dataclass
class ToolContext:
    client_id: str
    data: Data
    as_of: date = AS_OF
    params: dict[str, Any] = field(default_factory=dict)

    @property
    def th(self) -> dict:
        return thresholds()

    @property
    def as_of_ts(self):
        import pandas as pd

        return pd.Timestamp(self.as_of)


ToolFn = Callable[[ToolContext], ToolResult]
REGISTRY: dict[str, ToolFn] = {}


def register(name: str) -> Callable[[ToolFn], ToolFn]:
    def deco(fn: ToolFn) -> ToolFn:
        REGISTRY[name] = fn
        return fn

    return deco


def run_tool(name: str, client_id: str, data: Data | None = None, **params) -> ToolResult:
    """Run a tool; never raises. A failing tool returns ok=False with the error, so the run can continue."""
    data = data or load()
    ctx = ToolContext(client_id=client_id, data=data, params=params)
    try:
        result = REGISTRY[name](ctx)
    except Exception as e:  # noqa: BLE001 - tool failures must degrade gracefully
        return ToolResult(
            tool=name,
            client_id=client_id,
            ok=False,
            error=f"{type(e).__name__}: {e}",
            data={"traceback": traceback.format_exc(limit=3)},
        )
    result.tool = name
    # A fact computed over an empty set (e.g. "0 P1 tickets") has no rows to cite; its provenance is the
    # client-scoped query itself, so cite the client row as the scope.
    scope = f"client:{client_id}"
    for f in result.facts:
        if not f.source_rows:
            f.source_rows = [scope]
    return result
