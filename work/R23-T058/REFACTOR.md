# R23-T058 refactor evidence

File: `electronics/resistor_color_code.py`

## Baseline

Before editing, ran:

```text
uv run pytest electronics/resistor_color_code.py --cov=electronics.resistor_color_code --cov-report=term-missing -v
```

Result: 7 doctest groups passed; 74 statements, 3 missed, 96% coverage. The
missed statements were in the module's `__main__` entry point (lines 368 and
372–374 at baseline).

Ran `uvx ruff check --select C90 electronics/resistor_color_code.py` and it
passed. For per-function C901 numbers, ran Ruff with
`--select C901 --config 'lint.mccabe.max-complexity = 0'` to report scores
below the repository's normal threshold.

## Changes

- Added `_validate_color` to share common membership validation while keeping
  the existing generic and band-specific `ValueError` messages.
- Added `_get_color_value` to share validation plus lookup across significant
  digits, multiplier, tolerance, and temperature coefficient lookups.
- Simplified `check_validity` into guard clauses and routed color validation
  through the shared helper.
- Simplified `calculate_resistance` after validation; its inputs either pass
  validation or raise, so the old unreachable false-return branch was removed.
- Added precise list and return type annotations. Existing doctest examples
  were left unchanged; the new helpers also have doctests.

## Complexity

Scores are Ruff C901 cyclomatic complexity values.

| Function | Before | After |
| --- | ---: | ---: |
| `check_validity` | 5 | 4 |
| `calculate_resistance` | 5 | 2 |
| `get_significant_digits` | 3 | 2 |
| `get_band_type_count` | 3 | 3 |
| `get_multiplier` | 2 | 1 |
| `get_tolerance` | 2 | 1 |
| `get_temperature_coeffecient` | 2 | 1 |
| Worst function score | 5 | 3 |

The new `_validate_color` and `_get_color_value` helpers score 2 and 1.

## Final checks

- `uvx ruff check electronics/resistor_color_code.py`: passed.
- `uvx ruff check --select C90 electronics/resistor_color_code.py`: passed.
- `uv run pytest electronics/resistor_color_code.py --doctest-modules --cov=electronics.resistor_color_code --cov-report=term-missing -v`: 9 doctest groups passed (the original 24 examples plus helper examples); 59 statements, 2 missed, 97% coverage. The missed lines are the module's `__main__` entry point (394–396).

The existing valid and erroneous-input doctests, including the module's ten
`ValueError` paths, continue to pass with their expected messages.
