"""
Implements the Exponential Linear Unit or ELU function.

The function takes a vector of K real numbers and a real number alpha as
input and then applies the ELU function to each element of the vector.

Script inspired from its corresponding Wikipedia article
https://en.wikipedia.org/wiki/Rectifier_(neural_networks)
"""

import numpy as np


def exponential_linear_unit(vector: np.ndarray, alpha: float) -> np.ndarray:
    """
         Implements the ELU activation function.
         Parameters:
             vector: the array containing input of elu activation
             alpha: hyper-parameter
         return:
         elu (np.array): The input numpy array after applying elu.

         Mathematically, f(x) = x, x>0 else (alpha * (e^x -1)), x<=0, alpha >=0

    Examples:
    >>> exponential_linear_unit(vector=np.array([2.3,0.6,-2,-3.8]), alpha=0.3)
    array([ 2.3       ,  0.6       , -0.25939942, -0.29328877])

    >>> exponential_linear_unit(vector=np.array([-9.2,-0.3,0.45,-4.56]), alpha=0.067)
    array([-0.06699323, -0.01736518,  0.45      , -0.06629904])

    Edge values: f(0) = 0, and for a very negative input f(x) tends to -alpha.

    >>> exponential_linear_unit(vector=np.array([0.0]), alpha=0.5)
    array([0.])
    >>> exponential_linear_unit(vector=np.array([-1000.0]), alpha=1.0)
    array([-1.])
    >>> exponential_linear_unit(vector=np.array([-1000.0]), alpha=1.6732)
    array([-1.6732])

    With alpha = 0 the function becomes ReLU (negative inputs give -0.0, i.e. zero).

    >>> exponential_linear_unit(vector=np.array([-2.0, 0.0, 3.0]), alpha=0.0)
    array([-0.,  0.,  3.])

    Agreement with the scaled form (SELU) at the documented constants
    alpha = 1.6732, lambda = 1.0507: SELU(x) = lambda * ELU(x, alpha).

    >>> from neural_network.activation_functions.scaled_exponential_linear_unit import (
    ...     scaled_exponential_linear_unit,
    ... )
    >>> x = np.array([-1000.0, -10.0, -1.0, 0.0, 1.0, 2.5])
    >>> bool(np.allclose(
    ...     scaled_exponential_linear_unit(x, alpha=1.6732, lambda_=1.0507),
    ...     1.0507 * exponential_linear_unit(x, alpha=1.6732),
    ... ))
    True

    With lambda = 1 (scale 1) the two functions are identical.

    >>> bool(np.array_equal(
    ...     scaled_exponential_linear_unit(x, alpha=1.6732, lambda_=1.0),
    ...     exponential_linear_unit(x, alpha=1.6732),
    ... ))
    True

    For positive inputs ELU is the identity, exactly like Leaky ReLU.

    >>> from neural_network.activation_functions.leaky_rectified_linear_unit import (
    ...     leaky_rectified_linear_unit,
    ... )
    >>> pos = np.array([0.1, 1.0, 7.5])
    >>> bool(np.array_equal(
    ...     exponential_linear_unit(pos, alpha=0.3),
    ...     leaky_rectified_linear_unit(pos, alpha=0.3),
    ... ))
    True
    """
    return np.where(vector > 0, vector, (alpha * (np.exp(vector) - 1)))


if __name__ == "__main__":
    import doctest

    doctest.testmod()
