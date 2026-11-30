# R23-T033 — How `longest_common_substring` scales

Student: Shivansh Gaur (2601010337)

Reproduce (repo root): `python work/R23-T033/bench.py` and `python -m pytest work/R23-T033 -v`.
Raw output: `bench_output.txt`, `bench_results.json`, plot `time_vs_n.png`, tests `test_run.log`.
`original_lcs.py` is a verbatim copy of the function on `master`, used as the "before".

## 1. Expected complexity (derivation)

Let `n = len(text1)`, `m = len(text2)`. `dp[i][j]` is the length of the longest common
*suffix* of `text1[:i]` and `text2[:j]`:

```
dp[i][j] = dp[i-1][j-1] + 1   if text1[i-1] == text2[j-1]
         = 0                  otherwise
```

- Time: two nested loops visit each of the `n * m` cells once; each does O(1) work
  (compare, add, update the maximum) -> **O(n * m)**.
- Space (original): the table has `(n+1) * (m+1)` cells -> O(n * m).
- Key observation: `dp[i][j]` only reads `dp[i-1][j-1]`, i.e. the previous row. Two
  rows are enough, and if the rows run along the shorter string, space is
  **O(min(n, m))**.

## 2. Timing (`bench.py`, best of 3, `n = m`, doubling sizes, random strings over "abcd")

| n = m | two-row (s) | x vs previous | original (s) | x vs previous |
|---|---|---|---|---|
| 125 | 0.0003 | – | 0.0003 | – |
| 250 | 0.0013 | 3.94 | 0.0014 | 3.95 |
| 500 | 0.0053 | 3.94 | 0.0054 | 3.93 |
| 1000 | 0.0210 | 3.99 | 0.0213 | 3.98 |
| 2000 | 0.0943 | 4.48 | 0.0978 | 4.59 |
| 4000 | 0.4028 | 4.27 | 0.4152 | 4.24 |

Doubling both lengths multiplies the work by 4 (`n*m` grows 4x), and the measured ratio
is 3.9–4.0 for small n and 4.3–4.6 for the largest sizes. That is the O(n*m) prediction.
The slightly higher ratios at 2000+ are not a different complexity class; my guess (not
tested) is cache/memory effects as the rows and strings grow. The log-log plot
(`time_vs_n.png`) has slope ~2 and the fitted `c * n^2` curve lies on the data.

The two-row version is **not meaningfully faster** (about 2-4% faster at best). It was
never meant to be: the number of cell updates is identical. The gain is memory.

## 3. Memory (`tracemalloc`, two 2,000-character strings)

| Version | Peak allocation |
|---|---|
| original (full table) | 32,155,875 bytes = 32.16 MB |
| two-row | 32,024 bytes = 32.02 KB |
| reduction | about 1,000x |

Unbalanced check: 4000 x 100 characters uses only 1,624 bytes, and swapping the
arguments gives the same 1,624 bytes, so space really follows `min(n, m)`.

## 4. The two-row optimisation (in the repo)

- Keep `previous` and `current` rows only, sized `min(n, m) + 1`; swap them after each row.
- The rows run along the shorter string. To stay **bit-for-bit identical** to the old
  code, ties are resolved explicitly: among equally long matches the one that ends
  *earliest in `text1`* wins (what the old row-major scan did implicitly). Without the
  tie-break, swapping the loop order could return a different (still valid) substring
  (the answer is only defined up to ties; e.g. `ab` and `de` both qualify for `abcdef` / `xabded`).

Verification:
- 11 original doctests + 3 new ones pass (14 total).
- `test_equivalence.py`: Hypothesis, 5,000 random pairs, identical output to the original.
- A separate 100,000-pair random fuzz (lengths 0-12, alphabet "abc") also gave 0 mismatches.
