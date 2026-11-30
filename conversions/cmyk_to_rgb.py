"""
Convert a CMYK colour (percentages of ink) back to RGB (0..255 per channel).

This is the inverse of ``rgb_to_cmyk`` in ``conversions/rgb_cmyk_conversion.py``.

Formula, with every CMYK value first scaled from 0..100 to 0..1:

    R = 255 * (1 - C) * (1 - K)
    G = 255 * (1 - M) * (1 - K)
    B = 255 * (1 - Y) * (1 - K)

https://en.wikipedia.org/wiki/CMYK_color_model#Conversion

Like ``rgb_to_cmyk`` this is a simple linear conversion; real print work needs
colour profiles. Because ``rgb_to_cmyk`` rounds to whole percentages, a round
trip RGB -> CMYK -> RGB is only approximately equal to the original colour.
"""


def cmyk_to_rgb(
    c_input: int, m_input: int, y_input: int, k_input: int
) -> tuple[int, int, int]:
    """
    Convert CMYK percentages (0..100) to an RGB tuple (0..255).

    >>> cmyk_to_rgb(0, 0, 0, 0)  # white
    (255, 255, 255)

    >>> cmyk_to_rgb(0, 0, 0, 100)  # black
    (0, 0, 0)

    >>> cmyk_to_rgb(0, 0, 0, 50)  # gray
    (128, 128, 128)

    >>> cmyk_to_rgb(0, 100, 100, 0)  # red
    (255, 0, 0)

    >>> cmyk_to_rgb(100, 0, 100, 0)  # green
    (0, 255, 0)

    >>> cmyk_to_rgb(100, 100, 0, 0)  # blue
    (0, 0, 255)

    Round trip RGB -> CMYK -> RGB stays within +-1 per channel for these colours
    (some colours can drift by 2, because CMYK is rounded to whole percents):

    >>> from conversions.rgb_cmyk_conversion import rgb_to_cmyk
    >>> colours = [(255, 255, 255), (128, 128, 128), (0, 0, 0), (255, 0, 0),
    ...            (0, 255, 0), (0, 0, 255), (255, 102, 51), (51, 153, 204)]
    >>> all(
    ...     abs(before - after) <= 1
    ...     for rgb in colours
    ...     for before, after in zip(rgb, cmyk_to_rgb(*rgb_to_cmyk(*rgb)))
    ... )
    True

    Invalid input:

    >>> cmyk_to_rgb(0, 0, "a", 0)
    Traceback (most recent call last):
        ...
    ValueError: Expected int, found str

    >>> cmyk_to_rgb(0, 0, 0, 101)
    Traceback (most recent call last):
        ...
    ValueError: Expected int of the range 0..100

    >>> cmyk_to_rgb(True, 0, 0, 0)
    Traceback (most recent call last):
        ...
    ValueError: Expected int, found bool

    >>> cmyk_to_rgb(-1, 0, 0, 0)
    Traceback (most recent call last):
        ...
    ValueError: Expected int of the range 0..100
    """
    values = (c_input, m_input, y_input, k_input)

    # bool is a subclass of int, so reject it explicitly
    for value in values:
        if not isinstance(value, int) or isinstance(value, bool):
            msg = f"Expected int, found {type(value).__name__}"
            raise ValueError(msg)

    if not all(0 <= v <= 100 for v in values):
        raise ValueError("Expected int of the range 0..100")

    # changing range from 0..100 to 0..1
    c, m, y, k = (v / 100 for v in values)

    r = round(255 * (1 - c) * (1 - k))
    g = round(255 * (1 - m) * (1 - k))
    b = round(255 * (1 - y) * (1 - k))

    return r, g, b


if __name__ == "__main__":
    from doctest import testmod

    testmod()
