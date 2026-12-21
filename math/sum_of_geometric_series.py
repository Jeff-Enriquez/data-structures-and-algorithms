def sum_of_geometric_series(
    first_term: int | float,
    common_ratio: int | float,
    number_of_terms: int,
) -> float:
    """Return the sum of a geometric series.

    A geometric series is the sum of the terms of a geometric sequence,
    where each term is the previous term multiplied by a constant
    ``common_ratio``. ``first_term`` is the first value in the sequence
    and ``number_of_terms`` is how many terms to add.

    Math Formula (for ``r != 1``):
        S(n) = a * (1 - r^n) / (1 - r)
        where ``a`` is the first term, ``r`` is the common ratio, and
        ``n`` is the number of terms.

    Derivation:
        S  = a + ar + ar^2 + ... + ar^(n-1)
        rS = ar + ar^2 + ... + ar^(n-1) + ar^n
        Subtracting ``rS`` from ``S`` cancels every term except the
        first of ``S`` and the last of ``rS``:
        S - rS = a - ar^n  ->  S = a * (1 - r^n) / (1 - r)

    When ``r == 1`` every term equals ``a``, so the sum is simply
    ``n * a`` (the formula above would divide by zero).
    """
    if number_of_terms < 0:
        raise ValueError("number_of_terms must be a non-negative integer")

    # A sum with no terms is zero, regardless of the first term or ratio.
    if number_of_terms == 0:
        return 0

    # For r == 1 every term is the first term, so the sum is n * a.
    if common_ratio == 1:
        return number_of_terms * first_term

    # S = a * (1 - r^n) / (1 - r)
    return first_term * (1 - common_ratio**number_of_terms) / (1 - common_ratio)
