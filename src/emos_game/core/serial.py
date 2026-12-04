"""Deterministic serialization and hashing.

All state snapshots, world scripts and replay artifacts use this module so
that byte-identical output is reproducible across runs and platforms.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any


def _sortable(value: Any) -> Any:
    if isinstance(value, dict):
        return {k: _sortable(v) for k, v in sorted(value.items())}
    if isinstance(value, (list, tuple)):
        return [_sortable(v) for v in value]
    if isinstance(value, (int, float, str, bool)) or value is None:
        return value
    if hasattr(value, "to_dict"):
        return _sortable(value.to_dict())
    raise TypeError(f"non-serializable value: {type(value).__name__} {value!r}")


def deterministic_dumps(value: Any) -> str:
    """JSON string with recursively sorted keys, compact separators."""
    return json.dumps(_sortable(value), sort_keys=True, separators=(",", ":"))


def sha256_hex(value: Any) -> str:
    """SHA-256 hex digest over the deterministic JSON of a value."""
    return hashlib.sha256(deterministic_dumps(value).encode("utf-8")).hexdigest()
