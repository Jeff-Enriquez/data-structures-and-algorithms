import math

from sieve_of_eratosthenes import sieve_of_eratosthenes


def sieve_of_eratosthenes_segmented(n: int) -> list[int]:
    """ Return a list of all prime numbers up to `n` (inclusive)
    using a segmented Sieve of Eratosthenes.

    e.g. sieve_of_eratosthenes_segmented(30)
         -> [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    The range [2, n] is processed in segments of size `segment_size`
    rather than allocating a single array of size n + 1. Each segment
    only needs an array of `segment_size` booleans, so this uses far
    less memory than the classic sieve when `n` is large.

    Time complexity:  O(n log(log n)) where n = n
        Each base prime p marks its multiples across the segments
        (n / p of them), summing to n log(log n).
    Space complexity: O(sqrt(n) + segment_size)
        Base primes up to sqrt(n) are stored, plus a boolean array for
        the segment currently being processed.
    """
    if n < 2:
        return []

    # Only primes up to sqrt(n) are needed to mark composites up to n.
    base_primes = sieve_of_eratosthenes(int(math.sqrt(n)) + 1)
    primes: list[int] = list(base_primes)

    # Choose a segment size so memory stays bounded and roughly matches
    # the number of base primes; anything larger is unnecessary.
    segment_size = max(int(math.sqrt(n)), len(base_primes))

    for low in range(base_primes[-1] + 1, n + 1, segment_size):
        high = min(low + segment_size - 1, n)
        is_prime: list[bool] = [True] * (high - low + 1)

        for prime in base_primes:
            # First multiple of `prime` inside [low, high]. Multiples
            # below prime * prime were already marked by a smaller prime.
            start = max(prime * prime, ((low + prime - 1) // prime) * prime)
            for multiple in range(start, high + 1, prime):
                is_prime[multiple - low] = False

        primes.extend(low + index for index, prime in enumerate(is_prime) if prime)

    return primes
