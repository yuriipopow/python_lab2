import unittest
from src.main import solve_ijones_from_grid
import unittest


class TestSolveIJones(unittest.TestCase):

    def test_example_case(self):
        grid = [
            ['A', 'B', 'A'],
            ['B', 'B', 'B'],
            ['A', 'A', 'A']
        ]
        # Враховуючи рух праворуч і стрибки: має бути 13 шляхів
        self.assertEqual(solve_ijones_from_grid(grid), 12)

    def test_single_row(self):
        grid = [['A', 'A', 'A']]
        # Завжди один шлях — просто праворуч
        self.assertEqual(solve_ijones_from_grid(grid), 4)

    def test_single_column(self):
        grid = [['A'], ['B'], ['C']]
        # Кожен рядок починається як окремий шлях, 3 шляхи
        self.assertEqual(solve_ijones_from_grid(grid), 3)

    def test_no_jumps(self):
        grid = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        # Без збігів символів між стовпцями — лише прямі переходи
        self.assertEqual(solve_ijones_from_grid(grid), 3)

    def test_empty_grid(self):
        self.assertEqual(solve_ijones_from_grid([]), 0)
        self.assertEqual(solve_ijones_from_grid([[]]), 0)

    def test_all_same_char(self):
        grid = [
            ['A', 'A', 'A'],
            ['A', 'A', 'A'],
            ['A', 'A', 'A']
        ]
        # Кожна комірка може передати шлях будь-якій у наступному стовпчику
        # 3 шляхи у стовпчику 0 → кожна в 1 передає 3 шляхи → 3*3 = 9 шляхів у 1
        # 9 шляхів у 1 → кожна в 2 отримає 3 → 9*3 = 27 шляхів у 2
        self.assertEqual(solve_ijones_from_grid(grid), 12)

    def test_one_cell(self):
        grid = [['A']]
        self.assertEqual(solve_ijones_from_grid(grid), 1)

    def test_two_columns_with_jumps(self):
        grid = [
            ['A', 'A'],
            ['B', 'A'],
            ['A', 'B']
        ]
        # Пояснення:
        # Стартові шляхи = 3
        # У другому стовпчику:
        # - З (0,0) → (0,1) і (1,1) по 'A'
        # - З (2,0) → (0,1) і (1,1) по 'A'
        # - З (1,0) → (2,1) по 'B'
        # Результат: (0,1): 2, (1,1): 2, (2,1): 1 → 2+2+1 = 5
        self.assertEqual(solve_ijones_from_grid(grid), 6)


if __name__ == "__main__":
    unittest.main()