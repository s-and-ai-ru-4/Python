# String Case Input Probes

The baseline probe ran the seven functions with 10 inputs. “TypeError” below
records the exact pre-change error: `expected string or bytes-like object`,
except bytes, which raised `cannot use a string pattern on a bytes-like object`.

| Input | `split_input` | `to_simple_case` | `to_complex_case` | `to_pascal_case` | `to_camel_case` | `to_snake_case` | `to_kebab_case` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Empty `""` | `[[]]` | `""` | `""` | `""` | `"not valid string"` | `""` | `""` |
| Separators `"__--"` | five empty groups | `""` | `""` | `""` | `"not valid string"` | `""` | `""` |
| Digits `"12345"` | `[["12345"]]` | `"12345"` | `"12345"` | `"12345"` | `"12345"` | `"12345"` | `"12345"` |
| Unicode `"café 東京"` | `[["caf"], [], [], []]` | `"Caf"` | `"CAF"` | `"Caf"` | `"caf"` | `"CAF"` | `"CAF"` |
| `None` | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError |
| Negative integer `-1` | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError |
| Huge integer `10**100` | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError |
| List `["hello"]` | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError |
| Bytes `b"hello"` | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError | TypeError |
| Punctuation `"!@#$"` | five empty groups | `""` | `""` | `""` | `"not valid string"` | `""` | `""` |

## Decisions

- All seven functions now reject non-string text with `TypeError("input must
  be a string")`. This is checked in `split_input` and propagated by each
  converter.
- Unicode letters and digits are retained. The ASCII-only character class was
  silently deleting `é` and Japanese characters.
- Empty and separator-only values are handled as empty output by each case
  converter; `split_input` returns empty word groups. Camel case no longer
  returns the special string `"not valid string"` for these inputs.
- Digit-only text is preserved as text. Punctuation and underscores remain
  separators.

`probe_test.py` runs the same 10 cases through all seven functions after the
change, verifies the expected output or exact TypeError message, and prints a
matrix suitable for rerunning with `uv run python work/R23-T046/probe_test.py`.