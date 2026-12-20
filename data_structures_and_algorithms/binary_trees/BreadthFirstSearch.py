# pylint: disable=invalid-name  # Module name fixed by existing file layout.
"""Binary tree breadth-first search implemented iteratively.

Breadth-first search visits nodes level by level, left to right within each
level, using a queue.
"""

from __future__ import annotations

from collections import deque

from data_structures_and_algorithms.binary_trees.TreeNode import TreeNode

def largest_value_in_each_level(root: TreeNode | None) -> list[int]:
    """Return the largest value from each level of the tree.

    This shows how to iterate one level at a time using the level-size
    snapshot pattern with a queue.

    Args:
        root: The root node of the tree, or None for an empty tree.

    Returns:
        A list containing the largest value from each level of the tree.
    """
    if not root:
        return []

    deq: deque[TreeNode] = deque([root])
    result: list[int] = []
    while deq:
        largest_value: int = deq[0].val
        for _ in range(len(deq)):
            node: TreeNode = deq.popleft()
            largest_value = max(largest_value, node.val)
            if node.left:
                deq.append(node.left)
            if node.right:
                deq.append(node.right)
        result.append(largest_value)
    return result

def breadth_first_search(root: TreeNode | None) -> list[int]:
    """Return the breadth-first traversal of a binary tree as a list of values.

    Args:
        root: The root node of the tree, or None for an empty tree.

    Returns:
        A list of node values in level-by-level order.
    """
    if root is None:
        return []

    deq: deque[TreeNode] = deque([root])
    result: list[int] = []
    while deq:
        node = deq.popleft()
        result.append(node.val)
        if node.left is not None:
            deq.append(node.left)
        if node.right is not None:
            deq.append(node.right)

    return result
