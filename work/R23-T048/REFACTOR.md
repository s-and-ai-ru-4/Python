# Prim's Algorithm Refactor

## Complexity

Scores are Ruff C90 McCabe complexity values. Ruff's default threshold is 10;
the regular C90 check passed both before and after the change. To show exact
scores, the per-function check used `lint.mccabe.max-complexity = 0`.

| Function | Before | After |
| --- | ---: | ---: |
| `prims_algo` | 8 | 4 |
| `MinPriorityQueue._bubble_down` | 7 | 7 |
| Overall worst function | `prims_algo`: 8 | `_bubble_down`: 7 |

## Changes

- Added `_get_child_positions` as the single source of the left/right child
  index formulas. The existing public child-position helpers delegate to it,
  and `_bubble_down` obtains both positions from one call.
- Extracted the identical neighbor-distance comparison and priority-queue
  update from both parts of `prims_algo` into `_relax_neighbours`. The same
  comparison, updates, and traversal order are retained.
- Left all existing doctest examples and expected results unchanged. Added
  examples for the two extracted helpers.

## Tests and Coverage

Before: 24 doctests passed in 5 pytest items; coverage was 93% (126 statements,
9 missed).

After: 33 doctests passed in 7 pytest items; coverage remains 93% (125
statements, 9 missed). Both refactor commits were followed by the target pytest
suite; it passed after each commit.

Commands:

```text
uvx ruff check graphs/minimum_spanning_tree_prims2.py
uv run --python 3.15 --with pytest python -m pytest graphs/minimum_spanning_tree_prims2.py
uv run --python 3.15 --with pytest --with pytest-cov python -m pytest graphs/minimum_spanning_tree_prims2.py --cov=graphs.minimum_spanning_tree_prims2 --cov-report=term-missing
```