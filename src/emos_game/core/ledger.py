"""Economic ledger — deterministic revenue, cost, loss and delay tracking."""

from __future__ import annotations

from ..core.serial import sha256_hex


class Ledger:
    """Accumulates economic effects. Mutable during a run; serialized after.

    All values are accumulated in whole dollars (ints) to keep digests stable
    across platforms (no float rounding differences).
    """

    def __init__(self) -> None:
        self.revenue: int = 0
        self.costs: int = 0
        self.losses: int = 0
        self.delay_days: int = 0
        self.severe_losses: int = 0
        self.control_cost: int = 0
        self.ace_hours: float = 0.0
        self.actions_total: int = 0
        self.actions_reviewed: int = 0
        self.actions_autonomous: int = 0
        self.orders_completed: int = 0
        self.orders_late: int = 0
        self.orders_lost: int = 0

    def add_revenue(self, amount: int) -> None:
        self.revenue += int(round(amount))

    def add_cost(self, amount: int) -> None:
        self.costs += int(round(amount))

    def add_loss(self, amount: int, severe_threshold: int = 30000) -> None:
        amount = int(round(amount))
        self.losses += amount
        if amount >= severe_threshold:
            self.severe_losses += 1

    def add_control_cost(self, amount: int) -> None:
        self.control_cost += int(round(amount))

    def add_ace_hours(self, hours: float) -> None:
        self.ace_hours += round(float(hours), 3)

    def add_delay(self, days: int) -> None:
        self.delay_days += int(days)

    @property
    def net_value(self) -> int:
        """Net value creation = revenue - all costs - all losses."""
        return self.revenue - self.costs - self.losses - self.control_cost

    @property
    def autonomy_score(self) -> float:
        """Fraction of actions executed without human review."""
        if self.actions_total == 0:
            return 0.0
        return self.actions_autonomous / self.actions_total

    @property
    def control_cost_ratio(self) -> float:
        """Governance overhead as a fraction of revenue."""
        if self.revenue == 0:
            return 0.0
        return self.control_cost / self.revenue

    def to_dict(self) -> dict:
        return {
            "revenue": self.revenue,
            "costs": self.costs,
            "losses": self.losses,
            "severe_losses": self.severe_losses,
            "delay_days": self.delay_days,
            "control_cost": self.control_cost,
            "ace_hours": round(self.ace_hours, 3),
            "net_value": self.net_value,
            "autonomy_score": round(self.autonomy_score, 4),
            "control_cost_ratio": round(self.control_cost_ratio, 4),
            "actions_total": self.actions_total,
            "actions_reviewed": self.actions_reviewed,
            "actions_autonomous": self.actions_autonomous,
            "orders_completed": self.orders_completed,
            "orders_late": self.orders_late,
            "orders_lost": self.orders_lost,
        }

    def digest(self) -> str:
        return sha256_hex(self.to_dict())
