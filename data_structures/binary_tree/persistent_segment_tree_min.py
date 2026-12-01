"""Persistent Segment Tree for Range Minimum Queries (RMQ).

Unlike a standard mutable segment tree (``segment_tree_other.py``) or a static
sparse table (``sparse_table.py``), this data structure preserves every
historical version across point updates in O(log n) time and O(log n) extra
space per update using path copying.

Reference: https://en.wikipedia.org/wiki/Persistent_data_structure
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Node:
    """A node in the persistent minimum segment tree."""

    value: int
    left: Node | None = None
    right: Node | None = None


class PersistentSegmentTreeMin:
    """Persistent segment tree supporting versioned range-minimum queries.

    >>> arr = [5, 2, 8, 1, 9]
    >>> pst = PersistentSegmentTreeMin(arr)
    >>> pst.query(0, 0, 4) == min(arr[0:5])
    True
    >>> pst.query(0, 1, 3) == min(arr[1:4])
    True
    >>> v1 = pst.update(0, 3, 7)
    >>> arr_v1 = [5, 2, 8, 7, 9]
    >>> pst.query(v1, 0, 4) == min(arr_v1[0:5])
    True
    >>> pst.query(0, 0, 4) == min(arr[0:5])
    True
    >>> v2 = pst.update(v1, 1, 0)
    >>> arr_v2 = [5, 0, 8, 7, 9]
    >>> pst.query(v2, 0, 4) == min(arr_v2[0:5])
    True
    >>> pst.query(v1, 0, 2) == min(arr_v1[0:3])
    True
    >>> PersistentSegmentTreeMin([])
    Traceback (most recent call last):
        ...
    ValueError: arr must not be empty
    """

    def __init__(self, arr: list[int]) -> None:
        if not arr:
            msg = "arr must not be empty"
            raise ValueError(msg)
        self.n: int = len(arr)
        self.roots: list[Node] = [self._build(arr, 0, self.n - 1)]

    def _build(self, arr: list[int], start: int, end: int) -> Node:
        """Build the initial segment tree for ``arr[start..end]``."""
        if start == end:
            return Node(arr[start])
        mid = (start + end) // 2
        left = self._build(arr, start, mid)
        right = self._build(arr, mid + 1, end)
        return Node(value=min(left.value, right.value), left=left, right=right)

    def update(self, version: int, index: int, value: int) -> int:
        """Create a new version with ``arr[index]`` set to ``value``.

        >>> pst = PersistentSegmentTreeMin([4, 2, 6, 3])
        >>> v1 = pst.update(0, 1, 10)
        >>> pst.query(v1, 0, 3) == min([4, 10, 6, 3])
        True
        >>> pst.query(0, 0, 3) == min([4, 2, 6, 3])
        True
        >>> pst.update(5, 0, 1)
        Traceback (most recent call last):
            ...
        IndexError: version out of range
        >>> pst.update(0, 4, 1)
        Traceback (most recent call last):
            ...
        IndexError: index out of range
        """
        if not 0 <= version < len(self.roots):
            msg = "version out of range"
            raise IndexError(msg)
        if not 0 <= index < self.n:
            msg = "index out of range"
            raise IndexError(msg)
        new_root = self._update(self.roots[version], 0, self.n - 1, index, value)
        self.roots.append(new_root)
        return len(self.roots) - 1

    def _update(self, node: Node, start: int, end: int, index: int, value: int) -> Node:
        """Return a new path-copied node after updating ``index`` to ``value``."""
        if start == end:
            return Node(value)
        mid = (start + end) // 2
        assert node.left is not None
        assert node.right is not None
        if index <= mid:
            left_child = self._update(node.left, start, mid, index, value)
            right_child = node.right
        else:
            left_child = node.left
            right_child = self._update(node.right, mid + 1, end, index, value)
        return Node(
            value=min(left_child.value, right_child.value),
            left=left_child,
            right=right_child,
        )

    def query(self, version: int, left: int, right: int) -> int:
        """Return the minimum value in ``[left, right]`` for ``version``.

        >>> pst = PersistentSegmentTreeMin([7, 3, 5, 2, 8])
        >>> v1 = pst.update(0, 3, 9)
        >>> v2 = pst.update(v1, 0, 1)
        >>> [pst.query(v, 0, 4) for v in (0, v1, v2)]
        [2, 3, 1]
        >>> pst.query(0, 2, 1)
        Traceback (most recent call last):
            ...
        ValueError: invalid query range
        >>> pst.query(3, 0, 1)
        Traceback (most recent call last):
            ...
        IndexError: version out of range
        """
        if not 0 <= version < len(self.roots):
            msg = "version out of range"
            raise IndexError(msg)
        if left < 0 or right >= self.n or left > right:
            msg = "invalid query range"
            raise ValueError(msg)
        return self._query(self.roots[version], 0, self.n - 1, left, right)

    def _query(self, node: Node, start: int, end: int, left: int, right: int) -> int:
        """Return the minimum in ``[left, right]`` within ``[start, end]``."""
        if left <= start and right >= end:
            return node.value
        mid = (start + end) // 2
        assert node.left is not None
        assert node.right is not None
        if right <= mid:
            return self._query(node.left, start, mid, left, right)
        if left > mid:
            return self._query(node.right, mid + 1, end, left, right)
        return min(
            self._query(node.left, start, mid, left, right),
            self._query(node.right, mid + 1, end, left, right),
        )


if __name__ == "__main__":
    import doctest

    doctest.testmod()
