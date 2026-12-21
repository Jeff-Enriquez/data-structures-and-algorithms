def sum_of_arithmetic_series(
    first_term: int | float,
    common_difference: int | float,
    number_of_terms: int,
) -> float:
    """Return the sum of an arithmetic series.

    An arithmetic series is the sum of the terms of an arithmetic
    sequence, where each term is the previous term plus a constant
    ``common_difference``. ``first_term`` is the first value in the
    sequence and ``number_of_terms`` is how many terms to add.
    """

    if number_of_terms < 0:
        raise ValueError("number_of_terms must be a non-negative integer")

    # The sum of ``number_of_terms`` terms of an arithmetic series is
    # ``n * (2a + (n - 1)d) / 2`` where ``a`` is the first term, ``d`` is
    # the common difference, and ``n`` is the number of terms.
    #
    # Why does this hold? The series can be paired from both ends:
    #   first + last, second + second-to-last, ...
    # Each pair sums to ``a + (a + (n - 1)d) = 2a + (n - 1)d``, and there
    # are ``n / 2`` such pairs. Multiplying ``n`` by the pair sum and
    # halving avoids dividing ``n`` before the multiplication.
    return number_of_terms * (
        2 * first_term + (number_of_terms - 1) * common_difference
    ) / 2
