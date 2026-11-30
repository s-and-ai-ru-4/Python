# R23-T054 - ELU vs SELU vs Leaky ReLU

Files (all in `neural_network/activation_functions/`): `exponential_linear_unit.py`,
`scaled_exponential_linear_unit.py`, `leaky_rectified_linear_unit.py`.
Check: `pytest work/R23-T054/compare_test.py` (5 tests, 12 shared inputs) - pass.

## API differences

| | ELU | SELU | Leaky ReLU |
|---|---|---|---|
| Function | `exponential_linear_unit(vector, alpha)` | `scaled_exponential_linear_unit(vector, alpha=1.6732, lambda_=1.0507)` | `leaky_rectified_linear_unit(vector, alpha)` |
| Arguments | `alpha` is required | `alpha` and `lambda_` have defaults; scale argument is called `lambda_` | `alpha` is required |
| Input/output | `np.ndarray` -> `np.ndarray` | same | same |
| x > 0 | `x` | `lambda_ * x` | `x` |
| x <= 0 | `alpha * (e^x - 1)` | `lambda_ * alpha * (e^x - 1)` | `alpha * x` |

None of them accepts a plain float; all need a numpy array.

## Results

- `ELU(x, alpha) == SELU(x, alpha, lambda_=1)` on all 12 inputs (exact).
- `SELU(x, 1.6732, 1.0507) == 1.0507 * ELU(x, 1.6732)` (`np.allclose`).
- For positive inputs ELU and Leaky ReLU are identical (both return `x`); for negative inputs they differ.

## Edge values

| input | ELU (alpha=1) | Leaky ReLU (alpha=0.3) |
|---|---|---|
| 0 | 0 | 0 |
| -1000 | -1.0 (saturates at -alpha) | -300.0 (keeps falling) |

`ELU` with `alpha=0` gives ReLU (negative inputs return `-0.0`).

## Speed (best of 5, microseconds per call)

| input size | ELU | SELU | Leaky ReLU |
|---|---|---|---|
| 12 | 2.84 | 3.63 | 2.11 |
| 100,000 | 317 | 285 | 125 |

Leaky ReLU is fastest because it needs no `exp`. ELU and SELU are close; SELU did slightly better at 100k, which is noise-level (same operations plus one multiply).

## Recommendation for a beginner

Start with Leaky ReLU: one formula, no exponential, fastest. Use ELU when you want smooth negative outputs that saturate; use SELU only with its documented constants and a network designed for self-normalisation.

## Code change

Doctests added to `exponential_linear_unit.py` for the edge values (0, large negative, alpha=0), agreement with SELU (scale 1 and the documented constants) and Leaky ReLU on positive inputs. The 2 original doctests still pass.
