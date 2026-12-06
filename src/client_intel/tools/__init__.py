"""Deterministic analysis tools. Importing this package registers every tool."""

from . import contract, pipeline, profile, quality, support, usage, whitespace  # noqa: F401
from .profile import resolve_client  # noqa: F401
from .registry import REGISTRY, run_tool  # noqa: F401
