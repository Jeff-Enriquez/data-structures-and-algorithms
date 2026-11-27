"""Aho-Corasick string searching algorithm.

This module implements the Aho-Corasick algorithm, which finds every
occurrence of any pattern from a fixed set within a text in linear time. It
builds a trie of the patterns, augments it with failure links (the analogue
of the KMP prefix function), and merges each node's suffix matches into its
output.
"""

from __future__ import annotations

import collections
from collections.abc import Sequence


class _Node:  # pylint: disable=too-few-public-methods
    """A single node in the Aho-Corasick trie (a plain data holder)."""

    def __init__(self):
        self.children: dict[str, _Node] = {}
        self.fail: _Node = self
        self.output: list[str] = []


class AhoCorasick:  # pylint: disable=too-few-public-methods
    """An Aho-Corasick automaton for matching a fixed set of patterns.

    The automaton is built once and may then be reused to search any number
    of texts. Empty patterns are ignored.

    Usage:
        matcher = AhoCorasick(['ab', 'a'])
        matcher.search('aba')  # [(0, 'a'), (0, 'ab'), (2, 'a')]
    """

    def __init__(self, patterns: Sequence[str]):
        self._root = _Node()
        for pattern in patterns:
            if pattern:
                self._insert(pattern)
        self._build_failure_links()

    def _insert(self, pattern: str) -> None:
        """Insert ``pattern`` into the trie."""
        node: _Node = self._root
        for char in pattern:
            if char not in node.children:
                node.children[char] = _Node()
            node = node.children[char]
        node.output.append(pattern)

    def _build_failure_links(self) -> None:
        """Compute failure links and merged outputs via breadth-first search."""
        queue: collections.deque[_Node] = collections.deque()
        for child in self._root.children.values():
            child.fail = self._root
            queue.append(child)

        while queue:
            node: _Node = queue.popleft()
            for char, child in node.children.items():
                queue.append(child)
                fail: _Node = node.fail
                while fail is not self._root and char not in fail.children:
                    fail = fail.fail
                child.fail = fail.children.get(char, self._root)
                child.output.extend(child.fail.output)

    def search(self, text: str) -> list[tuple[int, str]]:
        """Return every occurrence of a pattern within ``text``.

        Args:
            text: The text to search within.

        Returns:
            A list of ``(start_index, pattern)`` tuples, one per occurrence,
            ordered by the position at which each match ends. Patterns that
            overlap at the same position are reported in suffix order.
        """
        matches: list[tuple[int, str]] = []
        node: _Node = self._root
        for index, char in enumerate(text):
            while node is not self._root and char not in node.children:
                node = node.fail
            node = node.children.get(char, self._root)
            if node.output:
                for pattern in node.output:
                    matches.append((index - len(pattern) + 1, pattern))
        return matches
