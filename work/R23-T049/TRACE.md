# Seeded TSP Generation Trace

## Setup

The run used `uv run --python 3.15 python -m pdb work/R23-T049/trace_generation.py`
and stopped at explicit `breakpoint()` calls after each generation stage.
Python's `random` module was seeded with `23`. The four city coordinates were
`{0: [0, 0], 1: [0, 3], 2: [4, 3], 3: [4, 0]}`. The population size was 4,
crossover probability was 0.8, and mutation probability was 0.5.

| Stage | Variables inspected | Values |
| --- | --- | --- |
| Initialization | `cities_list` | `[1, 2, 3]` |
| Initial population | `population` | `[[0, 2, 1, 3, 0], [0, 3, 2, 1, 0], [0, 2, 3, 1, 0], [0, 3, 1, 2, 0]]` |
| Fitness | `fitness_values` | `[0.05555555555555555, 0.07142857142857142, 0.0625, 0.05555555555555555]` |
| Best initial tour | `best_path`, `best_distance` | `[0, 3, 2, 1, 0]`, `14.0` |
| Tournament selection | `tournament_selection` | `[[0, 3, 1, 2, 0], [0, 3, 2, 1, 0], [0, 2, 1, 3, 0], [0, 2, 1, 3, 0]]` |
| Roulette selection | `roulette_selection` | `[[0, 3, 2, 1, 0], [0, 2, 1, 3, 0], [0, 3, 2, 1, 0], [0, 2, 1, 3, 0]]` |
| After crossover | `crossover_results` | `[[0, 3, 2, 1, 0], [0, 2, 1, 3, 0], [0, 3, 2, 1, 0], [0, 2, 1, 3, 0]]` |
| After mutation | `next_generation` | `[[0, 3, 2, 1, 0], [0, 3, 1, 2, 0], [0, 1, 2, 3, 0], [0, 2, 3, 1, 0]]` |

For comparison, the harness snapshots and restores the random state around
`chose_ts`; the production `main` uses `chose_rws`. Restoring the state makes
the roulette selection, crossover, and mutation sequence the same as the one
generation exercised by the doctest.

## Observation

The selected population contains two copies of each tour. Since each crossover
pair is identical, crossover at probability 0.8 has no visible effect on this
seed. Mutation is the stage that introduces the varied routes in the final
population. The doctest records fitness, roulette selection, the unchanged
crossover result, and post-mutation routes so the trace can catch changes at
each point.
