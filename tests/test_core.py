"""Determinism contract tests."""

from __future__ import annotations

from emos_game.core.prng import PRNG, split_seed
from emos_game.core.replay import ReplayRecorder
from emos_game.core.serial import deterministic_dumps, sha256_hex


class TestPrng:
    def test_same_seed_same_stream(self):
        a = PRNG(42)
        b = PRNG(42)
        assert [a.next() for _ in range(20)] == [b.next() for _ in range(20)]

    def test_different_seed_different_stream(self):
        a = PRNG(1)
        b = PRNG(2)
        assert a.next() != b.next()

    def test_bounds(self):
        rng = PRNG(7)
        for _ in range(500):
            v = rng.next()
            assert 0.0 <= v < 1.0
            assert rng.below(10) < 10

    def test_split_seed_stable(self):
        assert split_seed(42, "world") == split_seed(42, "world")
        assert split_seed(42, "world") != split_seed(43, "world")


class TestSerialization:
    def test_deterministic_dumps_sorted(self):
        assert deterministic_dumps({"b": 1, "a": 2}) == deterministic_dumps({"a": 2, "b": 1})
        assert deterministic_dumps({"b": 1, "a": 2}) == '{"a":2,"b":1}'

    def test_nested_sorting(self):
        assert deterministic_dumps({"z": [{"y": 1, "x": 2}], "a": 3}) == (
            deterministic_dumps({"a": 3, "z": [{"x": 2, "y": 1}]})
        )

    def test_sha256_stable(self):
        assert sha256_hex({"mode": "emos_ace", "day": 5}) == (
            sha256_hex({"day": 5, "mode": "emos_ace"})
        )


class TestReplay:
    def test_replay_digest_deterministic(self):
        r1 = ReplayRecorder(42, "emos_ace", 100)
        r2 = ReplayRecorder(42, "emos_ace", 100)
        for i in range(5):
            r1.record_day(i, {"net": i * 10})
            r2.record_day(i, {"net": i * 10})
        r1.record_action({"day": 1, "events": []})
        r2.record_action({"day": 1, "events": []})
        assert r1.final_digest() == r2.final_digest()

    def test_replay_digest_differs_on_change(self):
        r1 = ReplayRecorder(42, "emos_ace", 100)
        r2 = ReplayRecorder(42, "emos_ace", 100)
        for i in range(5):
            r1.record_day(i, {"net": i * 10})
            r2.record_day(i, {"net": i * 10 + 1})
        assert r1.final_digest() != r2.final_digest()
