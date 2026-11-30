"""Hypothesis property tests for strings/edit_distance.py (R23-T034).

``edit_distance`` is a plain exponential recursion, so the strings are kept short
(<= 5 characters over a 3-letter alphabet). A small alphabet makes collisions
(equal characters, shared prefixes) very likely, which is where bugs hide.

Run from the repo root:  python -m pytest work/R23-T034 -v
"""

# ruff: noqa: INP001
from __future__ import annotations

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from strings.edit_distance import edit_distance

EXAMPLES = 1000
small_text = st.text(alphabet="abc", max_size=5)
any_text = st.text(max_size=4)


def levenshtein_reference(a: str, b: str) -> int:
    """Wagner-Fischer dynamic programme, used as an independent oracle."""
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        current = [i]
        for j, cb in enumerate(b, start=1):
            current.append(
                min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (ca != cb))
            )
        previous = current
    return previous[-1]


@settings(max_examples=EXAMPLES, deadline=None)
@given(a=any_text)
def test_identity(a: str) -> None:
    """d(a, a) == 0."""
    assert edit_distance(a, a) == 0


@settings(max_examples=EXAMPLES, deadline=None)
@given(a=small_text, b=small_text)
def test_symmetry(a: str, b: str) -> None:
    """d(a, b) == d(b, a)."""
    assert edit_distance(a, b) == edit_distance(b, a)


@settings(max_examples=EXAMPLES, deadline=None)
@given(
    a=st.text(alphabet="ab", max_size=4),
    b=st.text(alphabet="ab", max_size=4),
    c=st.text(alphabet="ab", max_size=4),
)
def test_triangle_inequality(a: str, b: str, c: str) -> None:
    """d(a, c) <= d(a, b) + d(b, c)."""
    assert edit_distance(a, c) <= edit_distance(a, b) + edit_distance(b, c)


@settings(max_examples=EXAMPLES, deadline=None)
@given(a=small_text, b=small_text)
def test_length_bounds(a: str, b: str) -> None:
    """|len(a) - len(b)| <= d(a, b) <= max(len(a), len(b))."""
    distance = edit_distance(a, b)
    assert abs(len(a) - len(b)) <= distance <= max(len(a), len(b))


@settings(max_examples=EXAMPLES, deadline=None)
@given(a=small_text, b=small_text)
def test_zero_only_for_equal_strings(a: str, b: str) -> None:
    """d(a, b) == 0 exactly when a == b."""
    assert (edit_distance(a, b) == 0) == (a == b)


@settings(max_examples=EXAMPLES, deadline=None)
@given(a=small_text, b=small_text)
def test_matches_reference_implementation(a: str, b: str) -> None:
    """Agrees with an independent Wagner-Fischer implementation."""
    assert edit_distance(a, b) == levenshtein_reference(a, b)


@pytest.mark.parametrize("bad", [None, 1, 1.5, b"abc", ["a"], ("a",)])
def test_non_string_input_raises_type_error(bad: object) -> None:
    with pytest.raises(TypeError):
        edit_distance(bad, "abc")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        edit_distance("abc", bad)  # type: ignore[arg-type]
