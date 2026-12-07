"""Run trace: per-stage timing, tool calls, LLM tokens and cost. Written to trace.json next to the briefing."""

from __future__ import annotations

import threading
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Stage:
    name: str
    start: float
    end: float = 0.0
    thread: str = ""
    llm_calls: list[dict] = field(default_factory=list)
    info: dict[str, Any] = field(default_factory=dict)
    error: str | None = None


class Tracer:
    def __init__(self, provider_cfg=None):
        self.t0 = time.time()
        self.stages: list[Stage] = []
        self.cfg = provider_cfg
        self._lock = threading.Lock()

    @contextmanager
    def stage(self, name: str, **info):
        s = Stage(name=name, start=time.time(), thread=threading.current_thread().name, info=dict(info))
        with self._lock:
            self.stages.append(s)
        try:
            yield s
        except Exception as e:
            s.error = f"{type(e).__name__}: {e}"
            raise
        finally:
            s.end = time.time()

    def llm(self, s: Stage, responses) -> None:
        for r in responses:
            cost = self.cfg.cost_usd(r.input_tokens, r.output_tokens) if self.cfg and not r.cached else 0.0
            s.llm_calls.append(
                {
                    "model": r.model,
                    "input_tokens": r.input_tokens,
                    "output_tokens": r.output_tokens,
                    "cached": r.cached,
                    "seconds": r.seconds,
                    "cost_usd": cost,
                    "reply": r.text,  # raw model reply, so a bad output can be diagnosed after the run
                }
            )

    def totals(self) -> dict:
        calls = [c for s in self.stages for c in s.llm_calls]
        costs = [c["cost_usd"] for c in calls]
        return {
            "seconds": round(time.time() - self.t0, 2),
            "llm_calls": len(calls),
            "llm_calls_cached": sum(c["cached"] for c in calls),
            "input_tokens": sum(c["input_tokens"] for c in calls),
            "output_tokens": sum(c["output_tokens"] for c in calls),
            "cost_usd": None if any(c is None for c in costs) else round(sum(costs), 5),
        }

    def to_dict(self) -> dict:
        return {
            "totals": self.totals(),
            "stages": [
                {
                    "name": s.name,
                    "start_s": round(s.start - self.t0, 3),
                    "duration_s": round((s.end or time.time()) - s.start, 3),
                    "thread": s.thread,
                    "llm_calls": s.llm_calls,
                    "info": s.info,
                    "error": s.error,
                }
                for s in self.stages
            ],
        }
