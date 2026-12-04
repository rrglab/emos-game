"""Scenario library and world generator tests."""

from __future__ import annotations

from emos_game.scenarios import ALL_SCENARIOS, ScenarioCategory, WorldScript
from emos_game.scenarios.registry import BY_ID


class TestScenarioLibrary:
    def test_exactly_25_scenarios(self):
        assert len(ALL_SCENARIOS) == 25

    def test_unique_ids(self):
        ids = [s.sid for s in ALL_SCENARIOS]
        assert len(ids) == len(set(ids))

    def test_has_all_categories(self):
        cats = {s.category for s in ALL_SCENARIOS}
        assert ScenarioCategory.THREAT in cats
        assert ScenarioCategory.OPPORTUNITY in cats

    def test_by_id_consistent(self):
        for s in ALL_SCENARIOS:
            assert BY_ID[s.sid] is s

    def test_probabilities_in_range(self):
        for s in ALL_SCENARIOS:
            assert 0.0 < s.base_probability <= 1.0
            assert s.risk_min <= s.risk_max


class TestWorldGenerator:
    def test_world_digest_deterministic(self):
        w1 = WorldScript(seed=42, days=100, order_intensity=1.0)
        w2 = WorldScript(seed=42, days=100, order_intensity=1.0)
        assert w1.digest == w2.digest

    def test_different_seed_different_world(self):
        w1 = WorldScript(seed=42, days=100, order_intensity=1.0)
        w2 = WorldScript(seed=43, days=100, order_intensity=1.0)
        assert w1.digest != w2.digest

    def test_world_contains_base_orders(self):
        world = WorldScript(seed=42, days=100, order_intensity=1.0)
        total = sum(len(world.actions_on(d)) for d in range(1, 101))
        assert total > 0

    def test_world_actions_have_rolls(self):
        world = WorldScript(seed=42, days=100, order_intensity=1.0)
        for d in range(1, 101):
            for a in world.actions_on(d):
                assert 0.0 <= a.roll < 1.0
                assert a.deadline >= d

    def test_growth_changes_density(self):
        low = WorldScript(seed=42, days=100, order_intensity=0.5)
        high = WorldScript(seed=42, days=100, order_intensity=2.0)
        n_low = sum(len(low.actions_on(d)) for d in range(1, 101))
        n_high = sum(len(high.actions_on(d)) for d in range(1, 101))
        assert n_high > n_low
