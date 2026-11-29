from __future__ import annotations

import doctest


def lucas_series(n: int) -> list[int]:
    """Generate the first n terms of the Lucas sequence (starting at 2, 1).

    >>> lucas_series(0)
    []
    >>> lucas_series(1)
    [2]
    >>> lucas_series(7)
    [2, 1, 3, 4, 7, 11, 18]
    >>> lucas_series(-1)
    Traceback (most recent call last):
        ...
    ValueError: Number of terms must be non-negative
    """
    if n < 0:
        raise ValueError("Number of terms must be non-negative")
    if n == 0:
        return []
    if n == 1:
        return [2]

    series: list[int] = [2, 1]
    while len(series) < n:
        series.append(series[-1] + series[-2])
    return series


if __name__ == "__main__":
    doctest.testmod()
