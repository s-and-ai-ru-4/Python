# R23-T031 — Trace of `binary_tree_node_sum.py`

Student: Shivansh Gaur (2601010337)

## Input

The tree from the `BinaryTreeNodeSum` class docstring (6 nodes, expected sum 32):

```
        10
       /  \
      5   -3
     /    / \
    12   8   0
```

`work/R23-T031/trace_driver.py` builds it. I ran it under the debugger with a
breakpoint on the first line of `depth_first_search` (`if node is None:`):

```
PYTHONPATH=. python -m pdb work/R23-T031/trace_driver.py < work/R23-T031/pdb_commands.txt
```

The raw debugger output is in `pdb_session.log`. The return values and depth
come from `trace_calls.py` (a `sys.setprofile` hook that records every call and
its return value; the same order as the pdb log).

## Call-by-call trace (every `depth_first_search` call)

| # | depth | `node.value` | local sums gathered | returned sum |
|---|-------|--------------|---------------------|--------------|
| 1 | 0 | 10 | 10 + (left=17) + (right=5) | **32** |
| 2 | 1 | 5 | 5 + (left=12) + (right=0) | 17 |
| 3 | 2 | 12 | 12 + 0 + 0 | 12 |
| 4 | 3 | None (left of 12) | base case | 0 |
| 5 | 3 | None (right of 12) | base case | 0 |
| 6 | 2 | None (right of 5) | base case | 0 |
| 7 | 1 | -3 | -3 + (left=8) + (right=0) | 5 |
| 8 | 2 | 8 | 8 + 0 + 0 | 8 |
| 9 | 3 | None (left of 8) | base case | 0 |
| 10 | 3 | None (right of 8) | base case | 0 |
| 11 | 2 | 0 | 0 + 0 + 0 | 0 |
| 12 | 3 | None (left of 0) | base case | 0 |
| 13 | 3 | None (right of 0) | base case | 0 |

Result: `total = 32`, 13 calls, maximum recursion depth 3 (4 frames live at once
inside `depth_first_search`, plus the `__iter__` generator frame).

## Call stack at the deepest point (call #4)

```
sum()                          <- builtin consuming the iterator
 __iter__                      <- generator, runs once
  depth_first_search(10)       depth 0
   depth_first_search(5)       depth 1
    depth_first_search(12)     depth 2
     depth_first_search(None)  depth 3   <- returns 0 immediately
```

## Observation turned into a doctest

The trace shows that `None` is a valid argument that returns 0 straight away
(calls #4–#6, #9–#10, #12–#13). That is the base case the whole recursion
relies on, so I pinned it with a doctest, together with a single node and a
tree of negative values:

```python
>>> BinaryTreeNodeSum(Node(0)).depth_first_search(None)
0
>>> sum(BinaryTreeNodeSum(Node(7)))
7
>>> sum(BinaryTreeNodeSum(root))   # root = -1, left = -2, right = -3
-6
```

## What surprised me

1. **Half of the calls are wasted on `None`.** 6 real nodes cause 13 calls
   (2n + 1): 7 of those calls only hit the `node is None` base case. The
   algorithm is still O(n), but the constant factor is about 2.
2. **`sum(BinaryTreeNodeSum(tree))` is not summing anything over the tree.**
   `__iter__` yields exactly one value (the already-computed total), so the
   builtin `sum()` just adds that single number to 0. The recursion lives
   entirely in `depth_first_search`; the iterator wrapper is cosmetic.
3. The `0`-valued node (call #11) looks like "nothing" in the trace but is a
   real node: its two children still cost two extra calls.

## Checks

- Existing 11 doctests: pass (unchanged).
- New doctests: 8 more examples (19 total in the file). `python -m doctest -v` → 19 passed.
- `ruff check`, `ruff format --check`, `mypy`: clean for the file.
- Note: `pdb_session.log` contains one harmless `NameError: name 'end' is not defined`.
  pdb read the `end` line of the `commands` block as a normal command because the
  script is piped through stdin; the breakpoint commands still executed.
