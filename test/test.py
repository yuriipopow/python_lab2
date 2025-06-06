import unittest
import heapq
from src.main import prim_mst

class TestPrimMST(unittest.TestCase):

    def test_triangle_graph(self):
        matrix = [
            [0, 1, 2],
            [1, 0, 3],
            [2, 3, 0]
        ]
        total_weight, mst = prim_mst(matrix)
        self.assertEqual(total_weight, 3)
        self.assertEqual(sorted(mst), sorted([(0, 1, 1), (0, 2, 2)]))

    def test_disconnected_graph(self):
        matrix = [
            [0, float('inf'), float('inf')],
            [float('inf'), 0, float('inf')],
            [float('inf'), float('inf'), 0]
        ]
        total_weight, mst = prim_mst(matrix)
        self.assertTrue(float('inf') in [total_weight] or len(mst) < len(matrix) - 1)

    def test_single_node(self):
        matrix = [
            [0]
        ]
        total_weight, mst = prim_mst(matrix)
        self.assertEqual(total_weight, 0)
        self.assertEqual(mst, [])

    def test_two_nodes(self):
        matrix = [
            [0, 4],
            [4, 0]
        ]
        total_weight, mst = prim_mst(matrix)
        self.assertEqual(total_weight, 4)
        self.assertEqual(mst, [(0, 1, 4)])

    def test_square_graph(self):
        # 0 -1- 1
        # |     |
        # 4     2
        # |     |
        # 3 -3- 2
        matrix = [
            [0, 1, float('inf'), 4],
            [1, 0, 2, float('inf')],
            [float('inf'), 2, 0, 3],
            [4, float('inf'), 3, 0]
        ]
        total_weight, mst = prim_mst(matrix)
        self.assertEqual(total_weight, 6)
        self.assertEqual(sorted(mst), sorted([(0, 1, 1), (1, 2, 2), (2, 3, 3)]))


if __name__ == '__main__':
    unittest.main()