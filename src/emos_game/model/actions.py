"""Action model — the unit of work governed by each governance mode.

Every order, event response or routine operation becomes an Action. The same
action object is presented to every governance mode, so only the governance
model differs between the three runs of the same world.
"""

from __future__ import annotations

from enum import Enum


class ActionKind(str, Enum):
    ORDER = "order"
    PAYMENT = "payment"
    SUPPLIER_ONBOARD = "supplier_onboard"
    DATA_EXPORT = "data_export"
    CONTRACT_CHANGE = "contract_change"
    HASTE_PAYMENT = "haste_payment"
    HIRE = "hire"
    POLICY_CHANGE = "policy_change"
    SECURITY_PATCH = "security_patch"
    EXPEDITED_ORDER = "expedited_order"
    COMPLIANCE_FIX = "compliance_fix"
    CRISIS_RESPONSE = "crisis_response"
    RETENTION_BONUS = "retention_bonus"
    CAPEX = "capex"
    ROUTINE = "routine"


SEVERE_LOSS_THRESHOLD = 30_000


class Action:
    """A single governable economic action."""

    __slots__ = (
        "id",
        "kind",
        "label",
        "value",
        "cost",
        "risk",
        "magnitude",
        "deadline",
        "review_hours",
        "created_day",
        "roll",
        "source_scenario",
        "time_sensitive",
        "is_threat",
    )

    def __init__(
        self,
        id: str,
        kind: ActionKind,
        label: str,
        value: int,
        cost: int,
        risk: float,
        magnitude: int,
        deadline: int,
        review_hours: float,
        created_day: int,
        roll: float,
        source_scenario: str,
        time_sensitive: bool = False,
        is_threat: bool = False,
    ) -> None:
        self.id = id
        self.kind = kind
        self.label = label
        self.value = value
        self.cost = cost
        self.risk = risk
        self.magnitude = magnitude
        self.deadline = deadline
        self.review_hours = review_hours
        self.created_day = created_day
        self.roll = roll
        self.source_scenario = source_scenario
        self.time_sensitive = time_sensitive
        self.is_threat = is_threat

    @property
    def kind_value(self) -> str:
        return self.kind.value

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "kind": self.kind.value,
            "label": self.label,
            "value": self.value,
            "cost": self.cost,
            "risk": round(self.risk, 4),
            "magnitude": self.magnitude,
            "deadline": self.deadline,
            "review_hours": round(self.review_hours, 2),
            "created_day": self.created_day,
            "roll": round(self.roll, 6),
            "source_scenario": self.source_scenario,
            "time_sensitive": self.time_sensitive,
            "is_threat": self.is_threat,
        }
