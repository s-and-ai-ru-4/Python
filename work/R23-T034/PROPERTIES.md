# R23-T034 — Property tests for `strings/edit_distance.py`

Student: Shivansh Gaur (2601010337)

Run from the repo root (needs `hypothesis`, `pytest`):

```
python -m pytest work/R23-T034 -v --hypothesis-show-statistics
```

Result: **12 passed** (see `test_run.log`). Every property below ran
**1,000 generated examples** (`max_examples=1000`, 0 failing, 0 invalid).

## Properties

`edit_distance(a, b)` is the Levenshtein distance (insert, delete, substitute,
each cost 1). A distance function that is correct must be a *metric*:

| Property | Test | Why it must hold |
|---|---|---|
| **Identity** `d(a, a) = 0` | `test_identity` | Equal strings need no edits. Uses arbitrary Unicode (`st.text`), not just ASCII. |
| **Symmetry** `d(a, b) = d(b, a)` | `test_symmetry` | An insertion turning `a` into `b` is a deletion turning `b` into `a`; substitution is its own inverse. |
| **Triangle inequality** `d(a, c) <= d(a, b) + d(b, c)` | `test_triangle_inequality` | Going `a -> b -> c` is one valid edit script from `a` to `c`, so the cheapest one cannot be longer. |
| **Length bounds** `abs(len(a) - len(b)) <= d(a, b) <= max(len(a), len(b))` | `test_length_bounds` | Lower bound: every edit changes the length by at most 1. Upper bound: substitute the overlap and insert/delete the rest. |
| **Zero only if equal** `d(a, b) = 0  iff  a = b` | `test_zero_only_for_equal_strings` | Together with the above this makes it a true metric. |
| **Reference oracle** | `test_matches_reference_implementation` | Compared against an independent iterative Wagner–Fischer DP. |
| **Type validation** | `test_non_string_input_raises_type_error` | `None`, `int`, `float`, `bytes`, `list`, `tuple` in either argument raise `TypeError`. |

## Did Hypothesis find a bug?

No failing input was found in the real implementation, so no minimal
counter-example exists to report. Findings and limitations instead:

1. **The code is correct for the metric properties and matches the oracle** on
   thousands of random short strings.
2. **Metric properties alone are weak.** To check the tests can fail, I
   temporarily mutated the code (`delta = 0`: substitutions become free).
   Only `test_zero_only_for_equal_strings` and
   `test_matches_reference_implementation` caught it; identity, symmetry,
   triangle and length-bound tests all still passed (a "free substitution"
   distance is still a metric). Lesson: always add an oracle / zero-iff-equal
   property beside the generic metric laws. The mutation was reverted.
3. **Performance limitation (documented, not fixed).** The implementation is a
   plain triple recursion with no memoisation, so it is exponential in
   `len(a) + len(b)`. The tests therefore use strings of at most 5 characters
   (4 for the triangle test, three calls per example) over a tiny alphabet,
   which keeps each test around 0.2 s. The tests would not finish on 30+
   character strings. A memoised or DP rewrite is out of scope for this task.
4. A tiny alphabet (`abc`) is deliberate: random Unicode almost never produces
   matching characters, so substitution/match branches would barely be tested.

## Code change in the repo (`strings/edit_distance.py`)

- `TypeError` with a clear message if either argument is not a `str`.
- 7 new doctests: both empty, identical strings, symmetry (`kitten`/`sitting`
  both ways, empty vs non-empty), and two `TypeError` cases.
- Existing 8 doctests unchanged and passing: `python -m doctest -v` reports 15 passed.
