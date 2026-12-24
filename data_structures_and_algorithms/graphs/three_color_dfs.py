# pylint: disable=duplicate-code  # Input normalization shared with khans_algorithm.
"""Depth-first cycle detection with three-color DFS.

A three-color DFS labels each node as white (unvisited), gray (currently
on the active DFS path), or black (fully processed). Reaching a gray node
from a gray node is a back edge, which proves the graph contains a cycle.
"""

from __future__ import annotations

from collections.abc import Hashable, Iterable, Mapping

WHITE = 0  # Unvisited.
GRAY = 1  # On the active DFS path (in progress).
BLACK = 2  # Fully processed.


def three_color_dfs(graph: Mapping[Hashable, Iterable[Hashable]]) -> bool:
    """Return whether a directed graph is acyclic using three-color DFS.

    The graph is a mapping from each node to the nodes reachable from it
    (its successors). A node that appears only as a successor and not as a
    key is treated as a sink with no outgoing edges.

    Args:
        graph: Directed graph as a mapping of each node to an iterable of
            its successor nodes.

    Returns:
        ``True`` if the graph is acyclic (a DAG), ``False`` if it contains
        a cycle. A cycle is reported as soon as a back edge is found.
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

    color: dict[Hashable, int] = dict.fromkeys(nodes, WHITE)

    for start in nodes:
        if color[start] != WHITE:
            continue

        # Stack entries are ``(node, expanded)``. ``expanded`` is True once
        # the node's successors have all been explored, and it is finished.
        stack: list[tuple[Hashable, bool]] = [(start, False)]
        while stack:
            node, expanded = stack.pop()
            if expanded:
                color[node] = BLACK
                continue
            if color[node] == BLACK:
                continue
            color[node] = GRAY
            stack.append((node, True))
            for successor in successors_map.get(node, ()):
                if color[successor] == GRAY:
                    return False
                if color[successor] == WHITE:
                    stack.append((successor, False))

    return True
