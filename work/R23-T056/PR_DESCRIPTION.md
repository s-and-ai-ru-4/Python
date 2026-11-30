### Describe your change

* [x] Add or change doctests?

Added explicit doctest examples to `test_abs_val()` that cover the values and
helper calls in its assertions. Kept `test_abs_val()` for pytest's normal test
collection, and removed its uncollected `__main__` demo so pytest coverage for
`maths/abs.py` reaches 100%.

The verbose pytest run collected these doctests and the separate pytest test:

```text
maths/abs.py::maths.abs.abs_max PASSED
maths/abs.py::maths.abs.abs_max_sort PASSED
maths/abs.py::maths.abs.abs_min PASSED
maths/abs.py::maths.abs.abs_val PASSED
maths/abs.py::maths.abs.test_abs_val PASSED
maths/abs.py::test_abs_val PASSED
```

Coverage for `maths/abs.py` is 100% (30 statements, 0 missed). The full
CI-style suite reported 3,979 passed and 2 failures in unrelated files:
`machine_learning/linear_discriminant_analysis.py` (float doctest precision)
and `web_programming/instagram_crawler.py` (live-page parsing `IndexError`).

### Checklist

* [x] I have read [CONTRIBUTING.md](https://github.com/TheAlgorithms/Python/blob/master/CONTRIBUTING.md).
* [x] This pull request is my own work.
* [x] I know that pull requests will not be merged if automated tests fail.
* [x] The algorithm code change is limited to one algorithm file; the required task evidence is in `work/R23-T056/`.
* [x] All filenames are lowercase with no spaces or dashes.
* [x] Function parameters and return values are annotated.
* [x] The changed function has passing doctests.

Task PR target: the S&AI Projects fork. Request instructor review after
opening the PR.
