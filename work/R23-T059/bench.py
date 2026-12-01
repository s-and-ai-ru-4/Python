# ruff: noqa: INP001
"""Measure proof-of-work attempts and runtime across difficulty and payload sizes."""

import csv
import statistics
import sys
import timeit
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

# This local import follows the path setup needed for direct script execution.
from blockchain.simple_proof_of_work import proof_of_work  # noqa: I001


RESULTS_DIR = Path(__file__).parent
DIFFICULTY_RUNS = 100
DIFFICULTIES = range(1, 6)
PAYLOAD_SIZES = (64, 128, 256, 512, 1024, 2048)
PAYLOAD_RUNS = 20


def measure_difficulty(difficulty: int) -> list[tuple[int, float]]:
    """Return attempts and elapsed seconds for independent inputs."""
    measurements = []
    for run in range(DIFFICULTY_RUNS):
        transactions = f"difficulty-{difficulty}-run-{run}"
        result: list[tuple[int, str]] = []
        timer = timeit.Timer(
            lambda target=result,
            block=run,
            payload=transactions,
            previous=f"previous-{run}",
            level=difficulty: target.append(
                proof_of_work(block, payload, previous, level)
            )
        )
        elapsed = timer.timeit(number=1)
        nonce, _ = result[0]
        measurements.append((nonce + 1, elapsed))
    return measurements


def measure_payload_sizes() -> list[tuple[int, float, float]]:
    """Return mean runtime and attempts for six payload sizes at difficulty 3."""
    measurements = []
    for size in PAYLOAD_SIZES:
        attempts_per_run = []
        elapsed_per_run = []
        for run in range(PAYLOAD_RUNS):
            suffix = f"{run:04d}"
            transactions = suffix + "x" * (size - len(suffix))
            result: list[tuple[int, str]] = []
            timer = timeit.Timer(
                lambda target=result,
                block=run,
                payload=transactions,
                previous="fixed-previous-hash": target.append(
                    proof_of_work(block, payload, previous, 3)
                )
            )
            elapsed_per_run.append(timer.timeit(number=1))
            attempts_per_run.append(result[0][0] + 1)
        measurements.append(
            (
                size,
                statistics.mean(elapsed_per_run),
                statistics.mean(attempts_per_run),
            )
        )
    return measurements


def write_difficulty_csv(
    measurements: dict[int, list[tuple[int, float]]]
) -> None:
    """Write the per-run attempts and elapsed seconds to a CSV file."""
    with (RESULTS_DIR / "difficulty_results.csv").open("w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(("difficulty", "run", "attempts", "elapsed_seconds"))
        for difficulty, runs in measurements.items():
            for run_number, (attempts, elapsed) in enumerate(runs, start=1):
                writer.writerow((difficulty, run_number, attempts, f"{elapsed:.9f}"))


def write_payload_csv(measurements: list[tuple[int, float, float]]) -> None:
    """Write payload size, mean attempts, and elapsed seconds to a CSV file."""
    with (RESULTS_DIR / "payload_results.csv").open("w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(
            (
                "transaction_bytes",
                "difficulty",
                "mean_attempts",
                "mean_seconds",
                "seconds_per_attempt",
            )
        )
        for size, elapsed, attempts in measurements:
            writer.writerow(
                (
                    size,
                    3,
                    f"{attempts:.1f}",
                    f"{elapsed:.9f}",
                    f"{elapsed / attempts:.12f}",
                )
            )


def plot_difficulty_results(
    measurements: dict[int, list[tuple[int, float]]]
) -> None:
    """Plot empirical attempts and runtime against theoretical expectations."""
    difficulties = list(measurements)
    expected_attempts = [16**difficulty for difficulty in difficulties]
    mean_attempts = [
        statistics.mean(attempts for attempts, _ in measurements[difficulty])
        for difficulty in difficulties
    ]
    mean_seconds = [
        statistics.mean(elapsed for _, elapsed in measurements[difficulty])
        for difficulty in difficulties
    ]
    seconds_per_attempt = mean_seconds[0] / mean_attempts[0]
    predicted_seconds = [
        seconds_per_attempt * attempts for attempts in expected_attempts
    ]

    figure, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].plot(difficulties, mean_attempts, "o-", label="Measured mean")
    axes[0].plot(difficulties, expected_attempts, "s--", label="$16^d$ expected")
    axes[0].set_yscale("log")
    axes[0].set_xlabel("Difficulty (leading hex zeros)")
    axes[0].set_ylabel("Hash attempts (log scale)")
    axes[0].set_title("Attempts grow exponentially with difficulty")
    axes[0].legend()

    axes[1].plot(expected_attempts, mean_seconds, "o-", label="Measured mean")
    axes[1].plot(
        expected_attempts, predicted_seconds, "s--", label="Linear expected time"
    )
    axes[1].set_xscale("log")
    axes[1].set_yscale("log")
    axes[1].set_xlabel("Expected attempts ($16^d$)")
    axes[1].set_ylabel("Mean elapsed seconds (log scale)")
    axes[1].set_title("Runtime tracks the number of attempts")
    axes[1].legend()
    figure.tight_layout()
    figure.savefig(RESULTS_DIR / "difficulty_scaling.png", dpi=160)
    plt.close(figure)


def plot_payload_results(measurements: list[tuple[int, float, float]]) -> None:
    """Plot runtime for six doubling transaction payload sizes."""
    sizes = [size for size, _, _ in measurements]
    seconds_per_attempt = [seconds / attempts for _, seconds, attempts in measurements]
    baseline = seconds_per_attempt[0]
    expected_linear = [baseline * size / sizes[0] for size in sizes]

    figure, axis = plt.subplots(figsize=(7, 5))
    axis.plot(
        sizes,
        seconds_per_attempt,
        "o-",
        label="Measured seconds per attempt (difficulty 3)",
    )
    axis.plot(sizes, expected_linear, "s--", label="Linear payload-size reference")
    axis.set_xscale("log", base=2)
    axis.set_yscale("log")
    axis.set_xlabel("Transaction payload size (bytes, doubling)")
    axis.set_ylabel("Mean seconds per attempted hash (log scale)")
    axis.set_title(f"Payload hash cost ({PAYLOAD_RUNS} runs per size)")
    axis.legend()
    figure.tight_layout()
    figure.savefig(RESULTS_DIR / "payload_scaling.png", dpi=160)
    plt.close(figure)


def main() -> None:
    """Run the measurements and create CSV and plot evidence."""
    difficulty_results = {
        difficulty: measure_difficulty(difficulty) for difficulty in DIFFICULTIES
    }
    payload_results = measure_payload_sizes()
    write_difficulty_csv(difficulty_results)
    write_payload_csv(payload_results)
    plot_difficulty_results(difficulty_results)
    plot_payload_results(payload_results)

    print(f"Difficulty results ({DIFFICULTY_RUNS} independent runs per level):")
    for difficulty, runs in difficulty_results.items():
        attempts = [count for count, _ in runs]
        elapsed = [seconds for _, seconds in runs]
        print(
            f"difficulty={difficulty}: expected_attempts={16**difficulty}, "
            f"mean_attempts={statistics.mean(attempts):.1f}, "
            f"mean_seconds={statistics.mean(elapsed):.6f}, "
            f"attempts_per_second={sum(attempts) / sum(elapsed):.0f}"
        )

    print(f"\nDoubling transaction payloads (difficulty 3, {PAYLOAD_RUNS} runs each):")
    for size, elapsed, attempts in payload_results:
        print(
            f"bytes={size}: mean_attempts={attempts:.1f}, "
            f"mean_seconds={elapsed:.6f}, "
            f"seconds_per_attempt={elapsed / attempts:.9f}"
        )


if __name__ == "__main__":
    main()
