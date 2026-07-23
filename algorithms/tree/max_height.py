
from __future__ import annotations

from collections import deque

from algorithms.tree.tree import TreeNode


def max_height(root: TreeNode | None) -> int:
    """Compute the maximum depth of a binary tree using iterative BFS.

    Args:
        root: The root of the binary tree.

    Returns:
        The maximum depth (number of levels) of the tree.

    Examples:
        >>> max_height(None)
        0
    """
    if root is None:
        return 0
    height = 0
    queue: deque[TreeNode] = deque([root])
    while queue:
        height += 1
        level: deque[TreeNode] = deque()
        while queue:
            node = queue.popleft()
            if node.left is not None:
                level.append(node.left)
            if node.right is not None:
                level.append(node.right)
        queue = level
    return height
