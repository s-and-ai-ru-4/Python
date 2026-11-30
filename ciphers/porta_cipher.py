alphabet = {
    "A": ("ABCDEFGHIJKLM", "NOPQRSTUVWXYZ"),
    "B": ("ABCDEFGHIJKLM", "NOPQRSTUVWXYZ"),
    "C": ("ABCDEFGHIJKLM", "ZNOPQRSTUVWXY"),
    "D": ("ABCDEFGHIJKLM", "ZNOPQRSTUVWXY"),
    "E": ("ABCDEFGHIJKLM", "YZNOPQRSTUVWX"),
    "F": ("ABCDEFGHIJKLM", "YZNOPQRSTUVWX"),
    "G": ("ABCDEFGHIJKLM", "XYZNOPQRSTUVW"),
    "H": ("ABCDEFGHIJKLM", "XYZNOPQRSTUVW"),
    "I": ("ABCDEFGHIJKLM", "WXYZNOPQRSTUV"),
    "J": ("ABCDEFGHIJKLM", "WXYZNOPQRSTUV"),
    "K": ("ABCDEFGHIJKLM", "VWXYZNOPQRSTU"),
    "L": ("ABCDEFGHIJKLM", "VWXYZNOPQRSTU"),
    "M": ("ABCDEFGHIJKLM", "UVWXYZNOPQRST"),
    "N": ("ABCDEFGHIJKLM", "UVWXYZNOPQRST"),
    "O": ("ABCDEFGHIJKLM", "TUVWXYZNOPQRS"),
    "P": ("ABCDEFGHIJKLM", "TUVWXYZNOPQRS"),
    "Q": ("ABCDEFGHIJKLM", "STUVWXYZNOPQR"),
    "R": ("ABCDEFGHIJKLM", "STUVWXYZNOPQR"),
    "S": ("ABCDEFGHIJKLM", "RSTUVWXYZNOPQ"),
    "T": ("ABCDEFGHIJKLM", "RSTUVWXYZNOPQ"),
    "U": ("ABCDEFGHIJKLM", "QRSTUVWXYZNOP"),
    "V": ("ABCDEFGHIJKLM", "QRSTUVWXYZNOP"),
    "W": ("ABCDEFGHIJKLM", "PQRSTUVWXYZNO"),
    "X": ("ABCDEFGHIJKLM", "PQRSTUVWXYZNO"),
    "Y": ("ABCDEFGHIJKLM", "OPQRSTUVWXYZN"),
    "Z": ("ABCDEFGHIJKLM", "OPQRSTUVWXYZN"),
}


def _validate_letters(name: str, value: str) -> None:
    """
    Check that `value` is a non-empty string made only of the letters A-Z/a-z.

    >>> _validate_letters("key", "marvin")
    >>> _validate_letters("key", "")
    Traceback (most recent call last):
        ...
    ValueError: key must not be empty
    >>> _validate_letters("key", None)
    Traceback (most recent call last):
        ...
    TypeError: key must be a str, not NoneType
    >>> _validate_letters("key", "ab1")
    Traceback (most recent call last):
        ...
    ValueError: key must contain only the letters A-Z, found '1'
    """
    if not isinstance(value, str):
        msg = f"{name} must be a str, not {type(value).__name__}"
        raise TypeError(msg)
    if not value:
        msg = f"{name} must not be empty"
        raise ValueError(msg)
    for char in value:
        if not (char.isascii() and char.isalpha()):
            msg = f"{name} must contain only the letters A-Z, found {char!r}"
            raise ValueError(msg)


def generate_table(key: str) -> list[tuple[str, str]]:
    """
    Build the Porta substitution table for `key`.

    `key` must be a non-empty str of the letters A-Z (upper or lower case);
    otherwise TypeError (not a str) or ValueError (empty or non-letter) is raised.

    >>> generate_table('marvin')  # doctest: +NORMALIZE_WHITESPACE
    [('ABCDEFGHIJKLM', 'UVWXYZNOPQRST'), ('ABCDEFGHIJKLM', 'NOPQRSTUVWXYZ'),
     ('ABCDEFGHIJKLM', 'STUVWXYZNOPQR'), ('ABCDEFGHIJKLM', 'QRSTUVWXYZNOP'),
     ('ABCDEFGHIJKLM', 'WXYZNOPQRSTUV'), ('ABCDEFGHIJKLM', 'UVWXYZNOPQRST')]
    >>> generate_table('MaRvIn') == generate_table('marvin')
    True
    >>> generate_table('')
    Traceback (most recent call last):
        ...
    ValueError: key must not be empty
    >>> generate_table('ab1')
    Traceback (most recent call last):
        ...
    ValueError: key must contain only the letters A-Z, found '1'
    >>> generate_table('a b')
    Traceback (most recent call last):
        ...
    ValueError: key must contain only the letters A-Z, found ' '
    >>> generate_table('é')
    Traceback (most recent call last):
        ...
    ValueError: key must contain only the letters A-Z, found '\xe9'
    >>> generate_table(None)
    Traceback (most recent call last):
        ...
    TypeError: key must be a str, not NoneType
    >>> generate_table(123)
    Traceback (most recent call last):
        ...
    TypeError: key must be a str, not int
    """
    _validate_letters("key", key)
    return [alphabet[char] for char in key.upper()]


def encrypt(key: str, words: str) -> str:
    """
    Encrypt `words` with the Porta cipher using `key`.

    Both arguments must be str. `key` must be non-empty and letters only.
    `words` may be empty, but any character that is not a letter A-Z/a-z
    raises ValueError. The result is always upper case.

    >>> encrypt('marvin', 'jessica')
    'QRACRWU'
    >>> encrypt('MARVIN', 'JESSICA')
    'QRACRWU'
    >>> encrypt('marvin', '')
    ''
    >>> encrypt('', 'abc')
    Traceback (most recent call last):
        ...
    ValueError: key must not be empty
    >>> encrypt('key', None)
    Traceback (most recent call last):
        ...
    TypeError: words must be a str, not NoneType
    >>> encrypt('key', 42)
    Traceback (most recent call last):
        ...
    TypeError: words must be a str, not int
    >>> encrypt('key', 'hello world')
    Traceback (most recent call last):
        ...
    ValueError: words must contain only the letters A-Z, found ' '
    >>> encrypt('marvin', 'jess1ca')
    Traceback (most recent call last):
        ...
    ValueError: words must contain only the letters A-Z, found '1'
    """
    table = generate_table(key)
    if not isinstance(words, str):
        msg = f"words must be a str, not {type(words).__name__}"
        raise TypeError(msg)
    if words:
        _validate_letters("words", words)
    cipher = ""
    count = 0
    for char in words.upper():
        cipher += get_opponent(table[count], char)
        count = (count + 1) % len(table)
    return cipher


def decrypt(key: str, words: str) -> str:
    """
    Decrypt `words`; the Porta cipher is reciprocal, so this equals `encrypt`.
    The same input rules as `encrypt` apply.

    >>> decrypt('marvin', 'QRACRWU')
    'JESSICA'
    >>> decrypt('marvin', 'qracrwu')
    'JESSICA'
    >>> decrypt('', 'QRACRWU')
    Traceback (most recent call last):
        ...
    ValueError: key must not be empty
    >>> decrypt('marvin', None)
    Traceback (most recent call last):
        ...
    TypeError: words must be a str, not NoneType
    """
    return encrypt(key, words)


def get_position(table: tuple[str, str], char: str) -> tuple[int, int]:
    """
    >>> get_position(generate_table('marvin')[0], 'M')
    (0, 12)
    """
    # `char` is either in the 0th row or the 1st row
    row = 0 if char in table[0] else 1
    col = table[row].index(char)
    return row, col


def get_opponent(table: tuple[str, str], char: str) -> str:
    """
    >>> get_opponent(generate_table('marvin')[0], 'M')
    'T'
    """
    row, col = get_position(table, char.upper())
    if row == 1:
        return table[0][col]
    else:
        return table[1][col] if row == 0 else char


if __name__ == "__main__":
    import doctest

    doctest.testmod()  # Fist ensure that all our tests are passing...
    """
    Demo:

    Enter key: marvin
    Enter text to encrypt: jessica
    Encrypted: QRACRWU
    Decrypted with key: JESSICA
    """
    key = input("Enter key: ").strip()
    text = input("Enter text to encrypt: ").strip()
    cipher_text = encrypt(key, text)

    print(f"Encrypted: {cipher_text}")
    print(f"Decrypted with key: {decrypt(key, cipher_text)}")
