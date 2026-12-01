# Randomized meldable heap

A randomized meldable heap is a min-heap that makes merging its main operation.
Every node is smaller than or equal to its descendants, so the root is always
the smallest value. Inserting a value merges the current heap with a one-node
heap. Popping removes the root and merges its left and right child heaps.

## How merge works

To merge two non-empty heaps:

1. Compare their roots and keep the smaller root as the result root.
2. Flip a fair coin to choose one of that root's child subtrees.
3. Recursively merge the chosen child subtree with the other heap.
4. Keep the other child subtree attached as it was.

If either input heap is empty, return the other one. At every recursive step,
the smaller root stays above the heap it absorbs, so the min-heap property
continues to hold. Randomly choosing a child prevents a consistently bad
insertion order from always extending the same side. This gives logarithmic
expected height and expected operation time; a particular merge can still be
linear in the worst case.

## Worked example

Merge the following heaps. Each parent is no larger than either child:

```text
Heap A             Heap B
  2                  3
 / \                / \
4   7              6   9
```

The root `2` is smaller, so it stays the result root. Suppose the random
choice swaps its children, making `7` the child selected for merging and
leaving `4` attached. Now merge the heap rooted at `7` with the heap rooted at
`3`. Since `3` is smaller, it stays above `7`; the coin flip selects its left
child (`6`) for the next merge. Since `6` is smaller than `7`, it stays above
`7`. One valid resulting heap is:

```text
        2
       / \
      3   4
     / \
    6   9
   /
  7
```

The random choices can produce a different shape on another run, but each
parent-child ordering still respects the min-heap rule. Repeatedly popping the
root therefore returns the values in ascending order.

## Experiment: 1,000 values

I used Python's `random.Random(2026)` to generate 1,000 reproducible integers
between 0 and 9,999, inserted each value into a `RandomizedHeap`, then popped
all 1,000 values. The result exactly matched `sorted(values)`. The experiment
is reproducible with:

```bash
uv run python work/R23-T060/experiment.py
```

The seeded 1,000-value check is also a module doctest in
`data_structures/heap/randomized_heap.py`.

## Classmate re-derivation

**Status: awaiting classmate feedback.** Ask a classmate to derive the result
of `RandomizedHeap([2, 3, 1, 5, 1, 7]).to_sorted_list()` from the heap-order
rule and explain why its output is `[1, 1, 2, 3, 5, 7]`. Add their feedback
here once they have tried the explainer; do not infer or invent their response.
