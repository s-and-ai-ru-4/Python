# https://en.wikipedia.org/wiki/Continuous_knapsack_problem
# https://www.guru99.com/fractional-knapsack-problem-greedy.html
# https://medium.com/walkinthecode/greedy-algorithm-fractional-knapsack-problem-9aba1daecc93

from __future__ import annotations


def fractional_knapsack(
    value: list[int], weight: list[int], capacity: int
) -> tuple[float, list[float]]:
    """
    >>> value = [1, 3, 5, 7, 9]
    >>> weight = [0.9, 0.7, 0.5, 0.3, 0.1]
    >>> fractional_knapsack(value, weight, 5)
    (25, [1, 1, 1, 1, 1])
    >>> fractional_knapsack(value, weight, 15)
    (25, [1, 1, 1, 1, 1])
    >>> fractional_knapsack(value, weight, 25)
    (25, [1, 1, 1, 1, 1])
    >>> fractional_knapsack(value, weight, 26)
    (25, [1, 1, 1, 1, 1])
    >>> fractional_knapsack(value, weight, -1)
    (0.0, [0, 0, 0, 0, 0.0])
    >>> fractional_knapsack([1, 3, 5, 7], weight, 30)
    (16, [1, 1, 1, 1])
    >>> fractional_knapsack(value, [0.9, 0.7, 0.5, 0.3, 0.1], 30)
    (25, [1, 1, 1, 1, 1])
    >>> fractional_knapsack([], [], 30)
    (0, [])

    A negative capacity is treated like zero capacity (nothing fits), matching
    ``fractional_knapsack.frac_knapsack`` which returns 0:

    >>> fractional_knapsack([10, 40, 30, 50], [5, 4, 6, 3], -8)
    (0.0, [0, 0, 0, 0.0])
    >>> fractional_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 0)
    (0.0, [0, 0, 0, 0.0])

    Capacity larger than the total weight takes every item completely:

    >>> fractional_knapsack([10, 40, 30, 50], [5, 4, 6, 3], 800)
    (130, [1, 1, 1, 1])

    Shared edge cases with ``frac_knapsack`` (single item, partial and full):

    >>> fractional_knapsack([5], [10], 5)
    (2.5, [0.5])
    >>> fractional_knapsack([5], [10], 10)
    (5, [1])
    >>> fractional_knapsack([60, 100, 120], [10, 20, 30], 50)
    (240.0, [1, 1, 0.6666666666666666])
    """
    capacity = max(capacity, 0)
    index = list(range(len(value)))
    ratio = [v / w for v, w in zip(value, weight)]
    index.sort(key=lambda i: ratio[i], reverse=True)

    max_value: float = 0
    fractions: list[float] = [0] * len(value)
    for i in index:
        if weight[i] <= capacity:
            fractions[i] = 1
            max_value += value[i]
            capacity -= weight[i]
        else:
            fractions[i] = capacity / weight[i]
            max_value += value[i] * capacity / weight[i]
            break

    return max_value, fractions


if __name__ == "__main__":
    import doctest

    doctest.testmod()
