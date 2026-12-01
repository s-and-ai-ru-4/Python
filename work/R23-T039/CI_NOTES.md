# CI & Repo Tooling Notes — `R23-T039` (`digital_image_processing/dithering/burkes.py`)

## 1. Why `build.yml` Skips `digital_image_processing/`

In `.github/workflows/build.yml` (lines 25–40), the test job runs `uv sync --group=test` on `.python-version` (`3.15t`, free-threaded Python) and invokes `pytest` with:

```yaml
--ignore=digital_image_processing/
```

As explained in the workflow comments and `pyproject.toml` (lines 41–48):
- `opencv-python` does **not** ship a free-threaded `cp315t` wheel yet and fails to build from source under Python 3.15t (CMake), which would block `uv sync` for every CI job.
- `opencv-python` is therefore isolated in `[dependency-groups] cv` instead of core `dependencies`, and `digital_image_processing/` (which is mostly `cv2`-based, including `from cv2 import ...` at top level in `burkes.py`) is skipped in `build.yml`.

## 2. How `pytest` Collects & Reports Doctests

In `pyproject.toml` under `[tool.pytest]`:
```toml
[tool.pytest]
ini_options.addopts = [
  "--durations=10",
  "--doctest-modules",
  "--showlocals",
]
```
Because `--doctest-modules` is enabled globally, `pytest` treats doctests inside every non-ignored `.py` module as test items, and `build.yml` reports coverage via `--cov-report=term-missing:skip-covered --cov=. .`.

## 3. `DIRECTORY.md`, `build_directory_md.py`, and `validate_filenames.py`

- In `DIRECTORY.md` (line 419), the file is listed under `Digital Image Processing` -> `Dithering`:
  ```markdown
    * [Burkes](digital_image_processing/dithering/burkes.py)
  ```
- `scripts/build_directory_md.py` (`good_file_paths()`) walks the entire repo (skipping only `scripts`, dot/underscore dirs, `venv`, and `__init__.py`), so `digital_image_processing/dithering/burkes.py` **is** included in `DIRECTORY.md`.
- `scripts/validate_filenames.py` uses `good_file_paths()` to verify every file is lowercase, has no spaces or hyphens, and lives inside a directory. Thus filename validation still covers `burkes.py` even though `build.yml` skips its tests.

## 4. Local Run on Python 3.12 with `opencv-python-headless`

Because `pyproject.toml` specifies `requires-python = ">=3.15"`, running on Python 3.12 requires `--no-project` with `uv run`:

```text
$ uv run --no-project --python 3.12 --with numpy --with opencv-python-headless --with pytest --with pytest-cov pytest -o addopts="--doctest-modules --showlocals" digital_image_processing/dithering/burkes.py --cov=digital_image_processing.dithering.burkes --cov-report=term-missing -v
collected 3 items

digital_image_processing/dithering/burkes.py::digital_image_processing.dithering.burkes.Burkes.__init__ PASSED [ 33%]
digital_image_processing/dithering/burkes.py::digital_image_processing.dithering.burkes.Burkes.get_greyscale PASSED [ 66%]
digital_image_processing/dithering/burkes.py::digital_image_processing.dithering.burkes.Burkes.process PASSED [100%]

Name                                           Stmts   Miss  Cover   Missing
----------------------------------------------------------------------------
digital_image_processing/dithering/burkes.py      43      7    84%   113-128
----------------------------------------------------------------------------
TOTAL                                             43      7    84%
3 passed in 1.88s
```
(Lines 113–128 are the `if __name__ == "__main__":` script block; `Burkes.__init__`, `get_greyscale`, and `process` are 100% covered.)

## 5. Proposed CI Improvement

Add a lightweight second job in `.github/workflows/build.yml` (e.g., `cv-tests`) pinned to Python 3.12/3.13 with `opencv-python-headless` installed, running `pytest` specifically on `digital_image_processing/` and the other `cv2`-dependent files (`computer_vision/flip_augmentation.py`, `computer_vision/harris_corner.py`, `computer_vision/mosaic_augmentation.py`, `data_compression/peak_signal_to_noise_ratio.py`) until `opencv-python` ships `cp315t` wheels.
