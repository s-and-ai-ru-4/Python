# ruff: noqa: INP001, T100
"""Run and expose one deterministic generation for interactive pdb tracing."""

import copy
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from genetic_algorithm.travelling_salesman_problem import (
    chose_rws,
    chose_ts,
    crossing,
    fitness,
    init,
    mutate,
)

TINY_CITIES = {
    0: [0, 0],
    1: [0, 3],
    2: [4, 3],
    3: [4, 0],
}
SEED = 23
POPULATION_SIZE = 4
CROSSOVER_PROBABILITY = 0.8
MUTATION_PROBABILITY = 0.5


def trace_one_generation() -> dict[str, object]:
    """Pause at each generation stage so pdb can inspect its local values."""
    random.seed(SEED)
    population, cities_list = init(TINY_CITIES, POPULATION_SIZE)
    breakpoint()

    fitness_values, best_path, best_distance = fitness(
        TINY_CITIES, population, [], float("inf")
    )
    breakpoint()

    selection_state = random.getstate()
    tournament_selection = chose_ts(fitness_values, population, POPULATION_SIZE)
    random.setstate(selection_state)
    roulette_selection = chose_rws(fitness_values, population, POPULATION_SIZE)
    breakpoint()

    next_generation = copy.deepcopy(roulette_selection)
    for index in range(POPULATION_SIZE // 2):
        next_generation[index], next_generation[index + POPULATION_SIZE // 2] = (
            crossing(
                next_generation[index],
                next_generation[index + POPULATION_SIZE // 2],
                CROSSOVER_PROBABILITY,
                cities_list,
            )
        )
    crossover_results = copy.deepcopy(next_generation)
    breakpoint()

    for index in range(POPULATION_SIZE):
        next_generation[index] = mutate(next_generation[index], MUTATION_PROBABILITY)
    breakpoint()

    return {
        "population": population,
        "fitness": fitness_values,
        "best_path": best_path,
        "best_distance": best_distance,
        "tournament_selection": tournament_selection,
        "roulette_selection": roulette_selection,
        "crossover_results": crossover_results,
        "mutate_results": next_generation,
    }


if __name__ == "__main__":
    print(trace_one_generation())
