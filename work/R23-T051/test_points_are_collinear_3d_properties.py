"""Property-based tests for maths/points_are_collinear_3d.py (R23-T051)."""

import sys
from pathlib import Path

from hypothesis import given
from hypothesis import strategies as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from maths.points_are_collinear_3d import are_collinear  # noqa: E402

# Integers keep every product exact, so "collinear" is decided without rounding noise.
coord = st.integers(-1000, 1000)
point = st.tuples(coord, coord, coord)
scale = st.integers(-1000, 1000)


@given(a=point, v=point, t=scale, s=scale)
def test_points_on_one_line_are_collinear(a, v, t, s):
    """B = A + t*v and C = A + s*v always lie on one line."""
    b = tuple(a[i] + t * v[i] for i in range(3))
    c = tuple(a[i] + s * v[i] for i in range(3))
    assert are_collinear(a, b, c)


@given(a=point, b=point, c=point)
def test_order_of_points_does_not_matter(a, b, c):
    """Collinearity is a property of the set of points, not of their order."""
    assert are_collinear(a, b, c) == are_collinear(b, c, a) == are_collinear(c, a, b)


@given(a=point, v=point, t=scale, s=scale, w=point)
def test_perturbed_point_is_not_collinear(a, v, t, s, w):
    """Move C off the line along a direction w not parallel to v: never collinear."""
    ab = tuple(t * x for x in v)
    # cross(v, w) == 0 means w is parallel to v, so the perturbation stays on the line
    cross = (
        v[1] * w[2] - v[2] * w[1],
        v[2] * w[0] - v[0] * w[2],
        v[0] * w[1] - v[1] * w[0],
    )
    if cross == (0, 0, 0) or ab == (0, 0, 0):
        return
    b = tuple(a[i] + ab[i] for i in range(3))
    c = tuple(a[i] + s * v[i] + w[i] for i in range(3))
    # AB = t*v, AC = s*v + w  =>  AB x AC = t * (v x w), nonzero when t != 0
    assert not are_collinear(a, b, c)


@given(a=point, v=point, t=scale)
def test_duplicate_point_is_always_collinear(a, v, t):
    """If two of the three points coincide, any third point is collinear with them."""
    c = tuple(a[i] + t * v[i] for i in range(3))
    assert are_collinear(a, a, c)
