"""Compare ``fractional_knapsack_2`` with ``fractional_knapsack`` (R23-T032).

Run from the repo root:
    python -m pytest work/R23-T032/compare_test.py -v
    python work/R23-T032/compare_test.py          # also prints the benchmark table
"""

# ruff: noqa: INP001
from __future__ import annotations

import math
import random
import sys
from pathlib import Path
from timeit import timeit

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from greedy_methods.fractional_knapsack import frac_knapsack
from greedy_methods.fractional_knapsack_2 import fractional_knapsack

Case = tuple[str, list[float], list[float], float]

# (label, values, weights, capacity): 10 shared inputs on which both must agree.
AGREE: list[Case] = [
    ("classic 60/100/120", [60, 100, 120], [10, 20, 30], 50),
    ("capacity 10", [10, 40, 30, 50], [5, 4, 6, 3], 10),
    ("capacity 8", [10, 40, 30, 50], [5, 4, 6, 3], 8),
    ("zero capacity", [10, 40, 30, 50], [5, 4, 6, 3], 0),
    ("capacity > total weight", [10, 40, 30, 50], [5, 4, 6, 3], 800),
    ("negative capacity", [10, 40, 30, 50], [5, 4, 6, 3], -8),
    ("empty lists", [], [], 10),
    ("single item exactly fits", [5], [10], 10),
    ("equal ratios", [10, 10], [5, 5], 7),
    ("float weights", [1, 3, 5, 7, 9], [0.9, 0.7, 0.5, 0.3, 0.1], 1),
]

# Inputs where the two implementations DISAGREE. Cause: frac_knapsack returns 0
# whenever the best-ratio item does not fit completely (``k == 0`` branch), even
# though a fraction of it would fit. fractional_knapsack is the correct one.
DISAGREE: list[Case] = [
    ("single item, partial fit", [5], [10], 5),
    ("best-ratio item heavier than capacity", [10, 40, 30, 50], [5, 4, 6, 3], 2),
    ("all items heavier than capacity", [60, 100], [10, 20], 5),
]


def run_both(
    values: list[float], weights: list[float], capacity: float
) -> tuple[float, float, list[float]]:
    old = frac_knapsack(values, weights, capacity, len(values))
    new, fractions = fractional_knapsack(values, weights, capacity)
    return old, new, fractions


@pytest.mark.parametrize(("label", "values", "weights", "capacity"), AGREE)
def test_implementations_agree(
    label: str, values: list[float], weights: list[float], capacity: float
) -> None:
    old, new, fractions = run_both(values, weights, capacity)
    assert math.isclose(old, new, abs_tol=1e-9), label
    # fractions must be a valid fractional selection that respects the capacity
    assert all(0 <= f <= 1 for f in fractions)
    used = sum(f * w for f, w in zip(fractions, weights))
    assert used <= max(capacity, 0) + 1e-9


@pytest.mark.parametrize(("label", "values", "weights", "capacity"), DISAGREE)
def test_known_disagreement_frac_knapsack_is_wrong(
    label: str, values: list[float], weights: list[float], capacity: float
) -> None:
    """Document the bug: frac_knapsack gives 0 although a positive value fits."""
    old, new, _ = run_both(values, weights, capacity)
    assert old == 0
    assert new > 0, label
    # The correct answer is the best value/weight ratio times the capacity.
    best_ratio = max(v / w for v, w in zip(values, weights))
    assert math.isclose(new, best_ratio * capacity)


def test_random_inputs_agree_when_best_item_fits() -> None:
    """Randomised check, restricted to inputs outside the known-bug region."""
    rng = random.Random(0)
    for _ in range(300):
        n = rng.randint(1, 8)
        weights = [rng.randint(1, 20) for _ in range(n)]
        values = [rng.randint(1, 100) for _ in range(n)]
        best = max(range(n), key=lambda i: values[i] / weights[i])
        capacity = rng.randint(weights[best], sum(weights) + 5)
        old, new, _ = run_both(values, weights, capacity)
        assert math.isclose(old, new, abs_tol=1e-9), (values, weights, capacity)


def benchmark(repeats: int = 20000) -> None:
    print(f"{'input':<40}{'frac_knapsack (us)':>20}{'fractional_knapsack (us)':>26}")
    rows = [(label, v, w, c) for label, v, w, c in AGREE if v]
    rng = random.Random(1)
    big_w = [rng.randint(1, 50) for _ in range(1000)]
    big_v = [rng.randint(1, 500) for _ in range(1000)]
    rows.append(("random n=1000", big_v, big_w, sum(big_w) // 2))
    for label, v, w, c in rows:
        reps = 200 if len(v) > 100 else repeats
        ns = {"old": frac_knapsack, "new": fractional_knapsack, "v": v, "w": w, "c": c}
        t_old = timeit("old(v, w, c, len(v))", globals=ns, number=reps) / reps
        t_new = timeit("new(v, w, c)", globals=ns, number=reps) / reps
        print(f"{label:<40}{t_old * 1e6:>20.2f}{t_new * 1e6:>26.2f}")


if __name__ == "__main__":
    benchmark()
