import math

def sieve_of_eratosthenes(limit: int) -> list[int]:
    """ Return a list of all prime numbers up to `limit` (inclusive)
    using the Sieve of Eratosthenes.

    e.g. sieve_of_eratosthenes(30) -> [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    Time complexity:  O(n log(log n)) where n = limit
        Each prime p marks its multiples (n/p of them), summing to
        n * (1/2 + 1/3 + 1/5 + ...) = n log(log n).
    Space complexity: O(n)
        A boolean array of size n + 1 is used to track primality.
    """
    if limit < 2:
        return []

    is_prime: list[bool] = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False

    for number in range(2, int(math.sqrt(limit)) + 1):
        if is_prime[number]:
            for multiple in range(number * number, limit + 1, number):
                is_prime[multiple] = False

    return [number for number in range(2, limit + 1) if is_prime[number]]
