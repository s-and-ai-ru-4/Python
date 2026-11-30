# ruff: noqa: INP001
"""Driver for tracing BinaryTreeNodeSum on the class-docstring tree.

Run under the debugger:  python -m pdb work/R23-T031/trace_driver.py
or non-interactively with a command file (see pdb_commands.txt).
"""

from data_structures.binary_tree.binary_tree_node_sum import BinaryTreeNodeSum, Node


def build_tree() -> Node:
    #        10
    #       /  \
    #      5   -3
    #     /    / \
    #    12   8   0
    root = Node(10)
    root.left = Node(5)
    root.right = Node(-3)
    root.left.left = Node(12)
    root.right.left = Node(8)
    root.right.right = Node(0)
    return root


if __name__ == "__main__":
    total = sum(BinaryTreeNodeSum(build_tree()))
    print("total =", total)
