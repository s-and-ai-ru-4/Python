# Laplacian Filter Doctest Coverage

## Baseline

Before editing, the existing invalid-kernel doctest passed (1 pytest item).
The requested directory coverage command reported
`laplacian_filter.py`: 17 statements, 8 missed, 53% coverage. The uncovered
lines were 60 and 67-81: the valid-kernel return path and the interactive
script entry point.

The project declares Python `>=3.15`, so `uv run --python 3.12` fails project
resolution. The task requires Python 3.12 for OpenCV wheels; the commands below
use `--no-project` to run the requested interpreter and dependencies while
still using the repository pytest configuration.

## After

The doctests use one 3x3 `uint8` NumPy array and cover kernel sizes 1, 3, 5,
and 7, plus the invalid size 0. `my_laplacian` coverage is 100%: 5 of 5
executable statements covered, with no missing lines. The full file reports
59% because its interactive image-loading and display block is not executed by
the doctests.

Commands:

```text
uv run --no-project --python 3.12 --with numpy --with opencv-python-headless --with pytest --with pytest-cov pytest digital_image_processing/filters/laplacian_filter.py --cov=digital_image_processing/filters --cov-report=term-missing
uv run --no-project --python 3.12 --with numpy --with opencv-python-headless python -m doctest -v digital_image_processing/filters/laplacian_filter.py
```

The coverage run emits a warning that Coverage.py cannot parse
`local_binary_pattern.py` under Python 3.12. It is an unrelated module in the
broader `filters` coverage target; the Laplacian doctests pass, and the
function-specific coverage report is 100%.
