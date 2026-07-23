from __future__ import annotations


class Node:
    def __init__(self, data: int) -> None:
        self.data: int = data
        self.left: Node | None = None
        self.right: Node | None = None


class BST:
    def __init__(self) -> None:
        self.root: Node | None = None

    def get_root(self) -> Node | None:
        pass

    def size(self) -> int:
        pass

    def _recur_size(self, root: Node | None) -> int:
        pass

    def search(self, data: int) -> bool:
        """Return True if data exists in the tree. Complexity: O(log n) average."""
        return self._recur_search(self.root, data)

    def _recur_search(self, root: Node | None, data: int) -> bool:
        if root is None:
            return False
        if root.data == data:
            return True
        elif data > root.data:
            return self._recur_search(root.right, data)
        else:
            return self._recur_search(root.left, data)

    def insert(self, data: int) -> bool:
        """Insert data into the tree.

        Return False if data already exists.
        Complexity: O(log n) average.
        """
        if self.root:
            return self._recur_insert(self.root, data)
        else:
            self.root = Node(data)
            return True

    def _recur_insert(self, root: Node, data: int) -> bool:
        if root.data == data:
            return False
        elif data < root.data:
            if root.left:
                return self._recur_insert(root.left, data)
            else:
                root.left = Node(data)
                return True
        else:
            if root.right:
                return self._recur_insert(root.right, data)
            else:
                root.right = Node(data)
                return True

    def preorder(self, root: Node | None) -> list[int]:
        """Return list of node values in preorder (root, left, right)."""
        result: list[int] = []
        if root:
            result.append(root.data)
            result.extend(self.preorder(root.left))
            result.extend(self.preorder(root.right))
        return result

    def inorder(self, root: Node | None) -> list[int]:
        """Return list of node values in inorder (left, root, right)."""
        result: list[int] = []
        if root:
            result.extend(self.inorder(root.left))
            result.append(root.data)
            result.extend(self.inorder(root.right))
        return result

    def postorder(self, root: Node | None) -> list[int]:
        """Return list of node values in postorder (left, right, root)."""
        result: list[int] = []
        if root:
            result.extend(self.postorder(root.left))
            result.extend(self.postorder(root.right))
            result.append(root.data)
        return result
