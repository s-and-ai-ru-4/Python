"""Compare and benchmark the repository's Euler and Runge-Kutta solvers."""

import math
import statistics
import sys
import timeit
from collections.abc import Callable
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from maths.euler_method import explicit_euler
from maths.euler_modified import euler_modified
from maths.numerical_analysis.runge_kutta import runge_kutta

ODE = Callable[[float, float], float]
Solver = Callable[[ODE, float, float, float, float], np.ndarray]

STEP_SIZES = (0.2, 0.1, 0.05, 0.025, 0.02, 0.01, 0.005, 0.0025, 0.001, 0.0005)
REPORTED_STEP_SIZES = (0.1, 0.05, 0.025)
SOLVERS: tuple[tuple[str, Solver], ...] = (
    ("explicit_euler", explicit_euler),
    ("euler_modified", euler_modified),
    ("runge_kutta", runge_kutta),
)


def exponential_growth(x: float, y: float) -> float:
    """Return the derivative for dy/dx = y."""
    return y


def compare() -> dict[str, dict[float, float]]:
    """Check shared inputs, report errors, and return errors by solver and h."""
    errors = {name: {} for name, _ in SOLVERS}
    print("h          exact error: explicit_euler  euler_modified  runge_kutta")

    for step_size in STEP_SIZES:
        outputs = {
            name: solver(exponential_growth, 1.0, 0.0, step_size, 1.0)
            for name, solver in SOLVERS
        }
        expected_length = round(1.0 / step_size) + 1
        for values in outputs.values():
            assert len(values) == expected_length
            assert float(values[0]) == 1.0
            assert np.isfinite(values).all()

        for name, values in outputs.items():
            errors[name][step_size] = abs(float(values[-1]) - math.e)

        if step_size in REPORTED_STEP_SIZES:
            print(
                f"{step_size:<10g} {errors['explicit_euler'][step_size]:<17.10g}"
                f" {errors['euler_modified'][step_size]:<15.10g}"
                f" {errors['runge_kutta'][step_size]:.10g}"
            )

    assert len(STEP_SIZES) >= 10
    for name, expected_order in (
        ("explicit_euler", 1),
        ("euler_modified", 2),
        ("runge_kutta", 4),
    ):
        coarse_error = errors[name][0.1]
        fine_error = errors[name][0.05]
        observed_order = math.log2(coarse_error / fine_error)
        assert abs(observed_order - expected_order) < 0.3, (
            name,
            observed_order,
        )

    return errors


def benchmark() -> None:
    """Time each solver on the same 10 step sizes and report median duration."""
    print("\nMedian time per batch of 10 shared inputs (milliseconds):")
    for name, solver in SOLVERS:
        elapsed = timeit.repeat(
            lambda: [
                solver(exponential_growth, 1.0, 0.0, step_size, 1.0)
                for step_size in STEP_SIZES
            ],
            repeat=5,
            number=3,
        )
        milliseconds_per_batch = statistics.median(elapsed) * 1000 / 3
        print(f"{name:<16} {milliseconds_per_batch:.3f}")


if __name__ == "__main__":
    compare()
    benchmark()