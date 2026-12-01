# ODE Solver Comparison

## Shared Problem

All three solvers were run on $dy/dx = y$, with $y(0) = 1$, from $x=0$ to
$x=1$. The exact endpoint is $e$, and the table gives the absolute endpoint
error $|y(1)-e|$. `compare_test.py` applies all three implementations to the
same 10 step sizes; the required sizes 0.1, 0.05, and 0.025 are shown here.
It also checks array lengths, initial values, finite results, and measured
convergence orders.

| Step size $h$ | Explicit Euler | Modified Euler | Runge-Kutta (RK4) |
| ---: | ---: | ---: | ---: |
| 0.1 | 1.245394e-1 | 4.200982e-3 | 2.084324e-6 |
| 0.05 | 6.498412e-2 | 1.090774e-3 | 1.358027e-7 |
| 0.025 | 3.321799e-2 | 2.778841e-4 | 8.666190e-9 |

Halving $h$ reduces the errors by approximately 1.92x, 3.85x, and 15.35x,
respectively, giving observed orders near 0.94, 1.95, and 3.94. These agree
with the expected global error orders $O(h)$, $O(h^2)$, and $O(h^4)$.

## API

Each function accepts the same five positional values: an ODE function, the
initial $y$, starting $x$, step size, and end $x$. The names differ slightly:
`explicit_euler` uses `ode_func` and `step_size`; `euler_modified` uses
`ode_func` and `step_size` in its signature but describes the size as
`stepsize` in its docstring; `runge_kutta` uses `f` and `h`. All return a NumPy
array containing the initial value and one value per step. Only `explicit_euler`
and `euler_modified` provide parameter and return type annotations.

The algorithms also differ in work per step: explicit Euler evaluates the
derivative once, modified Euler twice, and classical RK4 four times.

## Speed

`compare_test.py` benchmarks five repeats of three batches, with each batch
running all 10 step sizes for one solver. The table reports the median time per
10-input batch. Measurements are specific to this machine and Python build.

| Solver | Median per batch (ms) | Relative to explicit Euler |
| --- | ---: | ---: |
| Explicit Euler | 0.738 | 1.00x |
| Modified Euler | 1.609 | 2.18x |
| Runge-Kutta (RK4) | 3.059 | 4.15x |

Measured with CPython 3.15.2 free-threaded and the repository's NumPy
environment on macOS. For this equation and these inputs, explicit Euler is
fastest, but its errors are much larger. Modified Euler is a clear accuracy
improvement for modest extra time. RK4 is most accurate, with the highest
runtime.

## Recommendation

For a beginner learning numerical ODE methods, start with `explicit_euler`:
its single-slope update is the easiest to follow and makes the first-order
error visible. Then compare `euler_modified` to see how a second slope improves
accuracy, and use RK4 when higher accuracy per step matters. The best choice
depends on the accuracy and runtime needed; this single equation is not a
universal benchmark.

Run the evidence with `uv run python work/R23-T047/compare_test.py`.