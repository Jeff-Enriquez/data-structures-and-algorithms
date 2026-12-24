"""Kahn's algorithm for cycle detection.

Kahn's algorithm repeatedly removes nodes that have no remaining incoming
edges. If every node is eventually removed, the graph is acyclic; if some
nodes remain, they are trapped inside one or more cycles.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable, Iterable, Mapping


def khans_algorithm(graph: Mapping[Hashable, Iterable[Hashable]]) -> bool:
    """Return whether a directed graph is acyclic using Kahn's algorithm.

    The graph is a mapping from each node to the nodes reachable from it
    (its successors). A node that appears only as a successor and not as a
    key is treated as a sink with no outgoing edges.

    Args:
        graph: Directed graph as a mapping of each node to an iterable of
            its successor nodes.

    Returns:
        ``True`` if the graph is acyclic (a DAG), ``False`` if it contains
        a cycle.
    """
    # Materialize successors so generator values can be iterated repeatedly.
    successors_map: dict[Hashable, list[Hashable]] = {
        node: list(successors) for node, successors in graph.items()
    }

    # Collect every node once, preserving first-appearance order. Sinks that
    # appear only as successors are included even if absent as keys.
    nodes: dict[Hashable, None] = {}
    for node, successors in successors_map.items():
        nodes.setdefault(node, None)
        for successor in successors:
            nodes.setdefault(successor, None)

    # Count incoming edges for every node.
    in_degree: dict[Hashable, int] = dict.fromkeys(nodes, 0)
    for successors in successors_map.values():
        for successor in successors:
            in_degree[successor] += 1

    # Seed the queue with nodes that have no incoming edges.
    queue: deque[Hashable] = deque(
        node for node in nodes if in_degree[node] == 0
    )

    processed = 0
    while queue:
        node = queue.popleft()
        processed += 1
        for successor in successors_map.get(node, ()):
            in_degree[successor] -= 1
            if in_degree[successor] == 0:
                queue.append(successor)

    # If not every node was removed, the leftovers form one or more cycles.
    return processed == len(nodes)
