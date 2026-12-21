def permutations(n: int, r: int) -> int:
    """ Return the number of ways to arrange `r` items chosen from `n`
    distinct items, where the order matters (`nPr`).

    Permutations count *ordered* selections. With `n` items available and
    `r` positions to fill, there are

        nPr = n * (n - 1) * (n - 2) * ... * (n - r + 1)
            = n! / (n - r)!

    possibilities. Intuitively, the first position can be filled `n` ways,
    the second `n - 1` ways, and so on until the `r`-th position, which can
    be filled `n - r + 1` ways. We start like a factorial but stop before
    reaching 1: as soon as the `n - r` leftover items are reached, they are
    cancelled out of the formula.

    e.g. permutations(7, 3) -> 7 * 6 * 5 = 210
    e.g. permutations(10, 4) -> 10 * 9 * 8 * 7 = 5040

    When r == n we get nPn = n! / (n - n)! = n! / 0! = n! (defining 0! = 1),
    so arranging every item is just a plain factorial.

    Time complexity:  O(r)
        Only the `r` factors n, n - 1, ..., n - r + 1 are multiplied. This
        avoids computing the full n! and (n - r)! factorials, keeping the
        intermediate values as small as possible.
    Space complexity: O(1)
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if r < 0:
        raise ValueError("r must be a non-negative integer")
    if r > n:
        raise ValueError("r cannot be greater than n")

    result: int = 1
    for i in range(r):
        result *= n - i
    return result
