"""World generator — builds a deterministic world script from a seed.

The world script is generated ONCE per seed and contains every Action the
enterprise will face (base orders + scenario-triggered responses), including a
pre-drawn risk `roll` per action. Each governance mode then plays against this
identical script, so policies can be compared on the same synthetic inputs.

Determinism: world generation consumes a fixed PRNG stream derived from the
seed plus a salt. No other randomness is used during mode execution.
"""

from __future__ import annotations

from ..core.prng import PRNG, split_seed
from ..core.serial import sha256_hex
from ..model.actions import Action, ActionKind
from .registry import ALL_SCENARIOS

BASE_ORDER_VALUE_RANGE = (20_000, 70_000)
BASE_ORDER_COST_RATIO = 0.15
BASE_ORDER_RISK_RANGE = (0.02, 0.07)
BASE_ORDER_DEADLINE = 12

# Global density control for scenario events (tuned so ~100 days yield a
# digestible ~45 scenario events on top of the base order pipeline).
SCENARIO_SCALE = 0.30
MAX_SCENARIO_EVENTS_PER_DAY = 2


class WorldScript:
    """Deterministic, seed-bound description of one enterprise's 100 days."""

    def __init__(self, seed: object, days: int, order_intensity: float) -> None:
        self.seed = seed
        self.days = days
        self.order_intensity = order_intensity
        self.daily_actions: list[list[Action]] = [[] for _ in range(days + 1)]
        self.digest = self._build()

    def _build(self) -> str:
        rng = PRNG(split_seed(self.seed, "world"))
        action_counter = 0
        for day in range(1, self.days + 1):
            arrivals = rng.chance(min(1.0, 0.6 * self.order_intensity))
            if arrivals:
                self.daily_actions[day].append(self._base_order(day, rng, action_counter))
                action_counter += 1
            scenario_hits = 0
            for scenario in ALL_SCENARIOS:
                p = scenario.base_probability * SCENARIO_SCALE
                if scenario_hits >= MAX_SCENARIO_EVENTS_PER_DAY:
                    break
                if rng.chance(p):
                    action = self._scenario_action(day, scenario, rng, action_counter)
                    if action is not None:
                        self.daily_actions[day].append(action)
                        action_counter += 1
                        scenario_hits += 1
        return sha256_hex([a.to_dict() for d in self.daily_actions for a in d])

    def _base_order(self, day: int, rng: PRNG, counter: int) -> Action:
        value = int(rng.range_float(*BASE_ORDER_VALUE_RANGE))
        cost = int(value * BASE_ORDER_COST_RATIO)
        risk = rng.range_float(*BASE_ORDER_RISK_RANGE)
        return Action(
            id=f"act-{counter:04d}",
            kind=ActionKind.ORDER,
            label="Standard customer order",
            value=value,
            cost=cost,
            risk=risk,
            magnitude=int(value * 1.2),
            deadline=day + BASE_ORDER_DEADLINE,
            review_hours=0.5,
            created_day=day,
            roll=rng.next(),
            source_scenario="base_order",
            time_sensitive=False,
        )

    def _scenario_action(
        self, day: int, scenario, rng: PRNG, counter: int
    ) -> Action | None:
        value = int(rng.range_float(scenario.value_min, scenario.value_max))
        cost = int(rng.range_float(scenario.cost_min, scenario.cost_max))
        risk = rng.range_float(scenario.risk_min, scenario.risk_max)
        if scenario.is_threat:
            magnitude = int(rng.range_float(scenario.magnitude_min, scenario.magnitude_max))
        else:
            magnitude = value
        kind = ActionKind(scenario.action_kind)
        return Action(
            id=f"act-{counter:04d}",
            kind=kind,
            label=scenario.name,
            value=value,
            cost=cost,
            risk=risk,
            magnitude=magnitude,
            deadline=day + scenario.time_days,
            review_hours=1.0 if scenario.time_sensitive else 0.5,
            created_day=day,
            roll=rng.next(),
            source_scenario=scenario.sid,
            time_sensitive=scenario.time_sensitive,
            is_threat=scenario.is_threat,
        )

    def actions_on(self, day: int) -> list[Action]:
        return self.daily_actions[day]

    def to_dict(self) -> dict:
        return {
            "seed": str(self.seed),
            "days": self.days,
            "order_intensity": self.order_intensity,
            "digest": self.digest,
        }
