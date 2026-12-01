# R23-T059 proof-of-work complexity measurements

## Expected complexity

The function hashes successive nonces until a SHA-256 digest starts with
`difficulty` hexadecimal zeroes. A uniformly distributed hexadecimal digit is
zero with probability `1/16`, so the success probability per hash is
`1 / 16**difficulty`. The attempt count is geometrically distributed with
expected value `16**difficulty`. Therefore, for fixed-size block data, expected
runtime is `O(16**difficulty)`. If the concatenated block data has length `L`,
hashing and encoding each candidate makes byte-processing cost
`O(L * 16**difficulty)`. Extra algorithm state is constant size.

## Method

Ran `uv run python work/R23-T059/bench.py`. It used `timeit` for 100 independent
inputs at each difficulty 1–5 and measured the returned nonce plus one as the
number of attempts. To measure payload scaling separately, it used 20
independent inputs per payload size at difficulty 3, with transaction sizes of
64, 128, 256, 512, 1,024, and 2,048 bytes. The plotted seconds per attempt
reduce the effect of random differences in nonce counts. The baseline
transaction-size reference is linear; fixed Python overhead means measured
payload cost need not be exactly linear for these short inputs.

The input pairs and measurements are preserved in `difficulty_results.csv` and
`payload_results.csv`. The plots are `difficulty_scaling.png` and
`payload_scaling.png`.

## Difficulty results

| Difficulty | Expected attempts (`16**d`) | Mean measured attempts (100 runs) | Growth from prior level |
| ---: | ---: | ---: | ---: |
| 1 | 16 | 15.6 | — |
| 2 | 256 | 245.5 | 15.7× |
| 3 | 4,096 | 4,069.1 | 16.6× |
| 4 | 65,536 | 68,854.0 | 16.9× |
| 5 | 1,048,576 | 853,892.9 | 12.4× |

The endpoint geometric growth over the four difficulty increments is about
15.3× per level, close to the theoretical 16×. The lower final step is normal
sampling variation in a geometric search; the measured difficulty-5 mean was
about 0.81 of its expectation. Mean runtimes were 0.000005, 0.000064, 0.001041,
0.017298, and 0.218470 seconds for difficulties 1 through 5. For difficulties
2–5, observed throughput stayed around 3.8–4.0 million attempts per second,
consistent with runtime following attempt count.

## Payload results

Each row is the mean over 20 separate difficulty-3 inputs.

| Transaction bytes | Mean attempts | Mean seconds | Seconds per attempt |
| ---: | ---: | ---: | ---: |
| 64 | 2,305.2 | 0.000602 | 0.261 µs |
| 128 | 3,366.9 | 0.000947 | 0.281 µs |
| 256 | 4,413.6 | 0.001416 | 0.321 µs |
| 512 | 4,531.1 | 0.001807 | 0.399 µs |
| 1,024 | 2,530.9 | 0.001435 | 0.567 µs |
| 2,048 | 2,897.2 | 0.002505 | 0.865 µs |

Seconds per attempt increase as payload bytes increase because each loop builds,
encodes, and hashes the block string. The attempt count varies independently
with the nonce search, which is why the payload plot normalizes by attempts.

## Checks

- Baseline before changes: `uv run pytest blockchain/simple_proof_of_work.py --doctest-modules -v` — 1 doctest group passed.
- Final required check: `uv run python work/R23-T059/bench.py && uv run pytest blockchain/simple_proof_of_work.py` — benchmark completed; 1 doctest group passed.
- `uv run python -m doctest -v blockchain/simple_proof_of_work.py` — 5 existing doctest examples passed. The task brief says 7, but this repository snapshot contains 5 `>>>` examples; all five were preserved exactly.
- The negative-difficulty path was called directly and raised `ValueError("difficulty must be a non-negative integer")` as before. That error case is not currently shown as a doctest in this file.
