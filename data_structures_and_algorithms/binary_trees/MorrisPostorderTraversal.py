# pylint: disable=invalid-name  # Module name fixed by existing file layout.
# pylint: disable=duplicate-code  # Classic traversal variants share structure.
"""Binary tree postorder traversal implemented with Morris traversal.

Morris traversal visits each node in left subtree, right subtree, root order
without recursion or an explicit stack. A dummy node is threaded to the root,
and each completed left subtree is emitted by temporarily reversing its right
spine. The tree is restored before returning, giving O(1) extra space.
"""

from __future__ import annotations

from data_structures_and_algorithms.binary_trees.TreeNode import TreeNode


def morris_postorder_traversal(root: TreeNode | None) -> None:
    """Print the postorder traversal of a binary tree.

    Args:
        root: The root node of the tree, or None for an empty tree.
    """
    dummy = TreeNode(0)
    dummy.left = root
    current: TreeNode | None = dummy
    while current is not None:
        if current.left is None:
            current = current.right
        else:
            predecessor: TreeNode = current.left
            while predecessor.right is not None and predecessor.right is not current:
                predecessor = predecessor.right

            if predecessor.right is None:
                predecessor.right = current
                current = current.left
            else:
                predecessor.right = None
                _print_path_reversed(current.left)
                current = current.right


def _print_path_reversed(start: TreeNode) -> None:
    """Print the right spine from ``start`` in reverse order.

    The right spine is reversed in place, traversed to print its values, then
    reversed back so the original tree structure is fully restored.

    Args:
        start: The head of the right spine to print.
    """
    prev: TreeNode | None = None
    current: TreeNode | None = start
    while current is not None:
        nxt = current.right
        current.right = prev
        prev = current
        current = nxt

    head = prev
    current = head
    while current is not None:
        print(current.val)
        current = current.right

    prev = None
    current = head
    while current is not None:
        nxt = current.right
        current.right = prev
        prev = current
        current = nxt
