
import math


class VEBTree:

    def __init__(self, universe_size):
        """
        Initialize a Van Emde Boas tree.

        Args:
            universe_size (int): Size of the universe; must be a power of 2 and > 0.

        Raises:
            TypeError: If universe_size is not an integer.
            ValueError: If universe_size <= 0 or not a power of 2.
        """
        if not isinstance(universe_size, int):
            raise TypeError("universe_size must be an integer.")
        if not universe_size > 0:
            raise ValueError("universe_size must be greater than 0.")
        if not (universe_size & (universe_size - 1)) == 0:
            raise ValueError("universe_size must be a power of 2.")

        self.u = universe_size
        self.min = None
        self.max = None

        if universe_size <= 2:
            self.summary = None
            self.cluster = None
        else:
            self.lower_sqrt = 2 ** (math.floor(math.log2(universe_size) / 2))
            self.upper_sqrt = 2 ** (math.ceil(math.log2(universe_size) / 2))

            self.summary = VEBTree(self.upper_sqrt)
            self.cluster = [VEBTree(self.lower_sqrt) for _ in range(self.upper_sqrt)]

    def _validate_key(self, x):
        """
        Check if x is within the universe range.

        Args:
            x (int): Element to validate.

        Raises:
            ValueError: If x is not in the range [0, u-1].
        """
        if not (0 <= x < self.u):
            raise ValueError(f"Key {x} out of universe range [0, {self.u - 1}]")

    def high(self, x):
        """
        Return the high part (cluster index) of element x.

        Args:
            x (int): Element to split.

        Returns:
            int: Cluster index corresponding to x.
        """
        return x // self.lower_sqrt

    def low(self, x):
        """
        Return the low part (position within cluster) of element x.

        Args:
            x (int): Element to split.

        Returns:
            int: Position within cluster corresponding to x.
        """
        return x % self.lower_sqrt

    def index(self, high, low):
        """
        Combine high and low parts to get original element.

        Args:
            high (int): Cluster index.
            low (int): Position within cluster.

        Returns:
            int: Original element corresponding to high and low.
        """
        return high * self.lower_sqrt + low

    def empty_insert(self, x):
        """
        Insert x into an empty vEB tree (sets min and max).

        Args:
            x (int): Element to insert.
        """
        self.min = self.max = x

    def insert(self, x):
        """
        Insert an element into the Van Emde Boas tree.

        Args:
            x (int): Element to insert; must be in the universe [0, u-1].

        Raises:
            ValueError: If x is outside the universe.
        """
        self._validate_key(x)
        if self.min is None:
            self.empty_insert(x)
            return

        if x < self.min:
            x, self.min = self.min, x

        if self.u > 2:
            high = self.high(x)
            low = self.low(x)

            if self.cluster[high].min is None:
                self.summary.insert(high)
                self.cluster[high].empty_insert(low)
            else:
                self.cluster[high].insert(low)

        if x > self.max:
            self.max = x

    def member(self, x):
        pass

    def successor(self, x):
        pass

    def delete(self, x):
        pass

    def minimum(self):
        pass

    def maximum(self):
        pass
