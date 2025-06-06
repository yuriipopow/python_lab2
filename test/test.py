import  unittest
from src.main import find_min_square_board_size

class TestMinSquareBoardSize(unittest.TestCase):
    def test_small_cases(self):
        self.assertEqual(find_min_square_board_size(10, 2, 3), 9)
        self.assertEqual(find_min_square_board_size(2, 1000000000, 999999999), 1999999998)
        self.assertEqual(find_min_square_board_size(4, 1, 1), 2)

    def test_large_cases(self):
        self.assertEqual(find_min_square_board_size(1000000, 2, 2), 2000)
        self.assertEqual(find_min_square_board_size(1000000000, 1, 1), 31623)

    def test_edge_cases(self):
        self.assertEqual(find_min_square_board_size(1, 1, 1), 1)
        self.assertEqual(find_min_square_board_size(1, 1000000000, 1000000000), 1000000000)


if __name__ == "__main__":
    unittest.main()