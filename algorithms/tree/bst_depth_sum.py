
import unittest

from bst import bst


def depth_sum(root, n):
    pass


def recur_depth_sum(root, n):
    pass


"""
    The tree is created for testing:

                    9
                 /      \
               6         12
              / \\       /   \
            3     8   10      15
                 /              \
                7                18

    depth_sum = 1*9 + 2*(6+12) + 3*(3+8+10+15) + 4*(7+18)

"""


class TestSuite(unittest.TestCase):
    def setUp(self):
        pass

    def test_depth_sum(self):
        pass


if __name__ == "__main__":
    unittest.main()
