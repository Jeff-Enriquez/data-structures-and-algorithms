"""Manacher's algorithm for palindromic substrings.

This module implements Manacher's algorithm, which finds the longest
palindrome centered at every position of a string in linear time. A naive
check of each of the ``2n - 1`` candidate centers takes ``O(n^2)`` time;
Manacher's algorithm reuses radii already computed for earlier centers by
mirroring them about the rightmost palindrome found so far, reducing the
total work to ``O(n)``.

Two functions are provided: ``manacher`` returns the palindromic radius for
every center, and ``longest_palindromic_substring`` returns the longest
palindromic substring itself.
"""

import operator

_SEPARATORS = ("|", "#", "~", "`", "^", "$", "%", "@", "!", "*")


def _choose_separator(string: str) -> str:
    """Return a single character that does not occur in ``string``.

    Args:
        string: The string the separator must avoid.

    Returns:
        A one-character separator not present in ``string``.

    Raises:
        ValueError: If every candidate separator occurs in ``string``.
    """
    for candidate in _SEPARATORS:
        if candidate not in string:
            return candidate
    raise ValueError("no available separator character")


def _add_separators(string: str, separator: str) -> str:
    """Interleave ``separator`` between every character of ``string``.

    Padding the string this way gives every palindrome (odd or even length)
    a unique center, reducing the problem to the odd-length case.

    Args:
        string: The string to transform.
        separator: A single character not present in ``string``.

    Returns:
        ``string`` with ``separator`` inserted between each pair of adjacent
        characters and at both ends, for a length of ``2 * len(string) + 1``.
    """
    return separator + separator.join(string) + separator


def manacher(string: str) -> list[int]:
    """Return the palindromic radius of each center in ``string``.

    For the transformed string ``t``, ``radii[i]`` is the length of the
    longest palindrome centered at ``t[i]``. Because every palindrome in the
    original string maps to a unique center in ``t``, each ``radii[i]`` also
    equals the length of a palindrome in ``string``: odd-length palindromes
    are centered on a character, even-length ones on a separator.

    Args:
        string: The string whose palindromic radii are computed.

    Returns:
        A list of length ``2 * len(string) + 1`` where ``radii[i]`` is the
        radius of the longest palindrome centered at transformed position
        ``i``. For the empty string this is ``[0]``.
    """
    if not string:
        return [0]
    separator = _choose_separator(string)
    transformed = _add_separators(string, separator)
    radii: list[int] = [0] * len(transformed)
    center: int = 0
    right: int = 0

    for i in range(len(transformed)):
        if i < right:
            mirror: int = 2 * center - i
            radii[i] = min(right - i, radii[mirror])
        left_index: int = i - radii[i] - 1
        right_index: int = i + radii[i] + 1
        while (
            left_index >= 0
            and right_index < len(transformed)
            and transformed[left_index] == transformed[right_index]
        ):
            radii[i] += 1
            left_index -= 1
            right_index += 1
        if i + radii[i] > right:
            center = i
            right = i + radii[i]
    return radii


def longest_palindromic_substring(string: str) -> str:
    """Return the longest palindromic substring of ``string``.

    Args:
        string: The string to search within.

    Returns:
        The longest palindromic substring of ``string``. Ties are broken
        toward the earliest center. Empty if ``string`` is empty.
    """
    if not string:
        return ""
    radii: list[int] = manacher(string)
    center, radius = max(enumerate(radii), key=operator.itemgetter(1))
    start: int = (center - radius) // 2
    return string[start:start + radius]
