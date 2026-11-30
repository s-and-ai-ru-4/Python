# R23-T052 — `conversions/cmyk_to_rgb.py` (variant of `rgb_cmyk_conversion.py`)

Student: Arnav Agarwal (2601010061) · Issue: #7

## What the variant does

`rgb_to_cmyk(r, g, b)` turns RGB (0..255) into CMYK percentages (0..100).
`cmyk_to_rgb(c, m, y, k)` is its inverse:

```
R = round(255 * (1 - C/100) * (1 - K/100))
G = round(255 * (1 - M/100) * (1 - K/100))
B = round(255 * (1 - Y/100) * (1 - K/100))
```

Example: `rgb_to_cmyk(51, 153, 204)` → `(75, 25, 0, 20)` → `cmyk_to_rgb(75, 25, 0, 20)` → `(51, 153, 204)`.

## Time and space

| | `rgb_to_cmyk` (existing) | `cmyk_to_rgb` (new) |
|---|---|---|
| Time complexity | O(1) | O(1) |
| Space complexity | O(1) | O(1) |
| Measured time per call | ~722 ns | ~1041 ns |
| Round trip (both calls) | ~1751 ns | |

Measured with `timeit` (best of 5 × 200,000 calls) on CPython 3.13, Linux.
Both functions do a fixed number of arithmetic steps; `cmyk_to_rgb` is a bit
slower because it validates four inputs in a loop instead of three in one
expression.

## Round-trip accuracy

Doctest checks 8 colours (white, gray, black, red, green, blue and two mixed
colours) round-trip within ±1 per channel. Over a sweep of 636,056 RGB colours
(every 3rd value per channel) the largest error was **2**, in about 5% of
colours. Cause: `rgb_to_cmyk` rounds to whole percents, and 1% of ink is
2.55 RGB units, so that information is lost before `cmyk_to_rgb` runs.

## Checks run

- `python3 scripts/validate_filenames.py` — pass
- `uvx ruff check conversions` and `uvx ruff format --check conversions` — pass
- `pytest --doctest-modules conversions/` — 83 passed
