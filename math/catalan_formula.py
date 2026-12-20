import math


def catalan_formula(n: int) -> int:
    """ Return the `n`-th Catalan number using the closed-form formula.

    The Catalan numbers count many combinatorial structures (
        structurally unique binary trees given n nodes)

    Math Formula:
        C(n) = (1 / (n + 1)) * C(2n, n)
             = (2n)! / ((n + 1)! * n!)

    Program Formula:
        Rewrite the math formula into programming formula. This new
        formula helps prevent integer overflow.
            C(i+1) = C(i) * 2 * (2 * i + 1) / (i + 2)
                where C(0) = 1

    The Catalan numbers will always be in this sequence:
        0 -> 1
        1 -> 1
        2 -> 2
        3 -> 5
        4 -> 14
        5 -> 42
        6 -> 132
        7 -> 429
        8 -> 1430

    Time complexity:  O(n)
    Space complexity: O(1)
    """
    if n < 0:
        raise ValueError("catalan numbers are undefined for negative indices")

    c: int = 1
    for i in range(0, n):
        c = c * 2 * (2 * i + 1) // (i + 2)
    return c
