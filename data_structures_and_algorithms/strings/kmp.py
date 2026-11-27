"""Knuth-Morris-Pratt (KMP) string searching algorithm.

This module implements the Knuth-Morris-Pratt substring search, which
locates all occurrences of a pattern within a text in linear time by
avoiding redundant comparisons through a prefix (failure) function.
"""


def _longest_proper_prefix(pattern: str) -> list[int]:
    """Compute the KMP prefix function (longest proper border lengths).

    For each position ``i``, ``prefix[i]`` is the length of the longest
    proper prefix of ``pattern[:i + 1]`` that is also a suffix of it.

    Args:
        pattern: The pattern whose prefix function is computed.

    Returns:
        A list where ``result[i]`` is the longest proper border length
        of ``pattern[:i + 1]``.
    """
    prefix: list[int] = [0] * len(pattern)
    matched: int = 0
    for i in range(1, len(pattern)):
        while matched > 0 and pattern[i] != pattern[matched]:
            matched = prefix[matched - 1]
        if pattern[i] == pattern[matched]:
            matched += 1
        prefix[i] = matched
    return prefix


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return the starting indices of all occurrences of ``pattern`` in
    ``text``.

    Args:
        text: The text to search within.
        pattern: The substring to search for.

    Returns:
        A list of zero-based indices at which ``pattern`` occurs in
        ``text``. Empty if ``pattern`` is empty or longer than ``text``.
    """
    if not pattern or len(pattern) > len(text):
        return []
    prefix: list[int] = _longest_proper_prefix(pattern)
    occurrences: list[int] = []
    matched: int = 0
    for i, char in enumerate(text):
        while matched > 0 and char != pattern[matched]:
            matched = prefix[matched - 1]
        if char == pattern[matched]:
            matched += 1
        if matched == len(pattern):
            occurrences.append(i - len(pattern) + 1)
            matched = prefix[matched - 1]
    return occurrences
