from __future__ import annotations

import doctest


def accuracy(
    y_true: list[int] | tuple[int, ...],
    y_pred: list[int] | tuple[int, ...],
) -> float:
    """Return classification accuracy as a float between 0.0 and 1.0.

    >>> accuracy([1, 0, 1, 1], [1, 0, 0, 1])
    0.75
    >>> accuracy([0, 1], [0, 1])
    1.0
    >>> accuracy([], [])
    Traceback (most recent call last):
        ...
    ValueError: Predictions cannot be empty
    >>> accuracy([1, 0], [1])
    Traceback (most recent call last):
        ...
    ValueError: y_true and y_pred must have the same length
    """
    if not y_true or not y_pred:
        raise ValueError("Predictions cannot be empty")
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have the same length")

    correct = sum(1 for actual, pred in zip(y_true, y_pred) if actual == pred)
    return correct / len(y_true)


if __name__ == "__main__":
    doctest.testmod()
