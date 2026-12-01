# ruff: noqa: INP001
"""Verify sorted pop order for 1,000 seeded random heap values."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from data_structures.heap.randomized_heap import RandomizedHeap


def main() -> None:
    """Build the seeded heap and report whether all pops are sorted."""
    generator = random.Random(2026)
    values = [generator.randrange(10_000) for _ in range(1_000)]
    heap = RandomizedHeap(values)
    popped_values = [heap.pop() for _ in range(len(values))]

    assert popped_values == sorted(values)
    print("PASS: all 1,000 popped values match sorted(values).")
    print(f"Seed: 2026; minimum: {popped_values[0]}; maximum: {popped_values[-1]}")


if __name__ == "__main__":
    main()
