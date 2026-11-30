"""The two-row version must return exactly what the original full-table one did."""

# ruff: noqa: INP001
from __future__ import annotations

import sys
from pathlib import Path

from hypothesis import given, settings
from hypothesis import strategies as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from original_lcs import longest_common_substring as original

from dynamic_programming.longest_common_substring import longest_common_substring

text = st.text(alphabet="abc", max_size=14)


@settings(max_examples=5000, deadline=None)
@given(a=text, b=text)
def test_same_result_as_original(a: str, b: str) -> None:
    """Identical output, including which substring wins a tie."""
    assert longest_common_substring(a, b) == original(a, b)


@settings(max_examples=2000, deadline=None)
@given(a=text, b=text)
def test_result_is_common_substring(a: str, b: str) -> None:
    result = longest_common_substring(a, b)
    assert result in a
    assert result in b
