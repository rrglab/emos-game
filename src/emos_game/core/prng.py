"""Deterministic seeded PRNG (mulberry32).

The simulator MUST NEVER use the `random` module or Python's default hash
randomization. All randomness flows through this class so that a given seed
produces byte-identical simulation results on every platform.
"""

from __future__ import annotations

import hashlib
import struct

_MASK32 = 0xFFFFFFFF


def _seed_to_u32(seed: object) -> int:
    """Derive a 32-bit state seed from an arbitrary hashable seed value."""
    text = str(seed).encode("utf-8")
    return int.from_bytes(hashlib.sha256(text).digest()[:4], "big") & _MASK32


class PRNG:
    """mulberry32 generator with a stable next()-stream."""

    def __init__(self, seed: object = 0) -> None:
        self._a = _seed_to_u32(seed)
        self.seed = seed

    def next(self) -> float:
        """Next float in [0.0, 1.0)."""
        a = (self._a + 0x6D2B79F5) & _MASK32
        self._a = a
        t = a
        t = (t ^ (t >> 15)) * (t | 1) & _MASK32
        t = (t + (t ^ (t >> 7)) * (t | 61)) & _MASK32
        return ((t ^ (t >> 14)) & _MASK32) / 4294967296.0

    def below(self, n: int) -> int:
        """Integer in [0, n)."""
        if n <= 0:
            raise ValueError("below(n) requires n > 0")
        return int(self.next() * n)

    def chance(self, p: float) -> bool:
        """True with probability p."""
        return self.next() < p

    def range_float(self, lo: float, hi: float) -> float:
        return lo + (hi - lo) * self.next()

    def choice(self, items: list) -> object:
        return items[self.below(len(items))]


def split_seed(seed: object, salt: str) -> int:
    """Derive a new deterministic integer seed from a seed and a salt string."""
    h = hashlib.sha256(f"{seed}|{salt}".encode("utf-8")).digest()
    return int.from_bytes(h[:4], "big")
