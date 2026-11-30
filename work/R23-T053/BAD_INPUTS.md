# R23-T053 - bad inputs for `ciphers/porta_cipher.py`

Behaviour before the change was recorded by running the original code.

| # | Call | Before | After (decided behaviour) |
|---|---|---|---|
| 1 | `generate_table('')` | returns `[]` | `ValueError: key must not be empty` |
| 2 | `encrypt('', 'abc')` | `IndexError: list index out of range` | `ValueError: key must not be empty` |
| 3 | `generate_table('ab1')` | `KeyError: '1'` | `ValueError: key must contain only the letters A-Z, found '1'` |
| 4 | `generate_table('a b')` | `KeyError: ' '` | `ValueError` (found `' '`) |
| 5 | `generate_table('é')` | `KeyError: 'É'` | `ValueError` (non-ASCII letters rejected) |
| 6 | `generate_table(None)` | `AttributeError: 'NoneType' ... 'upper'` | `TypeError: key must be a str, not NoneType` |
| 7 | `generate_table(123)` | `AttributeError: 'int' ... 'upper'` | `TypeError: key must be a str, not int` |
| 8 | `encrypt('key', None)` | `AttributeError` | `TypeError: words must be a str, not NoneType` |
| 9 | `encrypt('key', 42)` | `AttributeError` | `TypeError: words must be a str, not int` |
| 10 | `encrypt('key', 'hello world')` | `ValueError: substring not found` | `ValueError: words must contain only the letters A-Z, found ' '` |
| 11 | `encrypt('marvin', 'jess1ca')` | `ValueError: substring not found` | `ValueError` (found `'1'`) |
| 12 | `encrypt('KeY', 'jessica')` (mixed case key) | works | unchanged: keys are case-insensitive |
| 13 | `encrypt('marvin', '')` (empty text) | `''` | unchanged: empty text is allowed |

Contract (now in the docstrings): `key` must be a non-empty `str` of ASCII letters (any case); `words` must be a `str` of ASCII letters, or empty; the output is upper case. Every new error path has a doctest.

Note: this means text containing spaces or punctuation is rejected with a clear message; before, it crashed with an unclear one.
