

class Fenwick_Tree:  # noqa: N801
    def __init__(self, freq):
        self.arr = freq
        self.n = len(freq)

    def get_sum(self, bit_tree, i):
        pass

    def update_bit(self, bit_tree, i, v):
        """
        Updates a node in Binary Index Tree (bit_tree) at
        given index in bit_tree. The given value 'val' is
        added to bit_tree[i] and all of its ancestors in tree.
        """

        i += 1

        while i <= self.n:
            bit_tree[i] += v

            i += i & (-i)

    def construct(self):
        pass
