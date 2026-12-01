"""Probe string case converters with valid, edge-case, and invalid inputs."""

import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from strings.string_switch_case import (
    split_input,
    to_camel_case,
    to_complex_case,
    to_kebab_case,
    to_pascal_case,
    to_simple_case,
    to_snake_case,
)

ProbeFunction = Callable[[object], object]


def call_complex_case(value: object) -> object:
    return to_complex_case(value, True, "_")


def call_snake_case(value: object) -> object:
    return to_snake_case(value, True)


def call_kebab_case(value: object) -> object:
    return to_kebab_case(value, True)


FUNCTIONS: tuple[tuple[str, ProbeFunction], ...] = (
    ("split_input", split_input),
    ("to_simple_case", to_simple_case),
    ("to_complex_case", call_complex_case),
    ("to_pascal_case", to_pascal_case),
    ("to_camel_case", to_camel_case),
    ("to_snake_case", call_snake_case),
    ("to_kebab_case", call_kebab_case),
)

CASES: tuple[tuple[str, object, tuple[object, ...]], ...] = (
    ("empty", "", ([[]], "", "", "", "", "", "")),
    (
        "separators-only",
        "__--",
        ([[], [], [], [], []], "", "", "", "", "", ""),
    ),
    (
        "digits-only",
        "12345",
        (
            [["12345"]],
            "12345",
            "12345",
            "12345",
            "12345",
            "12345",
            "12345",
        ),
    ),
    (
        "unicode-letters",
        "café 東京",
        (
            [["café", "東京"]],
            "Café東京",
            "CAFÉ_東京",
            "Café東京",
            "café東京",
            "CAFÉ_東京",
            "CAFÉ-東京",
        ),
    ),
    ("none", None, ()),
    ("negative-integer", -1, ()),
    ("huge-integer", 10**100, ()),
    ("list", ["hello"], ()),
    ("bytes", b"hello", ()),
    (
        "punctuation-only",
        "!@#$",
        ([[], [], [], [], []], "", "", "", "", "", ""),
    ),
)

ERROR_CASES = {"none", "negative-integer", "huge-integer", "list", "bytes"}


def probe_all_inputs() -> None:
    """Check and print all ten inputs against all seven public functions."""
    print("| Input case | " + " | ".join(name for name, _ in FUNCTIONS) + " |")
    print("| --- | " + " | ".join("---" for _ in FUNCTIONS) + " |")

    for case_name, value, expected in CASES:
        results = []
        for function_name, function in FUNCTIONS:
            try:
                result = function(value)
            except TypeError as error:
                result = f"TypeError: {error}"
                assert result == "TypeError: input must be a string", (
                    case_name,
                    function_name,
                    result,
                )
            except Exception as error:
                raise AssertionError(
                    f"{function_name} failed for {case_name}: {error}"
                ) from error
            else:
                assert case_name not in ERROR_CASES, (case_name, function_name)
                results.append(result)

        if case_name in ERROR_CASES:
            assert len(results) == 0
            results = ["TypeError: input must be a string"] * len(FUNCTIONS)
        else:
            assert tuple(results) == expected, (case_name, results, expected)

        cells = " | ".join(repr(result) for result in results)
        print(f"| {case_name} | {cells} |")


if __name__ == "__main__":
    probe_all_inputs()