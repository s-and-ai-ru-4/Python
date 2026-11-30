# ruff: noqa: INP001
"""Record every depth_first_search call: depth, node value, returned sum.

Run from the repo root:  python work/R23-T031/trace_calls.py
"""

import sys
from pathlib import Path
from types import FrameType

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from trace_driver import build_tree

from data_structures.binary_tree.binary_tree_node_sum import BinaryTreeNodeSum

calls: list[dict] = []
stack: list[dict] = []


def profiler(frame: FrameType, event: str, arg: object) -> None:
    if frame.f_code.co_name != "depth_first_search":
        return
    if event == "call":
        node = frame.f_locals["node"]
        rec = {
            "n": len(calls) + 1,
            "depth": len(stack),
            "node": None if node is None else node.value,
        }
        calls.append(rec)
        stack.append(rec)
    elif event == "return":
        stack.pop()["ret"] = arg


sys.setprofile(profiler)
total = sum(BinaryTreeNodeSum(build_tree()))
sys.setprofile(None)

print("| # | depth | node.value | returned sum |")
print("|---|-------|------------|--------------|")
for c in calls:
    print(f"| {c['n']} | {c['depth']} | {c['node']} | {c['ret']} |")
max_depth = max(c["depth"] for c in calls)
print(f"\ntotal = {total}, calls = {len(calls)}, max depth = {max_depth}")
