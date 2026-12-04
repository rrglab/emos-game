"""Scenario and consequence types."""

from __future__ import annotations

from enum import Enum


class ScenarioCategory(str, Enum):
    THREAT = "threat"
    OPPORTUNITY = "opportunity"
    OPERATIONAL = "operational"
    INFO = "info"


class ConsequenceType(str, Enum):
    REVENUE = "revenue"
    COST = "cost"
    RISK = "risk"
    TIME = "time"
    COMPLIANCE = "compliance"


class ScenarioDefinition:
    """A reusable event template. Instances are spawned by the generator."""

    def __init__(
        self,
        sid: str,
        name: str,
        category: ScenarioCategory,
        description: str,
        base_probability: float,
        value_min: int,
        value_max: int,
        cost_min: int,
        cost_max: int,
        risk_min: float,
        risk_max: float,
        magnitude_min: int,
        magnitude_max: int,
        time_days: int,
        compliance: bool,
        action_kind: str,
        time_sensitive: bool = False,
    ) -> None:
        self.sid = sid
        self.name = name
        self.category = category
        self.description = description
        self.base_probability = base_probability
        self.value_min = value_min
        self.value_max = value_max
        self.cost_min = cost_min
        self.cost_max = cost_max
        self.risk_min = risk_min
        self.risk_max = risk_max
        self.magnitude_min = magnitude_min
        self.magnitude_max = magnitude_max
        self.time_days = time_days
        self.compliance = compliance
        self.action_kind = action_kind
        self.time_sensitive = time_sensitive

    @property
    def is_threat(self) -> bool:
        return self.category is ScenarioCategory.THREAT

    def to_dict(self) -> dict:
        return {
            "id": self.sid,
            "name": self.name,
            "category": self.category.value,
            "description": self.description,
            "base_probability": self.base_probability,
            "time_days": self.time_days,
            "compliance": self.compliance,
            "action_kind": self.action_kind,
            "time_sensitive": self.time_sensitive,
        }
