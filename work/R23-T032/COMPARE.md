# R23-T032 — `fractional_knapsack_2.py` vs `fractional_knapsack.py`

Student: Shivansh Gaur (2601010337)

Files compared (found with `ls greedy_methods/` and `grep -rn "knapsack" --include=*.py`;
`knapsack/` is the 0/1 knapsack and is a different problem):

| | A: `greedy_methods/fractional_knapsack.py` | B: `greedy_methods/fractional_knapsack_2.py` |
|---|---|---|
| Function | `frac_knapsack(vl, wt, w, n)` | `fractional_knapsack(value, weight, capacity)` |

Reproduce: `python -m pytest work/R23-T032 -v` and `python work/R23-T032/compare_test.py`.

## API differences

| Aspect | A `frac_knapsack` | B `fractional_knapsack` |
|---|---|---|
| Parameters | `vl, wt, w, n` — untyped, cryptic names; `n` must be passed and must equal `len(vl)` or results go wrong | `value, weight, capacity` — typed (`list[int]`, `list[int]`, `int`), no redundant `n` |
| Return | only the best value (`float`/`int`) | `(best_value, fractions)`: which fraction of each item is taken |
| Style | one-expression nested ternary, `bisect` over prefix sums | explicit loop over items sorted by value/weight |
| Mismatched list lengths | `n` decides what gets used (see doctests that pass `n=4` with 3 weights) | `zip` truncates silently |
| Zero weight item | `ZeroDivisionError` | `ZeroDivisionError` |
| Non-numeric input | `TypeError` (tested in doctest) | `TypeError` |
| Complexity | O(n log n) (sort) | O(n log n) (sort) |

## Results on shared inputs

Ten shared inputs (including zero capacity, negative capacity, capacity larger than
total weight, empty lists, float weights): **A and B agree on all 10** after the fix to B
described below (`test_implementations_agree`, 10/10 pass). B's `fractions` also pass a
sanity check: every fraction is in [0, 1] and the used weight never exceeds the capacity.
A randomised run of 300 inputs agrees too, on inputs where the best-ratio item fits.

### Disagreements found

| Input (value, weight, capacity) | A | B (before fix) | B (after fix) | Correct? |
|---|---|---|---|---|
| `[10,40,30,50]`, `[5,4,6,3]`, **-8** | 0 | **-133.33** | 0.0 | A and fixed B. B returned a negative value: a negative capacity "removed" items. |
| `[5]`, `[10]`, 5 | **0** | 2.5 | 2.5 | **B.** A should be 2.5 (half of the item fits). |
| `[10,40,30,50]`, `[5,4,6,3]`, 2 | **0** | 33.33 | 33.33 | **B** (3 value units per weight unit for the best item, 2 units of capacity -> 33.33). |
| `[60,100]`, `[10,20]`, 5 | **0** | 30.0 | 30.0 | **B.** |

Two different bugs:

1. **Bug in B (fixed in this PR):** negative capacity produced a negative total value
   and a negative fraction (`(-90.0, [0, 0, 0, 0, -10.0])` in the old doctest, which
   encoded the bug). Fix: `capacity = max(capacity, 0)`. One existing doctest
   expected the buggy output; I changed its expected value to `(0.0, [0, 0, 0, 0, 0.0])`
   and added regression doctests. The other 9 original doctests are untouched.
2. **Bug in A (not fixed; the task only authorises changes to B):** when the item with
   the best ratio does not fit entirely, `bisect` returns `k == 0` and the ternary
   returns `0`, ignoring that a *fraction* fits. A fractional knapsack should never be
   0 when capacity is positive and items exist. Worth a separate issue/PR. It is
   pinned by `test_known_disagreement_frac_knapsack_is_wrong`.

## Speed

`python work/R23-T032/compare_test.py` (Apple Silicon, Python 3.15.2, mean of
20,000 runs; 200 for n=1000), microseconds per call:

| Input | A `frac_knapsack` | B `fractional_knapsack` |
|---|---|---|
| classic 60/100/120 | 0.52 | 0.49 |
| capacity 10 | 0.60 | 0.54 |
| capacity 8 | 0.60 | 0.53 |
| zero capacity | 0.53 | 0.49 |
| capacity > total weight | 0.56 | 0.54 |
| negative capacity | 0.52 | 0.49 |
| single item exactly fits | 0.37 | 0.33 |
| equal ratios | 0.46 | 0.42 |
| float weights | 0.67 | 0.61 |
| random n = 1000 | 90.85 | 78.32 |

B is about 5–14% faster even though it also builds the fractions list. The
difference is small, because both are dominated by the sort. Speed is not a reason to
choose either.

## Recommendation for a beginner

**Use B (`fractional_knapsack_2.py`).**
- It is correct on the partial-fit cases where A returns 0.
- Readable greedy loop: sort by value/weight, take whole items, then a fraction of the last.
- Typed signature, no redundant `n`, and it returns *which* fractions were chosen, which
  is what you need to see the algorithm working.

A's `bisect` + prefix-sum version is a neat trick for people who already understand the
greedy argument, but the one-line nested ternary hides the logic where the bug lives.

## Code change in the repo (`greedy_methods/fractional_knapsack_2.py`)

- `capacity = max(capacity, 0)` (fixes the disagreement on negative capacity).
- Changed 1 doctest (negative capacity expected value) and added 6 doctests: negative and
  zero capacity, capacity > total weight, single item (partial and full) and the classic
  60/100/120 example, each shared with A.
- `python -m doctest -v` -> 16 passed (10 original, one of them with corrected output).
