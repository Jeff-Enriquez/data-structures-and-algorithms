"""Polynomial rolling-hash helpers for string matching.

To completely avoid hash collisions:
  1. BASE > largest character value.
  2. MOD > BASE**n - 1, so the modulus is larger than every possible window
     value and ``%`` never wraps.

For strings, if BASE is 26 and MOD is 2**61 - 1, then the length ``n`` can be
at most 12 before collisions are possible. If BASE is 256, ``n`` can be at
most 7.
"""

_BASE = 256  # Used for common ASCII characters.
_MODULUS_32_BIT = 1_000_000_007
_MODULUS_64_BIT = 2**61 - 1


def _hash_32_bit(string: str) -> int:
    """Compute the polynomial rolling hash of ``string`` modulo
    ``_MODULUS_32_BIT``.

    Args:
        string: The string whose hash is computed.

    Returns:
        The hash value of ``string`` in the range ``[0, _MODULUS_32_BIT)``.
    """
    value: int = 0
    for char in string:
        value = (value * _BASE + ord(char)) % _MODULUS_32_BIT
    return value


def _hash_64_bit(string: str) -> int:
    """Compute the polynomial rolling hash of ``string`` modulo
    ``_MODULUS_64_BIT``.

    Uses a Mersenne prime, which is collision resistant and fits safely in a
    signed 64-bit int, leaving headroom.

    The hash can be confusing. Here is an explanation using a toy modulus
    ``MOD = 2**3 - 1 = 7``:

        value = (value & MOD) + (value >> 3)

    ``value >> 3`` is how many full 8s fit in ``value`` (integer division by
    8), and ``value & 7`` is the leftover remainder after dividing by 8.

    Take value = 19 (10011):
    1. Split into 8s and leftovers:
          19 & 7 = 3 (3 left over)
             10011 & 00111 = 00011
          19 >> 3 = 2 (two groups of 8)
          5 = 3 + 2

    Sometimes ``(value & MOD) + (value >> 3)`` returns 7 or 8, which is why
    we subtract MOD when ``value >= MOD``. Take value = 15 (1111):
    1. Split into 8s and leftovers:
          15 & 7 = 7 (7 left over)
             1111 & 00111 = 00111
          15 >> 3 = 1 (one group of 8)
          8 = 7 + 1

    Args:
        string: The string whose hash is computed.

    Returns:
        The hash value of ``string`` in the range ``[0, _MODULUS_64_BIT)``.
    """
    value: int = 0
    for char in string:
        value = value * _BASE + ord(char)
        value = (value & _MODULUS_64_BIT) + (value >> 61)
        if value >= _MODULUS_64_BIT:
            value -= _MODULUS_64_BIT
    return value
