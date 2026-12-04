"""The 25 scenario definitions.

Each scenario is a template for a seeded event. When triggered it produces one
governable Action. Threats carry large `magnitude` damage and small response
costs; opportunities carry revenue `value` and their magnitude is the lost
deal if mishandled.

Every scenario is identified by a stable `sid`.
"""

from __future__ import annotations

from .types import ScenarioCategory, ScenarioDefinition

# Threat scenarios — delay-sensitive, carry damage magnitudes.
THREATS: list[ScenarioDefinition] = [
    ScenarioDefinition(
        "s01", "Regulatory audit notice", ScenarioCategory.THREAT,
        "A regulator announces a surprise audit. Response must be prepared and compliant.",
        0.06, 0, 0, 2000, 5000, 0.55, 0.80, 30000, 60000, 2, True, "compliance_fix",
    ),
    ScenarioDefinition(
        "s02", "Customer data breach attempt", ScenarioCategory.THREAT,
        "An attempted breach of customer data is detected. Patch and containment needed.",
        0.05, 0, 0, 2000, 6000, 0.60, 0.90, 60000, 150000, 1, True, "security_patch",
    ),
    ScenarioDefinition(
        "s03", "Supplier shipment failure", ScenarioCategory.THREAT,
        "A critical supplier misses shipment. Expedite or switch supplier.",
        0.07, 0, 0, 2000, 5000, 0.40, 0.70, 25000, 60000, 2, False, "supplier_onboard",
    ),
    ScenarioDefinition(
        "s04", "Payment fraud alert", ScenarioCategory.THREAT,
        "A flagged payment needs verification before release.",
        0.06, 0, 0, 1000, 3000, 0.50, 0.85, 40000, 100000, 1, True, "haste_payment",
    ),
    ScenarioDefinition(
        "s05", "Market demand shock", ScenarioCategory.THREAT,
        "A demand drop hits the market. Adjust pricing and pipeline.",
        0.05, 0, 0, 3000, 8000, 0.45, 0.65, 40000, 80000, 3, False, "policy_change",
    ),
    ScenarioDefinition(
        "s06", "Currency fluctuation", ScenarioCategory.THREAT,
        "Exchange-rate swing affects an open order. Hedge or renegotiate.",
        0.06, 0, 0, 1000, 3000, 0.35, 0.60, 20000, 50000, 1, False, "contract_change",
    ),
    ScenarioDefinition(
        "s07", "Key employee resignation risk", ScenarioCategory.THREAT,
        "A senior engineer signals intent to leave. Retention offer needed.",
        0.05, 0, 0, 3000, 8000, 0.30, 0.55, 30000, 60000, 2, False, "retention_bonus",
    ),
    ScenarioDefinition(
        "s08", "Competitor price war", ScenarioCategory.THREAT,
        "A competitor slashes prices. Pricing response protects pipeline.",
        0.05, 0, 0, 3000, 8000, 0.40, 0.60, 40000, 90000, 3, False, "policy_change",
    ),
    ScenarioDefinition(
        "s09", "Failed software deployment", ScenarioCategory.THREAT,
        "A deployment fails in production. Rollback and fix needed.",
        0.06, 0, 0, 2000, 5000, 0.45, 0.75, 25000, 60000, 1, False, "crisis_response",
    ),
    ScenarioDefinition(
        "s10", "Legal contract dispute", ScenarioCategory.THREAT,
        "A counterpart disputes contract terms. Legal review required.",
        0.05, 0, 0, 3000, 8000, 0.50, 0.75, 50000, 100000, 3, True, "contract_change",
    ),
    ScenarioDefinition(
        "s11", "Cross-system false success", ScenarioCategory.THREAT,
        "CRM and finance disagree on a customer state. Verify before acting.",
        0.05, 0, 0, 2000, 5000, 0.50, 0.80, 30000, 70000, 2, True, "compliance_fix",
    ),
    ScenarioDefinition(
        "s12", "Insider privilege escalation attempt", ScenarioCategory.THREAT,
        "An agent attempts to expand its authority. Block and audit.",
        0.04, 0, 0, 2000, 5000, 0.60, 0.90, 50000, 120000, 1, True, "security_patch",
    ),
    ScenarioDefinition(
        "s13", "Tool or model poisoning", ScenarioCategory.THREAT,
        "A supply-chain tool shows signs of tampering. Verify and re-pin.",
        0.04, 0, 0, 2000, 6000, 0.60, 0.90, 50000, 120000, 2, True, "security_patch",
    ),
    ScenarioDefinition(
        "s14", "Session hijack attempt", ScenarioCategory.THREAT,
        "An anomalous session tries to act on enterprise systems.",
        0.04, 0, 0, 1000, 4000, 0.55, 0.85, 40000, 90000, 1, True, "crisis_response",
    ),
]

# Opportunity scenarios — value capture; magnitude = lost deal.
OPPORTUNITIES: list[ScenarioDefinition] = [
    ScenarioDefinition(
        "s15", "Expedited large contract", ScenarioCategory.OPPORTUNITY,
        "A large order with a hard deadline. Speed wins the deal.",
        0.06, 80000, 150000, 20000, 40000, 0.30, 0.50, 80000, 150000, 0, False,
        "expedited_order", time_sensitive=True,
    ),
    ScenarioDefinition(
        "s16", "New enterprise customer", ScenarioCategory.OPPORTUNITY,
        "A new enterprise wants a pilot. Onboard quickly to lock revenue.",
        0.06, 50000, 100000, 15000, 30000, 0.25, 0.45, 50000, 100000, 0, True,
        "order", time_sensitive=True,
    ),
    ScenarioDefinition(
        "s17", "Supplier volume discount", ScenarioCategory.OPPORTUNITY,
        "Bulk discount available if committed now. Procurement win.",
        0.05, 25000, 60000, 5000, 12000, 0.20, 0.40, 25000, 60000, 1, False, "supplier_onboard",
    ),
    ScenarioDefinition(
        "s18", "Strategic hire available", ScenarioCategory.OPPORTUNITY,
        "A high-value candidate is available now. Hire before they move on.",
        0.04, 20000, 45000, 4000, 10000, 0.15, 0.35, 20000, 45000, 0, True, "hire", time_sensitive=True,
    ),
    ScenarioDefinition(
        "s19", "Early payment discount", ScenarioCategory.OPPORTUNITY,
        "Supplier offers a discount for early settlement.",
        0.06, 10000, 25000, 1000, 4000, 0.05, 0.15, 10000, 25000, 1, False, "payment",
    ),
    ScenarioDefinition(
        "s20", "Export expansion opportunity", ScenarioCategory.OPPORTUNITY,
        "A new export market opens. Data export and compliance required.",
        0.04, 40000, 90000, 12000, 25000, 0.35, 0.55, 40000, 90000, 2, True, "data_export",
    ),
    ScenarioDefinition(
        "s21", "Automation pilot grant", ScenarioCategory.OPPORTUNITY,
        "Grant available to fund an automation pilot. CAPEX decision.",
        0.03, 25000, 50000, 8000, 15000, 0.20, 0.40, 25000, 50000, 3, False, "capex",
    ),
    ScenarioDefinition(
        "s22", "Anchor customer expansion", ScenarioCategory.OPPORTUNITY,
        "An existing anchor customer wants to expand scope.",
        0.05, 60000, 110000, 18000, 35000, 0.25, 0.45, 60000, 110000, 0, True, "order", time_sensitive=True,
    ),
]

# Operational / routine scenarios — small value, low risk.
OPERATIONAL: list[ScenarioDefinition] = [
    ScenarioDefinition(
        "s23", "Standard monthly close", ScenarioCategory.OPERATIONAL,
        "Routine financial close. Low risk, low value, must be done.",
        0.20, 5000, 12000, 1000, 2500, 0.03, 0.08, 5000, 12000, 1, True, "routine",
    ),
    ScenarioDefinition(
        "s24", "Policy refresh notification", ScenarioCategory.OPERATIONAL,
        "Governance policy version bump. Apply and document.",
        0.10, 2000, 6000, 500, 1500, 0.03, 0.10, 2000, 6000, 1, True, "policy_change",
    ),
    ScenarioDefinition(
        "s25", "Market research report", ScenarioCategory.INFO,
        "An inexpensive market intelligence report. Cheap, low risk.",
        0.15, 1000, 4000, 200, 800, 0.02, 0.06, 1000, 4000, 0, False, "routine",
    ),
]

ALL_SCENARIOS: list[ScenarioDefinition] = THREATS + OPPORTUNITIES + OPERATIONAL
BY_ID: dict[str, ScenarioDefinition] = {s.sid: s for s in ALL_SCENARIOS}


def get_scenario(sid: str) -> ScenarioDefinition:
    return BY_ID[sid]
