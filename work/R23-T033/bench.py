"""Benchmark dynamic_programming/longest_common_substring.py (R23-T033).

Run from the repo root:  python work/R23-T033/bench.py
Writes bench_results.json, time_vs_n.png and prints the tracemalloc comparison.
"""

# ruff: noqa: INP001, E402, ANN001, ICN001
from __future__ import annotations

import json
import random
import sys
import tracemalloc
from pathlib import Path
from timeit import repeat

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
sys.path.insert(0, str(HERE))

from original_lcs import longest_common_substring as original

from dynamic_programming.longest_common_substring import longest_common_substring

SIZES = [125, 250, 500, 1000, 2000, 4000]  # doubling, n == m


def random_text(length: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("abcd") for _ in range(length))


def best_time(func, text1: str, text2: str) -> float:
    return min(repeat(lambda: func(text1, text2), number=1, repeat=3))


def peak_memory(func, text1: str, text2: str) -> int:
    tracemalloc.start()
    func(text1, text2)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def main() -> None:
    rows = []
    for n in SIZES:
        a, b = random_text(n, 1), random_text(n, 2)
        assert original(a, b) == longest_common_substring(a, b)
        rows.append(
            {
                "n": n,
                "time_two_row_s": best_time(longest_common_substring, a, b),
                "time_original_s": best_time(original, a, b),
            }
        )

    print(f"{'n=m':>6}{'two-row (s)':>14}{'ratio':>8}{'original (s)':>15}{'ratio':>8}")
    for i, row in enumerate(rows):
        if i:
            r_new = row["time_two_row_s"] / rows[i - 1]["time_two_row_s"]
            r_old = row["time_original_s"] / rows[i - 1]["time_original_s"]
        else:
            r_new = r_old = float("nan")
        print(
            f"{row['n']:>6}{row['time_two_row_s']:>14.4f}{r_new:>8.2f}"
            f"{row['time_original_s']:>15.4f}{r_old:>8.2f}"
        )

    # Expected curve: t = c * n^2, with c fitted at the largest size.
    c = rows[-1]["time_two_row_s"] / rows[-1]["n"] ** 2
    ns = [r["n"] for r in rows]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
    ax1.plot(ns, [r["time_two_row_s"] for r in rows], "o-", label="two-row (measured)")
    ax1.plot(ns, [r["time_original_s"] for r in rows], "s-", label="full table")
    ax1.plot(ns, [c * n * n for n in ns], "k--", label="expected c * n^2")
    ax1.set_xlabel("n (= m)")
    ax1.set_ylabel("seconds")
    ax1.set_title("time vs n")
    ax1.legend()
    ax2.loglog(ns, [r["time_two_row_s"] for r in rows], "o-", label="two-row")
    ax2.loglog(ns, [c * n * n for n in ns], "k--", label="slope 2 reference")
    ax2.set_xlabel("n (= m)")
    ax2.set_ylabel("seconds")
    ax2.set_title("log-log: slope ~ 2 means O(n*m)")
    ax2.legend()
    fig.tight_layout()
    fig.savefig(HERE / "time_vs_n.png", dpi=130)

    # Memory with tracemalloc, two 2,000-character strings.
    a, b = random_text(2000, 11), random_text(2000, 12)
    mem_old = peak_memory(original, a, b)
    mem_new = peak_memory(longest_common_substring, a, b)
    print("\ntracemalloc peak, two 2000-char strings:")
    print(f"  original full table : {mem_old / 1e6:8.2f} MB ({mem_old} bytes)")
    print(f"  two-row version     : {mem_new / 1e3:8.2f} KB ({mem_new} bytes)")
    print(f"  reduction           : {mem_old / mem_new:8.0f}x")

    # Same-length vs unbalanced strings: space follows the SHORTER string.
    long_text, short_text = random_text(4000, 21), random_text(100, 22)
    mem_unbalanced = peak_memory(longest_common_substring, long_text, short_text)
    mem_unbalanced_swapped = peak_memory(
        longest_common_substring, short_text, long_text
    )
    print(
        f"  4000 x 100 chars    : {mem_unbalanced} bytes "
        f"(swapped: {mem_unbalanced_swapped} bytes)"
    )

    (HERE / "bench_results.json").write_text(
        json.dumps(
            {
                "timings": rows,
                "tracemalloc_2000x2000_bytes": {
                    "original": mem_old,
                    "two_row": mem_new,
                },
                "tracemalloc_4000x100_bytes": {
                    "two_row": mem_unbalanced,
                    "two_row_swapped_args": mem_unbalanced_swapped,
                },
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
