"""Simulation clock — deterministic day counter."""

from __future__ import annotations


class SimClock:
    """A day counter. Never uses wall-clock time."""

    def __init__(self, start_day: int = 1) -> None:
        self.day = start_day

    def tick(self) -> None:
        self.day += 1

    def advance(self, days: int) -> None:
        self.day += days

    @property
    def current(self) -> int:
        return self.day
