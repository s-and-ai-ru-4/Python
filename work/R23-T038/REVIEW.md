# Strict Ruff Review — `R23-T038` (`geometry/braik_mac_construction.py`)

## 1. Baseline Check
- `uvx ruff check geometry/braik_mac_construction.py` (repo config): `All checks passed!`
- `uvx ruff check --select ALL geometry/braik_mac_construction.py`: **28 findings** across **10 rule codes**.

## 2. Findings Grouped by Rule Code & Decisions

| Rule Code | Count | Meaning | Decision & Rationale |
| --- | ---: | --- | --- |
| `EM101` | 4 | Exception must not use a string literal, assign to variable first | **Fixed** — assigned `msg = ...` before all 4 `raise TypeError(msg)` calls (`Point.__post_init__` and `BraikMac.__post_init__`), keeping exception types and messages identical. |
| `D205` | 3 | 1 blank line required between summary line and description | **Fixed** — formatted module, `Point`, and `BraikMac` docstrings with a concise summary line followed by a blank line. |
| `D212` | 3 | Multi-line docstring summary should start at the first line | **Fixed** — moved summary text onto the opening `"""` line. |
| `D400` | 2 | First line should end with a period | **Fixed** — ended docstring summary lines with a period. |
| `D415` | 2 | First line should end with `.`, `?`, or `!` | **Fixed** — resolved together with `D400`. |
| `D102` | 1 | Missing docstring in public method (`BraikMac.generate`) | **Fixed** — added a one-line docstring to `BraikMac.generate`. |
| `COM812` | 6 | Trailing comma missing | **Not fixed** — `pyproject.toml` explicitly lists `COM` as `-- DO NOT FIX` because it can conflict with `ruff format`. |
| `TRY003` | 4 | Avoid specifying long messages outside the exception class | **Not fixed** — `CONTRIBUTING.md` uses standard `TypeError`/`ValueError` with descriptive messages rather than custom exception subclasses per error string. |
| `D105` | 2 | Missing docstring in magic method (`__post_init__`) | **Not fixed** — dataclass `__post_init__` validation is an internal hook already described in the class docstring. |
| `CPY001` | 1 | Missing copyright notice at top of file | **Not fixed** — TheAlgorithms/Python uses a repository-wide `LICENSE.md` (MIT) without per-file copyright headers. |

**Total fixed:** 6 rule codes (`EM101`, `D205`, `D212`, `D400`, `D415`, `D102`; 15 findings).

## 3. Post-Edit Verification
- `uvx ruff check geometry/braik_mac_construction.py`: `All checks passed!`
- `uvx ruff check --select ALL geometry/braik_mac_construction.py`: reduced from 28 findings to 9 justified findings (`COM812` ×6, `D105` ×2, `CPY001` ×1; `TRY003` was also resolved by moving messages to variables).
- `uv run pytest geometry/braik_mac_construction.py`: all doctests pass with unchanged behaviour.
