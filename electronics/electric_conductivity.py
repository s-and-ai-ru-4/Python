from __future__ import annotations

import doctest


def electric_conductivity(
    current: float,
    voltage: float,
    length: float,
    area: float,
) -> float:
    """Calculate electrical conductivity (in S/m) from current, voltage, length, and area.

    >>> round(electric_conductivity(2.0, 10.0, 5.0, 0.01), 6)
    100.0
    >>> electric_conductivity(0.0, 5.0, 2.0, 1.0)
    0.0
    >>> electric_conductivity(2.0, 0.0, 5.0, 0.01)
    Traceback (most recent call last):
        ...
    ZeroDivisionError: Voltage must be non-zero
    >>> electric_conductivity(2.0, 10.0, -1.0, 0.01)
    Traceback (most recent call last):
        ...
    ValueError: Length and cross-sectional area must be positive
    """
    if length <= 0 or area <= 0:
        raise ValueError("Length and cross-sectional area must be positive")
    if voltage == 0:
        raise ZeroDivisionError("Voltage must be non-zero")
    return (current * length) / (voltage * area)


if __name__ == "__main__":
    doctest.testmod()
