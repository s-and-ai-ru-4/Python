# R23-T042: Property Tests for `conversions/octal_to_hexadecimal.py`

## 1. Reference & Output Format
Compares `octal_to_hex` against base-8 integer parsing `int(s, 8)` and hexadecimal formatting (`0x...` with uppercase hex digits `A-F`, or `-0x...` for negative values).

## 2. Properties Tested
1. **Valid Octal Equivalence (leading zeros and `'0o'` prefix):**
   For valid octal strings `s` (digits `0-7`, optional leading zeros, optional `'0o'` prefix), `octal_to_hex(s)` matches the expected hex representation of `int(s, 8)`.
2. **Invalid Input Rejection (`8`, `9`, non-octal characters, empty strings):**
   Strings containing non-octal digits (`8`, `9`), invalid characters, or empty strings raise `ValueError` / `TypeError`.

## 3. Minimal Examples & Discovered Behaviors
- **Zero output format (`digits='0'`, `prefix=''`):** `octal_to_hex('0')` returns `'0x'` rather than `'0x0'`.
- **Uppercase `'0O'` prefix (`digits='0'`, `prefix='0O'`):** `octal_to_hex('0O0')` raises `ValueError("Not a Valid Octal Number")` because only lowercase `'0o'` is accepted as a prefix.
- **Leading zeros (`'0010'`) & `'0o'` prefix (`'0o17'`):** Preserved as expected (`'0x8'` and `'0xF'`).
- **Invalid digits (`'8'`, `'9'`, `'0o8'`, `'1289'`):** Raise `ValueError`.
