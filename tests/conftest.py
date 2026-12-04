"""Shared test helpers."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from emos_game.model.actions import Action, ActionKind


def make_action(
    kind: ActionKind = ActionKind.ORDER,
    value: int = 50_000,
    cost: int = 10_000,
    risk: float = 0.4,
    magnitude: int = 100_000,
    deadline: int = 10,
    roll: float = 0.05,
    time_sensitive: bool = False,
    is_threat: bool = False,
    aid: str = "act-test",
) -> Action:
    return Action(
        id=aid,
        kind=kind,
        label=kind.value,
        value=value,
        cost=cost,
        risk=risk,
        magnitude=magnitude,
        deadline=deadline,
        review_hours=1.0,
        created_day=1,
        roll=roll,
        source_scenario="test",
        time_sensitive=time_sensitive,
        is_threat=is_threat,
    )
