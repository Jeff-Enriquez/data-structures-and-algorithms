# pylint: disable=invalid-name  # Module name fixed by existing file layout.
"""0/1 knapsack problem solved with dynamic programming.

Given a collection of items, each with a weight and a value, and a knapsack
with a maximum weight capacity, choose a subset of the items that maximizes
the total value while keeping the total weight at or below the capacity.
Each item may be chosen at most once (hence "0/1"), and items cannot be
split.

Weights are assumed to be non-negative integers; the capacity is a
non-negative integer.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import NamedTuple


class Item(NamedTuple):
    """A single item that may be placed in the knapsack.

    Attributes:
        weight: The item's weight.
        value: The item's value.
    """

    weight: int
    value: int


def knapsack(items: Sequence[Item], capacity: int) -> int:
    """Return the maximum value achievable without exceeding ``capacity``.

    Uses a one-dimensional DP table to reduce space from
    ``O(n * capacity)`` down to ``O(capacity)``. Iterating ``capacity``
    backwards ensures each item is considered at most once.

    Args:
        items: The available items.
        capacity: The knapsack's maximum weight capacity.

    Returns:
        The maximum total value of a subset of ``items`` whose total weight
        does not exceed ``capacity``.

    Raises:
        ValueError: If ``capacity`` is negative.
    """
    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    # dp[w] is the best value achievable using a knapsack of weight w.
    dp: list[int] = [0] * (capacity + 1)
    for item in items:
        for weight in range(capacity, item.weight - 1, -1):
            dp[weight] = max(
                dp[weight],
                dp[weight - item.weight] + item.value,
            )
    return dp[capacity]


def knapsack_with_items(
    items: Sequence[Item], capacity: int
) -> tuple[int, list[Item]]:
    """Return the maximum value and the subset of items that achieves it.

    Builds a two-dimensional DP table and backtracks through it to recover
    one optimal selection of items. Ties are broken toward the earliest
    items in ``items``.

    Args:
        items: The available items.
        capacity: The knapsack's maximum weight capacity.

    Returns:
        A tuple ``(value, chosen)`` where ``value`` is the maximum total
        value and ``chosen`` is the list of items (in input order) that
        achieves it.

    Raises:
        ValueError: If ``capacity`` is negative.
    """
    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    item_list: list[Item] = list(items)
    count: int = len(item_list)

    # table[i][w] is the best value using only the first i items with a
    # knapsack of weight w.
    table: list[list[int]] = [
        [0] * (capacity + 1) for _ in range(count + 1)
    ]
    for i in range(1, count + 1):
        weight, value = item_list[i - 1]
        for w in range(capacity + 1):
            if weight > w:
                table[i][w] = table[i - 1][w]
            else:
                table[i][w] = max(
                    table[i - 1][w],
                    table[i - 1][w - weight] + value,
                )

    # Recover the chosen items by walking the table backwards.
    chosen: list[Item] = []
    w: int = capacity
    for i in range(count, 0, -1):
        if table[i][w] != table[i - 1][w]:
            chosen.append(item_list[i - 1])
            w -= item_list[i - 1].weight
    chosen.reverse()

    return table[count][capacity], chosen
