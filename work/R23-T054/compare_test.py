"""Compare ELU with SELU and Leaky ReLU (R23-T054). Run: pytest work/R23-T054/compare_test.py"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from neural_network.activation_functions.exponential_linear_unit import (  # noqa: E402
    exponential_linear_unit,
)
from neural_network.activation_functions.leaky_rectified_linear_unit import (  # noqa: E402
    leaky_rectified_linear_unit,
)
from neural_network.activation_functions.scaled_exponential_linear_unit import (  # noqa: E402
    scaled_exponential_linear_unit,
)

# 12 shared inputs: large negative, negative, zero, positive
X = np.array([-1000.0, -50.0, -10.0, -3.0, -1.0, -0.1, 0.0, 0.1, 1.0, 3.0, 10.0, 50.0])
ALPHA = 1.6732


def test_elu_equals_selu_with_scale_one():
    assert np.allclose(
        exponential_linear_unit(X, ALPHA),
        scaled_exponential_linear_unit(X, alpha=ALPHA, lambda_=1.0),
    )


def test_selu_is_lambda_times_elu_at_documented_constants():
    assert np.allclose(
        scaled_exponential_linear_unit(X, alpha=1.6732, lambda_=1.0507),
        1.0507 * exponential_linear_unit(X, ALPHA),
    )


def test_elu_equals_leaky_relu_for_positive_inputs():
    pos = X[X > 0]
    assert np.array_equal(
        exponential_linear_unit(pos, 0.3), leaky_rectified_linear_unit(pos, 0.3)
    )


def test_elu_differs_from_leaky_relu_for_negative_inputs():
    neg = X[X < 0]
    assert not np.allclose(
        exponential_linear_unit(neg, 0.3), leaky_rectified_linear_unit(neg, 0.3)
    )


def test_edge_values():
    assert exponential_linear_unit(np.array([0.0]), 0.5)[0] == 0.0
    assert exponential_linear_unit(np.array([-1000.0]), 1.0)[0] == -1.0
    # leaky ReLU keeps growing negative, ELU saturates at -alpha
    assert leaky_rectified_linear_unit(np.array([-1000.0]), 0.3)[0] == -300.0
