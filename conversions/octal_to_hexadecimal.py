from __future__ import annotations

import doctest


def octal_to_hexadecimal(octal_value: str | int) -> str:
    """Convert an octal number (string or integer) to a hexadecimal string.

    >>> octal_to_hexadecimal("10")
    '0x8'
    >>> octal_to_hexadecimal("777")
    '0x1ff'
    >>> octal_to_hexadecimal("0o17")
    '0xf'
    >>> octal_to_hexadecimal("-0o10")
    '-0x8'
    >>> octal_to_hexadecimal(64)
    '0x40'
    >>> octal_to_hexadecimal("")
    Traceback (most recent call last):
        ...
    ValueError: Octal input cannot be empty
    >>> octal_to_hexadecimal("89")
    Traceback (most recent call last):
        ...
    ValueError: Invalid octal digit in '89'
    """
    if isinstance(octal_value, int):
        if isinstance(octal_value, bool):
            raise TypeError("Boolean is not a valid octal value")
        return hex(octal_value)

    cleaned = octal_value.strip()
    if not cleaned:
        raise ValueError("Octal input cannot be empty")

    negative = False
    if cleaned[0] in "+-":
        negative = cleaned[0] == "-"
        cleaned = cleaned[1:].strip()

    if cleaned.lower().startswith("0o"):
        cleaned = cleaned[2:]

    if not cleaned or not all(ch in "01234567" for ch in cleaned):
        raise ValueError(f"Invalid octal digit in '{octal_value}'")

    decimal_value = int(cleaned, 8)
    signed_value = -decimal_value if negative else decimal_value
    return hex(signed_value)


if __name__ == "__main__":
    doctest.testmod()
