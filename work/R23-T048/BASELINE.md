# Baseline: Prim's Minimum Spanning Tree

Captured from the unchanged `master` version before refactoring.

## Tests and Coverage

Command:

```text
uv run --python 3.15 --with pytest --with pytest-cov python -m pytest graphs/minimum_spanning_tree_prims2.py --cov=graphs.minimum_spanning_tree_prims2 --cov-report=term-missing
```

Result: 5 pytest items passed, including all 24 doctest examples. Coverage was
93%: 126 statements, 9 missed. The misses were lines 92, 95, 159-160, 171-172,
201, 204, and 250.

## Ruff C90

The normal check passed:

```text
uvx ruff check --select C90 graphs/minimum_spanning_tree_prims2.py
All checks passed!
```

To report individual scores, C90 was also run with `lint.mccabe.max-complexity`
set to 0. The highest score was `prims_algo` at 8; `_bubble_down` scored 7,
and `extract_min`, `update_key`, and `_bubble_up` scored 3 each. All remaining
functions scored 1 or 2. Under Ruff's default threshold of 10, there were no
C90 violations.
