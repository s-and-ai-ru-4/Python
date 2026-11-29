from __future__ import annotations

import inspect
import sys
from pathlib import Path
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import conversions.octal_to_hexadecimal as mod


def _get_converter():
    for candidate in ("octal_to_hex", "octal_to_hexadecimal"):
        fn = getattr(mod, candidate, None)
        if callable(fn):
            return fn
    funcs = [
        obj
        for _, obj in inspect.getmembers(mod, inspect.isfunction)
        if obj.__module__ == mod.__name__
    ]
    if not funcs:
        raise ImportError("No conversion function found in conversions.octal_to_hexadecimal")
    return funcs[0]


convert_octal_to_hex = _get_converter()


def _expected_hex(octal_str: str) -> str:
    value = int(octal_str, 8)
    if value == 0:
        return "0x"
    sign = "-" if value < 0 else ""
    return f"{sign}0x{abs(value):X}"


@settings(max_examples=200)
@given(
    digits=st.text(alphabet="01234567", min_size=1, max_size=16),
    leading_zeros=st.integers(min_value=0, max_value=4),
    prefix=st.sampled_from(["", "0o"]),
)
def test_valid_octal_matches_reference(digits: str, leading_zeros: int, prefix: str) -> None:
    sample = f"{prefix}{'0' * leading_zeros}{digits}"
    actual = convert_octal_to_hex(sample)
    expected = _expected_hex(sample)
    assert actual == expected


@settings(max_examples=100)
@given(
    digits=st.text(alphabet="01234567", min_size=1, max_size=8),
    leading_zeros=st.integers(min_value=0, max_value=3),
)
def test_uppercase_0o_prefix_raises(digits: str, leading_zeros: int) -> None:
    sample = f"0O{'0' * leading_zeros}{digits}"
    with pytest.raises(ValueError):
        convert_octal_to_hex(sample)


@settings(max_examples=200)
@given(
    invalid=st.text(min_size=0, max_size=12).filter(
        lambda s: s == "" or any(ch not in "01234567_oO+-" for ch in s)
    )
)
def test_invalid_octal_raises(invalid: str) -> None:
    with pytest.raises((ValueError, TypeError)):
        convert_octal_to_hex(invalid)


@pytest.mark.parametrize("bad_input", ["8", "9", "0o8", "1289", "0089"])
def test_invalid_digits_8_and_9_raise(bad_input: str) -> None:
    with pytest.raises((ValueError, TypeError)):
        convert_octal_to_hex(bad_input)
