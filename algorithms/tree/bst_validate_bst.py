
from algorithms.common.tree_node import TreeNode


def validate_bst(node):
    pass


if __name__ == "__main__":
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.right.left = TreeNode(12)
    root.right.right = TreeNode(20)

    """
          10
         /  \
        5    15
            /  \
           12   20
    """

    is_bst, _, _ = validate_bst(root)
    print(f"The tree is a valid BST: {is_bst}")
