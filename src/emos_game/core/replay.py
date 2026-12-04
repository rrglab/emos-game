"""Replay recorder — deterministic per-day snapshots plus action log.

Guarantees byte-identical replay: the same seed + mode produce the same
digest chain, and any recorded run can be replayed step by step.
"""

from __future__ import annotations

from .serial import sha256_hex


class ReplayRecorder:
    def __init__(self, seed: object, mode: str, days: int) -> None:
        self.seed = seed
        self.mode = mode
        self.days = days
        self._daily: list[dict] = []
        self._actions: list[dict] = []
        self._hashes: list[str] = []

    def record_day(self, day: int, snapshot: dict) -> None:
        snap = dict(snapshot)
        snap["day"] = day
        digest = sha256_hex(snap)
        self._daily.append(snap)
        self._hashes.append(digest)

    def record_action(self, event: dict) -> None:
        self._actions.append(dict(event))

    def final_digest(self) -> str:
        """SHA-256 over the full tick-by-tick hash chain plus action log."""
        return sha256_hex({"hashes": self._hashes, "actions": self._actions})

    def to_dict(self) -> dict:
        return {
            "seed": str(self.seed),
            "mode": self.mode,
            "days": self.days,
            "state_hashes": self._hashes,
            "final_digest": self.final_digest(),
        }

    def snapshots(self) -> list[dict]:
        return self._daily

    def actions(self) -> list[dict]:
        return self._actions
