# R23-T051 - properties for `maths/points_are_collinear_3d.py`

Tests: `work/R23-T051/test_points_are_collinear_3d_properties.py` (Hypothesis, default 100 examples each).

| Property | Why it must hold |
|---|---|
| `B = A + t*v`, `C = A + s*v` are collinear for any integer `t`, `s` | Both `AB = t*v` and `AC = s*v` are multiples of `v`, so `AB x AC = 0`. |
| Order of the three points does not matter | The three points are collinear or not no matter which one we call A; swapping only flips the sign of the cross vector, and the check only compares it with zero. |
| Moving `C` off the line by `w` (not parallel to `v`) makes the points non-collinear | `AB x AC = t * (v x w)`, which is non-zero when `t != 0` and `w` is not parallel to `v`. |
| Two identical points + any third point are collinear | `AB` or `AC` is the zero vector, so the cross vector is zero. |

## Accuracy rounding

`are_collinear` rounds each cross-vector component to `accuracy` decimals (default 10) before comparing with 0.
The tests use **integers** so every product is exact and the result never depends on rounding.
With floats the answer depends on `accuracy`, so the code change adds doctests instead:

| C | accuracy | result |
|---|---|---|
| (2, 2, 2 + 1e-9) | 8 | True (1e-9 rounds to 0) |
| (2, 2, 2 + 1e-9) | 9 or 10 | False |
| (2, 2, 2 + 1e-4) | 3 | True |
| (2, 2, 2 + 1e-4) | 4 | False |

No failing input was found, so no fix to the algorithm was needed.
