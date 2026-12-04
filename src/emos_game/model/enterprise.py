"""Enterprise state container.

Passive mutable container mutated only by the simulator. Identical starting
values for every governance mode; differences arise solely from governance
decisions.
"""

from __future__ import annotations


class Enterprise:
    def __init__(
        self,
        starting_cash: int = 5_000_000,
        employees: int = 10,
        daily_salary: int = 500,
    ) -> None:
        self.cash: int = starting_cash
        self.starting_cash: int = starting_cash
        self.employees: int = employees
        self.daily_salary: int = daily_salary
        self.supplier_relations: list[str] = []
        self.security_level: float = 0.5
        self.compliance_level: float = 0.5
        self.reputation: float = 0.5
        self.completed_orders: int = 0

    def to_dict(self) -> dict:
        return {
            "cash": self.cash,
            "employees": self.employees,
            "suppliers": len(self.supplier_relations),
            "security_level": round(self.security_level, 3),
            "compliance_level": round(self.compliance_level, 3),
            "reputation": round(self.reputation, 3),
            "completed_orders": self.completed_orders,
        }
