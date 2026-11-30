# R23-T035 — Fully typing `fuzzy_logic/fuzzy_operations.py`

Student: Shivansh Gaur (2601010337)

## Commands

```
uv run --python 3.15 --with ty ty check fuzzy_logic/fuzzy_operations.py   # as in .github/workflows/ty.yml
mypy --ignore-missing-imports --disallow-untyped-defs --disallow-incomplete-defs fuzzy_logic/fuzzy_operations.py
python -m doctest -v fuzzy_logic/fuzzy_operations.py
```

Outputs are saved next to this file: `ty_before.txt`, `ty_after.txt`,
`mypy_strict_before.txt`, `mypy_strict_after.txt`, `doctest_after.txt`.

## Before / after

| Check | Before | After |
|---|---|---|
| `ty check` diagnostics located in `fuzzy_logic/fuzzy_operations.py` | 0 | 0 |
| `ty check` total | 4 (all are `renamed-rule` warnings about `[tool.ty.rules]` in `pyproject.toml`, none in this file) | same 4, unchanged |
| `mypy --disallow-untyped-defs` | **2 errors**: `intersection` (line 93), `union` (line 141) | **clean** |
| `ruff check` / `ruff format --check` | clean | clean |
| Doctests | 22 passed | 22 passed |

**Honest note:** `ty` as configured in this repo reports nothing for this file
*before* the change, because it does not flag a missing parameter annotation (it
infers `other` as `Unknown`). So the `ty` before/after output is the same for this
file. The two untyped functions were only visible with a strict checker (mypy
`--disallow-untyped-defs`), which is why that output is included as the
before/after evidence. The 4 remaining `ty` warnings are from `pyproject.toml`
(rule names that ty has since renamed) and are out of scope for this task.

## Changes

| Where | Change |
|---|---|
| `FuzzySet.intersection` | `other` -> `other: FuzzySet` |
| `FuzzySet.union` | `other` -> `other: FuzzySet` |
| `FuzzySet.plot` | already `-> None`; the locals are now typed (`x: np.ndarray`, `y: list[float]`) and `membership` is called with `float(xi)` instead of passing a `numpy.float64` to a `float` parameter |

No behaviour change: all 22 doctests pass unchanged.

## A real bug I found but did NOT fix (out of scope, flagged)

`FuzzySet.intersection` builds `FuzzySet(name, left, right, peak)` but the
dataclass field order is `(name, left_boundary, peak, right_boundary)`. The
`peak` and `right_boundary` are swapped, so the result is not a valid triangle:

```
>>> FuzzySet("a", 0.1, 0.2, 0.3).intersection(FuzzySet("b", 0.4, 0.5, 0.6))
FuzzySet(name='a ∩ b', left_boundary=0.4, peak=0.3, right_boundary=0.35)
#                                              ^ peak < ... > right: 0.4 > 0.3
```

(The two inputs do not overlap at all, so a correct answer would be an empty
set; the swap makes it worse.) The type checker cannot see this because all
three arguments are floats. Existing doctests (class docstring and the method
docstring) encode the current, wrong output, so fixing it changes expected
output and breaks the "behaviour unchanged / 22 doctests pass" criterion of this
task. It deserves its own issue/PR.
