from sieve_of_eratosthenes import sieve_of_eratosthenes

def factorial_peter_borwein(n: int) -> int:
    """ Return the factorial of `n` (n!) using Peter Borwein's
    prime-factorization algorithm.

    n! is computed as the product of every prime `p <= n` raised to the
    exponent given by Legendre's formula:

        n! = product over primes p <= n of p ** e(p)
        e(p) = sum_{k >= 1} floor(n / p ** k)

    e.g. factorial_peter_borwein(5) -> 120

    Time complexity:  O(n log(log n))
        Dominated by the Sieve of Eratosthenes used to enumerate the primes.
        Summing Legendre's exponents costs sum_{p <= n} log_p(n) = O(n / log n).
        Large-integer multiplications are the practical bottleneck.
    Space complexity: O(n)
        The sieve's boolean array of size n + 1 is the dominant allocation.
    """
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")

    if n < 2:
        return 1

    primes: list[int] = sieve_of_eratosthenes(n)

    factorial: int = 1
    for prime in primes:
        exponent: int = 0
        power: int = prime
        while power <= n:
            exponent += n // power
            power *= prime
        factorial *= prime ** exponent

    return factorial
