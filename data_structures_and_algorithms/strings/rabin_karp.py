"""Rabin-Karp string searching algorithm.

This module implements the Rabin-Karp substring search, which locates all
occurrences of a pattern within a text using a rolling hash. Candidates whose
hash matches the pattern's hash are verified by direct comparison, yielding
expected linear running time.
"""

_BASE = 256  # Used for common ASCII characters.
_MODULUS = 2**61 - 1


def _hash_64_bit(string: str) -> int:
    """See hashing.py for more details."""
    value: int = 0
    for char in string:
        value = (value * _BASE + ord(char)) % _MODULUS
    return value


def rabin_karp_search(text: str, pattern: str) -> list[int]:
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

    pattern_length: int = len(pattern)
    pattern_hash: int = _hash_64_bit(pattern)
    window_hash: int = _hash_64_bit(text[:pattern_length])
    highest_power: int = pow(_BASE, pattern_length - 1, _MODULUS)

    occurrences: list[int] = []

    # Every window except the last: compare, then roll one character right.
    for i in range(len(text) - pattern_length):
        if (
            window_hash == pattern_hash
            and text[i:i + pattern_length] == pattern
        ):
            occurrences.append(i)
        window_hash = (
            (window_hash - ord(text[i]) * highest_power) * _BASE
            + ord(text[i + pattern_length])
        ) % _MODULUS

    # The last window: there is no next window, so just compare it.
    if window_hash == pattern_hash and text[-pattern_length:] == pattern:
        occurrences.append(len(text) - pattern_length)

    return occurrences
