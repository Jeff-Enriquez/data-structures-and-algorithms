def combinations(n: int, r: int) -> int:
    """ Return the number of ways to choose `r` items from `n` distinct
    items, where the order of selection does not matter (`nCr`).

    `n` is the total number of items available to choose from, and `r` is
    the number of items being chosen. Combinations count *unordered*
    selections: picking a red, then a blue T-shirt is the same combination
    as picking a blue, then a red T-shirt.

    Permutations are used when the order matters (like the order of children
    sitting on chairs). Combinations are used when only the membership of the
    chosen set matters. For example, choosing 3 of 5 T-shirts:

        nPr = 5P3 = 5 * 4 * 3 = 60

    counts every combination of 3 T-shirts 3! = 6 times, once for each way of
    ordering the three chosen shirts. Dividing out those duplicates gives

        5C3 = (5P3) / 3! = 60 / 6 = 10

    In general,

        nCr = (nPr) / r! = n! / (r! * (n - r)!)

    e.g. combinations(5, 3) -> 10
    e.g. combinations(7, 3) -> 35

    Time complexity:  O(min(r, n - r))
        Only `k = min(r, n - r)` factors are processed, exploiting the
        symmetry nCr = nC(n-r) so the smaller of r and n - r is used. The
        result is built up with alternating multiply/divide steps, which keeps
        every intermediate value an integer and as small as possible.
    Space complexity: O(1)
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if r < 0:
        raise ValueError("r must be a non-negative integer")
    if r > n:
        raise ValueError("r cannot be greater than n")

    # nCr = nC(n - r): pick the smaller side to minimise the number of steps.
    k: int = min(r, n - r)

    result: int = 1
    for i in range(1, k + 1):
        # result currently holds C(n, i - 1); multiplying by (n - i + 1)
        # and dividing by i advances it to C(n, i). The division is always
        # exact because the product of i consecutive integers is divisible
        # by i!.
        result = result * (n - i + 1) // i
    return result
