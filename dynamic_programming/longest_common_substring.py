"""
Longest Common Substring Problem Statement:
    Given two sequences, find the
    longest common substring present in both of them. A substring is
    necessarily continuous.

Example:
    ``abcdef`` and ``xabded`` have two longest common substrings, ``ab`` or ``de``.
    Therefore, algorithm should return any one of them.

Complexity (n = len(text1), m = len(text2)):
    Time:  O(n * m). Every pair of positions (i, j) is visited exactly once and
           each visit does O(1) work (one comparison and one addition).
    Space: O(min(n, m)). Only the previous and the current row of the DP table are
           kept, and the rows run along the shorter string.

Measured with ``work/R23-T033/bench.py``: doubling both lengths multiplies the
running time by about 4 (n * m grows 4x), and for two 2,000-character strings the
peak memory drops from about 32 MB (full table) to a few tens of KB (two rows).
"""


def longest_common_substring(text1: str, text2: str) -> str:
    """
    Finds the longest common substring between two strings.

    >>> longest_common_substring("", "")
    ''
    >>> longest_common_substring("a","")
    ''
    >>> longest_common_substring("", "a")
    ''
    >>> longest_common_substring("a", "a")
    'a'
    >>> longest_common_substring("abcdef", "bcd")
    'bcd'
    >>> longest_common_substring("abcdef", "xabded")
    'ab'
    >>> longest_common_substring("GeeksforGeeks", "GeeksQuiz")
    'Geeks'
    >>> longest_common_substring("abcdxyz", "xyzabcd")
    'abcd'
    >>> longest_common_substring("zxabcdezy", "yzabcdezx")
    'abcdez'
    >>> longest_common_substring("OldSite:GeeksforGeeks.org", "NewSite:GeeksQuiz.com")
    'Site:Geeks'
    >>> longest_common_substring("xabded", "abcdef")
    'ab'
    >>> longest_common_substring("bcd", "abcdef")
    'bcd'
    >>> longest_common_substring("aaaa", "aa")
    'aa'
    >>> longest_common_substring(1, 1)
    Traceback (most recent call last):
        ...
    ValueError: longest_common_substring() takes two strings for inputs
    """

    if not (isinstance(text1, str) and isinstance(text2, str)):
        raise ValueError("longest_common_substring() takes two strings for inputs")

    if not text1 or not text2:
        return ""

    # ``cols`` is the shorter string, so each DP row has min(n, m) + 1 entries.
    # ``previous[c]`` / ``current[c]`` = length of the common suffix of the first
    # ``r`` characters of ``rows`` and the first ``c`` characters of ``cols``.
    swapped = len(text1) < len(text2)
    rows, cols = (text2, text1) if swapped else (text1, text2)

    previous = [0] * (len(cols) + 1)
    end_pos = 0  # end index (exclusive) of the best substring inside ``text1``
    max_length = 0

    for r in range(1, len(rows) + 1):
        current = [0] * (len(cols) + 1)
        for c in range(1, len(cols) + 1):
            if rows[r - 1] == cols[c - 1]:
                current[c] = 1 + previous[c - 1]
                end_in_text1 = c if swapped else r
                # Prefer the longest match; on ties keep the one that ends first
                # in ``text1`` so the result does not depend on which string is
                # shorter (same answer as the classic full-table version).
                if current[c] > max_length or (
                    current[c] == max_length and end_in_text1 < end_pos
                ):
                    end_pos = end_in_text1
                    max_length = current[c]
        previous = current

    return text1[end_pos - max_length : end_pos]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
