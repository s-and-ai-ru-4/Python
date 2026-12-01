import re

"""
general info:
https://en.wikipedia.org/wiki/Naming_convention_(programming)#Python_and_Ruby

pascal case [ an upper Camel Case ]: https://en.wikipedia.org/wiki/Camel_case

camel case: https://en.wikipedia.org/wiki/Camel_case

kebab case [ can be found in general info ]:
https://en.wikipedia.org/wiki/Naming_convention_(programming)#Python_and_Ruby

snake case: https://en.wikipedia.org/wiki/Snake_case
"""


# assistant functions
def split_input(str_: str) -> list[list[str]]:
    """
    Split a string into words separated by punctuation.

    The input must be a string. Unicode letters and digits are preserved;
    punctuation and underscores act as separators. Empty input produces one
    empty word group.

    Raises:
        TypeError: If `str_` is not a string.

    >>> split_input("one two 31235three4four")
    [['one', 'two', '31235three4four']]
    >>> split_input("")
    [[]]
    >>> split_input("__")
    [[], [], []]
    >>> split_input("café 東京")
    [['café', '東京']]
    >>> split_input(None)
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    if not isinstance(str_, str):
        raise TypeError("input must be a string")
    return [char.split() for char in re.split(r"[^\w\s]|_", str_)]


def to_simple_case(str_: str) -> str:
    """
    Convert a string to Pascal-style words without separators.

    The input must be a string. Empty or separator-only input returns an empty
    string; Unicode letters are preserved.

    Raises:
        TypeError: If `str_` is not a string.

    >>> to_simple_case("one two 31235three4four")
    'OneTwo31235three4four'
    >>> to_simple_case("This should be combined")
    'ThisShouldBeCombined'
    >>> to_simple_case("The first letters are capitalized, then string is merged")
    'TheFirstLettersAreCapitalizedThenStringIsMerged'
    >>> to_simple_case("special characters :, ', %, ^, $, are ignored")
    'SpecialCharactersAreIgnored'
    >>> to_simple_case("")
    ''
    >>> to_simple_case("__--")
    ''
    >>> to_simple_case("café 東京")
    'Café東京'
    >>> to_simple_case(None)
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    string_split = split_input(str_)
    return "".join(
        ["".join([char.capitalize() for char in sub_str]) for sub_str in string_split]
    )


def to_complex_case(text: str, upper: bool, separator: str) -> str:
    """
    Returns the string concatenated with the delimiter we provide.

    Parameters:
    @text: The string on which we want to perform operation
    @upper: Boolean value to determine whether we want capitalized result or not
    @separator: The delimiter with which we want to concatenate words

    The input text must be a string. Empty or separator-only input returns an
    empty string; Unicode letters are preserved.

    Raises:
        TypeError: If `text` is not a string.

    Examples:
    >>> to_complex_case("one two 31235three4four", True, "_")
    'ONE_TWO_31235THREE4FOUR'
    >>> to_complex_case("one two 31235three4four", False, "-")
    'one-two-31235three4four'
    >>> to_complex_case("", True, "_")
    ''
    >>> to_complex_case("__--", True, "_")
    ''
    >>> to_complex_case("café 東京", True, "_")
    'CAFÉ_東京'
    >>> to_complex_case(None, True, "_")
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    try:
        string_split = split_input(text)
        if upper:
            res_str = "".join(
                [
                    separator.join([char.upper() for char in sub_str])
                    for sub_str in string_split
                ]
            )
        else:
            res_str = "".join(
                [
                    separator.join([char.lower() for char in sub_str])
                    for sub_str in string_split
                ]
            )
        return res_str
    except IndexError:
        return "not valid string"


# main content
def to_pascal_case(text: str) -> str:
    """
    Convert a string to PascalCase.

    The input must be a string. Empty or separator-only input returns an empty
    string; Unicode letters are preserved.

    Raises:
        TypeError: If `text` is not a string.

    >>> to_pascal_case("one two 31235three4four")
    'OneTwo31235three4four'
    >>> to_pascal_case("")
    ''
    >>> to_pascal_case("__--")
    ''
    >>> to_pascal_case("café 東京")
    'Café東京'
    >>> to_pascal_case(None)
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    return to_simple_case(text)


def to_camel_case(text: str) -> str:
    """
    Convert a string to camelCase.

    The input must be a string. Empty or separator-only input returns an empty
    string; Unicode letters are preserved.

    Raises:
        TypeError: If `text` is not a string.

    >>> to_camel_case("one two 31235three4four")
    'oneTwo31235three4four'
    >>> to_camel_case("")
    ''
    >>> to_camel_case("__--")
    ''
    >>> to_camel_case("café 東京")
    'café東京'
    >>> to_camel_case(None)
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    res_str = to_simple_case(text)
    if not res_str:
        return ""
    return res_str[0].lower() + res_str[1:]


def to_snake_case(text: str, upper: bool) -> str:
    """
    Convert a string to snake_case, or uppercase snake case when requested.

    The input text must be a string. Empty or separator-only input returns an
    empty string; Unicode letters are preserved.

    Raises:
        TypeError: If `text` is not a string.

    >>> to_snake_case("one two 31235three4four", True)
    'ONE_TWO_31235THREE4FOUR'
    >>> to_snake_case("one two 31235three4four", False)
    'one_two_31235three4four'
    >>> to_snake_case("", True)
    ''
    >>> to_snake_case("__--", True)
    ''
    >>> to_snake_case("café 東京", True)
    'CAFÉ_東京'
    >>> to_snake_case(None, True)
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    return to_complex_case(text, upper, "_")


def to_kebab_case(text: str, upper: bool) -> str:
    """
    Convert a string to kebab-case, or uppercase kebab case when requested.

    The input text must be a string. Empty or separator-only input returns an
    empty string; Unicode letters are preserved.

    Raises:
        TypeError: If `text` is not a string.

    >>> to_kebab_case("one two 31235three4four", True)
    'ONE-TWO-31235THREE4FOUR'
    >>> to_kebab_case("one two 31235three4four", False)
    'one-two-31235three4four'
    >>> to_kebab_case("", True)
    ''
    >>> to_kebab_case("__--", True)
    ''
    >>> to_kebab_case("café 東京", True)
    'CAFÉ-東京'
    >>> to_kebab_case(None, True)
    Traceback (most recent call last):
    ...
    TypeError: input must be a string
    """
    return to_complex_case(text, upper, "-")


if __name__ == "__main__":
    __import__("doctest").testmod()
