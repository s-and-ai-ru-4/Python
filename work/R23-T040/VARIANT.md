# Variant Comparison — `R23-T040` (`persistent_segment_tree_min.py`)

## 1. Why This Is Not a Duplicate

- **`data_structures/binary_tree/segment_tree_other.py`**: Implements a mutable, single-version generic segment tree. Each `update()` mutates nodes in place, overwriting previous states.
- **`data_structures/arrays/sparse_table.py`**: Implements a static Range Minimum Query (RMQ) table in $O(n \log n)$ build time and space; it does not support point updates or historical versions.
- **`data_structures/binary_tree/persistent_segment_tree.py`**: Implements a **persistent** segment tree for **range sums**.
- **`data_structures/binary_tree/persistent_segment_tree_min.py`** (new): Implements a **persistent** segment tree for **range minimums**, preserving every historical version across point updates via path copying.

## 2. How `PersistentSegmentTreeMin` Differs from `PersistentSegmentTree` (Sum)

| Aspect | `PersistentSegmentTree` (Sum) | `PersistentSegmentTreeMin` (Min) |
| --- | --- | --- |
| Combine operation | `left.value + right.value` | `min(left.value, right.value)` |
| Out-of-range handling | Returns additive identity `0` | Avoids sentinel `inf` by only recursing into overlapping child(ren) (`right <= mid` / `left > mid`) |
| Input / bounds validation | None (assumes valid non-empty inputs) | Explicit `ValueError` on empty `arr` or invalid `[left, right]`; `IndexError` on out-of-range `version` or `index` |
| Build time & space | $O(n)$ time, $O(n)$ space | $O(n)$ time, $O(n)$ space |
| Update time & space | $O(\log n)$ time, $O(\log n)$ new nodes | $O(\log n)$ time, $O(\log n)$ new nodes |
| Query time | $O(\log n)$ | $O(\log n)$ |

## 3. Timing Comparison

Measured on Python 3.15.2 (500 random point updates + 500 random range queries across versions):

| Array Size ($n$) | `PersistentSegmentTree` (Sum) | `PersistentSegmentTreeMin` (Min) |
| ---: | ---: | ---: |
| 1,000 | 2.51 ms | 3.25 ms |
| 10,000 | 6.62 ms | 7.33 ms |

Both scale identically at $O(n + q \log n)$, with the min variant slightly higher in constant factor due to explicit bounds checks and `min()` calls.
