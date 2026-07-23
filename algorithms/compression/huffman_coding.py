
from __future__ import annotations

import heapq
from collections import defaultdict, deque


class Node:

    def __init__(
        self,
        frequency: int = 0,
        sign: int | None = None,
        left: Node | None = None,
        right: Node | None = None,
    ) -> None:
        self.frequency = frequency
        self.sign = sign
        self.left = left
        self.right = right

    def __lt__(self, other: Node) -> bool:
        return self.frequency < other.frequency

    def __gt__(self, other: Node) -> bool:
        return self.frequency > other.frequency

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Node):
            return NotImplemented
        return self.frequency == other.frequency

    def __str__(self) -> str:
        return f"<ch: {self.sign}: {self.frequency}>"

    def __repr__(self) -> str:
        return f"<ch: {self.sign}: {self.frequency}>"


class HuffmanReader:

    def __init__(self, file: object) -> None:
        self.file = file
        self.buffer: list[str] = []
        self.is_last_byte: bool = False

    def get_number_of_additional_bits_in_the_last_byte(self) -> int:
        pass

    def load_tree(self) -> Node:
        pass

    def _fill_tree(self, leaves_queue: deque[Node]) -> None:
        pass

    def _load_byte(self, buff_limit: int = 8) -> bool:
        """Load the next byte into the buffer if needed.

        Args:
            buff_limit: Minimum buffer size before loading.

        Returns:
            True if enough bits are available for reading.
        """
        if len(self.buffer) <= buff_limit:
            byte = self.file.read(1)
            if not byte:
                return False
            integer = int.from_bytes(byte, "big")
            self.buffer.extend(list(f"{integer:08b}"))
        return True

    def get_bit(self, buff_limit: int = 8) -> str | int:
        """Read a single bit from the buffer.

        Args:
            buff_limit: Minimum buffer size before loading.

        Returns:
            A '0' or '1' character, or -1 if at end of file.
        """
        if self._load_byte(buff_limit):
            return self.buffer.pop(0)
        return -1

    def get_byte(self) -> str | int:
        pass


class HuffmanWriter:

    def __init__(self, file: object) -> None:
        self.file = file
        self.buffer: str = ""
        self.saved_bits: int = 0

    def write_char(self, char: str) -> None:
        pass

    def write_int(self, num: int) -> None:
        pass

    def write_bits(self, bits: str) -> None:
        pass

    def save_tree(self, tree: Node) -> None:
        pass

    def _save_information_about_additional_bits(self, additional_bits: int) -> None:
        pass

    def close(self) -> None:
        pass


class TreeFinder:

    def __init__(self, tree: Node) -> None:
        self.root = tree
        self.current_node = tree
        self.found: int | str | None = None

    def find(self, bit: str) -> bool:
        """Advance one step in the tree and check for a decoded symbol.

        Args:
            bit: '0' for left, '1' for right.

        Returns:
            True if a symbol was found at the current node.
        """
        if bit == "0":
            self.current_node = self.current_node.left
        elif bit == "1":
            self.current_node = self.current_node.right
        else:
            self._reset()
            return True

        if self.current_node.sign is not None:
            self._reset(self.current_node.sign)
            return True
        return False

    def _reset(self, found: int | str = "") -> None:
        """Reset traversal to the root after finding a symbol.

        Args:
            found: The decoded symbol value.
        """
        self.found = found
        self.current_node = self.root


class HuffmanCoding:

    def __init__(self) -> None:
        pass

    @staticmethod
    def decode_file(file_in_name: str, file_out_name: str) -> None:
        pass

    @staticmethod
    def _decode_and_write_signs_to_file(
        file: object,
        reader: HuffmanReader,
        tree: Node,
        additional_bits: int,
    ) -> None:
        pass

    @staticmethod
    def encode_file(file_in_name: str, file_out_name: str) -> None:
        pass

    @staticmethod
    def _encode_and_write_signs_to_file(
        file: object, writer: HuffmanWriter, codes: dict[int, str]
    ) -> None:
        pass

    @staticmethod
    def _get_char_frequency(file: object) -> dict[int, int]:
        pass

    @staticmethod
    def _generate_codes(tree: Node) -> dict[int, str]:
        pass

    @staticmethod
    def _create_tree(signs_frequency: dict[int, int]) -> Node:
        pass

    @staticmethod
    def _go_through_tree_and_create_codes(
        tree: Node, code: str, dict_codes: dict[int, str]
    ) -> None:
        pass
