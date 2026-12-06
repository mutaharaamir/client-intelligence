"""Static configuration: paths, the as-of date, and YAML config loading."""

from __future__ import annotations

from datetime import date
from functools import cache
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data" / "starter_pack"
CONFIG_DIR = REPO_ROOT / "config"
PROMPTS_DIR = REPO_ROOT / "prompts"
OUT_DIR = REPO_ROOT / "out"
CACHE_DIR = REPO_ROOT / ".cache" / "llm"

# The extract date. Treated as "today" everywhere. Never use the system clock.
AS_OF = date(2026, 11, 1)


@cache
def load_yaml(name: str) -> dict:
    with open(CONFIG_DIR / name) as f:
        return yaml.safe_load(f)


def triggers() -> dict:
    return load_yaml("triggers.yaml")["triggers"]


def thresholds() -> dict:
    return load_yaml("triggers.yaml")["thresholds"]


def prompt(name: str) -> str:
    return (PROMPTS_DIR / f"{name}.md").read_text()
