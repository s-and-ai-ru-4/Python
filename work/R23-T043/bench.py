from __future__ import annotations

import math
import timeit
from pathlib import Path
import matplotlib.pyplot as plt

import sys
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from maths.lucas_series import dynamic_lucas_number, recursive_lucas_number


def run_benchmark() -> None:
    sizes = [5, 10, 15, 20, 25, 30]
    rec_times: list[float] = []
    dyn_times: list[float] = []

    print(f"{'n':>4} | {'recursive (s)':>15} | {'dynamic (s)':>14} | {'ratio rec/dyn':>14}")
    print("-" * 58)

    for n in sizes:
        repeat_rec = 3 if n <= 20 else 1
        t_rec = timeit.timeit(lambda n=n: recursive_lucas_number(n), number=repeat_rec) / repeat_rec
        t_dyn = timeit.timeit(lambda n=n: dynamic_lucas_number(n), number=500) / 500

        rec_times.append(t_rec)
        dyn_times.append(t_dyn)
        ratio = (t_rec / t_dyn) if t_dyn > 0 else float("inf")
        print(f"{n:>4} | {t_rec:>15.6e} | {t_dyn:>14.6e} | {ratio:>14.2f}x")

    phi = (1 + math.sqrt(5)) / 2
    scale_exp = rec_times[-1] / (phi ** sizes[-1])
    exp_guide = [scale_exp * (phi ** n) for n in sizes]

    out_dir = Path("work/R23-T043")
    out_dir.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.plot(sizes, rec_times, "o-", label="recursive_lucas_number (measured)")
    plt.plot(sizes, exp_guide, "--", label="O(phi^n) reference curve")
    plt.plot(sizes, dyn_times, "s-", label="dynamic_lucas_number (measured O(n))")
    plt.xlabel("Input size n")
    plt.ylabel("Average runtime per call (seconds)")
    plt.title("Lucas Series Scaling for n = 5..30 (R23-T043)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plot_path = out_dir / "lucas_scaling.png"
    plt.tight_layout()
    plt.savefig(plot_path, dpi=150)
    print(f"\nSaved plot to {plot_path}")


if __name__ == "__main__":
    run_benchmark()
