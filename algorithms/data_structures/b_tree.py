
from __future__ import annotations


class Node:

    def __init__(self) -> None:
        self.keys: list = []
        self.children: list[Node] = []

    def __repr__(self) -> str:
        """Return a string representation of the node.

        Returns:
            A string showing the node's keys.
        """
        return f"<id_node: {self.keys}>"

    @property
    def is_leaf(self) -> bool:
        pass


class BTree:

    def __init__(self, t_val: int = 2) -> None:
        self.min_numbers_of_keys = t_val - 1
        self.max_number_of_keys = 2 * t_val - 1
        self.root = Node()

    def _split_child(self, parent: Node, child_index: int) -> None:
        pass

    def insert_key(self, key: int) -> None:
        pass

    def _insert_to_nonfull_node(self, node: Node, key: int) -> None:
        pass

    def find(self, key: int) -> bool:
        """Search for a key in the B-tree.

        Args:
            key: The key to search for.

        Returns:
            True if the key is found, False otherwise.

        Examples:
            >>> bt = BTree(2)
            >>> bt.insert_key(5)
            >>> bt.find(5)
            True
            >>> bt.find(3)
            False
        """
        current_node = self.root
        while True:
            i = len(current_node.keys) - 1
            while i >= 0 and current_node.keys[i] > key:
                i -= 1
            if i >= 0 and current_node.keys[i] == key:
                return True
            if current_node.is_leaf:
                return False
            current_node = current_node.children[i + 1]

    def remove_key(self, key: int) -> None:
        pass

    def _remove_key(self, node: Node, key: int) -> bool:
        pass

    def _repair_tree(self, node: Node, child_index: int) -> bool:
        pass

    def _rotate_left(self, parent_node: Node, child_index: int) -> None:
        pass

    def _rotate_right(self, parent_node: Node, child_index: int) -> None:
        pass

    def _merge(
        self, parent_node: Node, to_merge_index: int, transferred_child_index: int
    ) -> None:
        """Merge two child nodes and a parent key into a single node.

        Args:
            parent_node: The parent node.
            to_merge_index: Index of the child that receives the merged data.
            transferred_child_index: Index of the child being merged in.
        """
        from_merge_node = parent_node.children.pop(transferred_child_index)
        parent_key_to_merge = parent_node.keys.pop(to_merge_index)
        to_merge_node = parent_node.children[to_merge_index]
        to_merge_node.keys.append(parent_key_to_merge)
        to_merge_node.keys.extend(from_merge_node.keys)

        if not to_merge_node.is_leaf:
            to_merge_node.children.extend(from_merge_node.children)

        if parent_node == self.root and not parent_node.keys:
            self.root = to_merge_node

    def _remove_from_nonleaf_node(
        self, node: Node, key_index: int
    ) -> None:
        pass

    def _find_largest_and_delete_in_left_subtree(self, node: Node) -> int:
        pass

    def _find_largest_and_delete_in_right_subtree(self, node: Node) -> int:
        pass

    def traverse_tree(self) -> list:
        pass

    def _traverse_tree(self, node: Node, result: list) -> None:
        pass
