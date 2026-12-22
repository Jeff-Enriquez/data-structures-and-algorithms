from collections.abc import Iterable


def running_mean(values: Iterable[int | float]) -> list[float]:
    """Return the running (incremental) mean after each value in `values`.

    The running mean is the arithmetic mean of the values seen so far,
    updated one value at a time without re-summing the whole sequence.

    Formula:
        m_n = m_{n-1} + (x_n - m_{n-1}) / n

    where ``m_n`` is the mean of the first ``n`` values and ``m_0 = 0``.
    Only the previous mean and the current value are needed, so the update
    runs in O(1) per value.

    Plugging [30, 20, 10] into m_n = m_{n-1} + (x_n - m_{n-1})/n step by step:
    x_1 = 30 (n = 1): m_1 = 0 + (30 - 0)(1) = 30
    x_2 = 20 (n = 2): m_2 = 30 + (20 - 30)(2) = 30 + (-5) = 25
    x_3 = 10 (n = 3): m_3 = 25 + (10 - 25)(3) = 25 + (-5) = 20

    e.g. running_mean([30, 20, 10]) -> [30.0, 25.0, 20.0]

    Time complexity:  O(n)
        One constant-time update per value.
    Space complexity: O(n)
        The returned list holds one mean per value.
    """
    mean: float = 0.0
    running_means: list[float] = []

    for n, value in enumerate(values, start=1):
        # m_n = m_{n-1} + (x_n - m_{n-1}) / n
        mean = mean + (value - mean) / n
        running_means.append(mean)

    return running_means
