import unittest
import sys
import os

# Додаємо директорію src до шляху пошуку модулів, щоб імпортувати labyrinth_solver
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from labirynth_solver import  find_shortest_path, read_labyrinth_from_file

class TestLabyrinthSolver(unittest.TestCase):

    def test_shortest_path_exists(self):
        """Тест для випадку, коли існує найкоротший шлях."""
        labyrinth = [
            [1, 1, 1, 1, 1, 0, 0, 1, 1, 1],
            [0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
            [0, 0, 1, 0, 1, 1, 1, 0, 0, 1],
            [1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
            [0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
            [1, 0, 1, 1, 1, 0, 0, 1, 1, 0],
            [0, 0, 0, 0, 1, 0, 0, 1, 0, 1],
            [0, 1, 1, 1, 1, 1, 1, 1, 0, 0],
            [1, 1, 1, 1, 1, 0, 0, 1, 1, 1],
            [0, 0, 1, 0, 0, 1, 1, 0, 0, 1],
        ]
        start = (0, 0)
        end = (7, 5)
        expected_distance = 12
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_no_path_blocked_by_walls(self):
        """Тест для випадку, коли шлях заблоковано стінами."""
        labyrinth = [
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1],
        ]
        start = (0, 0)
        end = (0, 2) # Немає шляху через (1, 0) або (1, 2)
        expected_distance = 2
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

        labyrinth2 = [
            [1, 0, 1],
            [0, 0, 0],
            [1, 0, 1],
        ]
        start2 = (0, 0)
        end2 = (2, 2) # Повністю заблоковано
        expected_distance2 = -1
        self.assertEqual(find_shortest_path(labyrinth2, start2, end2), expected_distance2)


    def test_start_on_wall(self):
        """Тест для випадку, коли початкова точка на стіні ('0')."""
        labyrinth = [
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1],
        ]
        start = (1, 1)
        end = (0, 0)
        expected_distance = -1
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_end_on_wall(self):
        """Тест для випадку, коли кінцева точка на стіні ('0')."""
        labyrinth = [
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1],
        ]
        start = (0, 0)
        end = (1, 1)
        expected_distance = -1
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_start_equals_end(self):
        """Тест для випадку, коли початкова і кінцева точки співпадають."""
        labyrinth = [
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1],
        ]
        start = (0, 0)
        end = (0, 0)
        expected_distance = 0
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_start_equals_end_on_wall(self):
        """Тест для випадку, коли початкова і кінцева точки співпадають і знаходяться на стіні."""
        labyrinth = [
            [1, 1, 1],
            [1, 0, 1],
            [1, 1, 1],
        ]
        start = (1, 1)
        end = (1, 1)
        expected_distance = -1 # Або 0, залежно від інтерпретації "шляху" з точки на стіні.
                               # Логічніше -1, бо з неї неможливо почати рух.
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_single_cell_labyrinth(self):
        """Тест для лабіринту з однієї клітини."""
        labyrinth = [[1]]
        start = (0, 0)
        end = (0, 0)
        expected_distance = 0
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

        labyrinth2 = [[0]]
        start2 = (0, 0)
        end2 = (0, 0)
        expected_distance2 = -1
        self.assertEqual(find_shortest_path(labyrinth2, start2, end2), expected_distance2)


    def test_labyrinth_with_no_pathable_cells(self):
        """Тест для лабіринту без прохідних клітин."""
        labyrinth = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0],
        ]
        start = (0, 0)
        end = (2, 2)
        expected_distance = -1
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_large_straight_path(self):
        """Тест для великого лабіринту з простим прямим шляхом."""
        labyrinth = [[1] * 100 for _ in range(1)]
        start = (0, 0)
        end = (0, 99)
        expected_distance = 99
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

    def test_start_or_end_out_of_bounds(self):
        """Тест для випадку, коли початкова або кінцева точка поза межами."""
        labyrinth = [
            [1, 1],
            [1, 1]
        ]
        start = (0, 0)
        end = (2, 2) # Поза межами
        expected_distance = -1
        self.assertEqual(find_shortest_path(labyrinth, start, end), expected_distance)

        start2 = (-1, 0) # Поза межами
        end2 = (1, 1)
        expected_distance2 = -1
        self.assertEqual(find_shortest_path(labyrinth, start2, end2), expected_distance2)




# Цей блок дозволяє запускати тести безпосередньо з файлу
if __name__ == "__main__":
    unittest.main()