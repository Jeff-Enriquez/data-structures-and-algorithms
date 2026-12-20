# pylint: disable=invalid-name  # Module name fixed by existing file layout.
"""Binary tree inorder traversal implemented with Morris traversal.

Morris traversal visits each node in left subtree, root, right subtree order
without recursion or an explicit stack. It temporarily threads the right
pointer of each inorder predecessor to its successor and restores the tree
before returning, giving O(1) extra space.
"""

from __future__ import annotations

from data_structures_and_algorithms.binary_trees.TreeNode import TreeNode


def morris_inorder_traversal(root: TreeNode | None) -> None:
    """Print the inorder traversal of a binary tree.

    Args:
        root: The root node of the tree, or None for an empty tree.
    """
    current: TreeNode | None = root
    while current is not None:
        if current.left is None:
            print(current.val)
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
                print(current.val)
                current = current.right
