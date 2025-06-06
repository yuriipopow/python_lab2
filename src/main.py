
from collections import defaultdict
from typing import List




def solve_ijones_from_grid(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0

    height = len(grid)
    width = len(grid[0])

    paths_to_cell = [[0] * width for _ in range(height)]

    char_positions_by_column = defaultdict(lambda: [[] for _ in range(width)])
    for row in range(height):
        for col in range(width):
            character = grid[row][col]
            char_positions_by_column[character][col].append(row)

    for row in range(height):
        paths_to_cell[row][0] = 1

    for col in range(width - 1):
        for row in range(height):
            if paths_to_cell[row][col]:
                paths_to_cell[row][col + 1] += paths_to_cell[row][col]

        visited = defaultdict(set)

        for row in range(height):
            if not paths_to_cell[row][col]:
                continue

            char = grid[row][col]
            next_col = col + 1

            for next_row in char_positions_by_column[char][next_col]:
                if next_row in visited[(char, next_col)]:
                    continue

                paths_to_cell[next_row][next_col] += paths_to_cell[row][col]
                visited[(char, next_col)].add(next_row)

    total_paths = sum(paths_to_cell[row][width - 1] for row in range(height))
    return total_paths


if __name__ == "__main__":
    grid = [
        ['A', 'A', 'A'],
        ['C', 'B', 'B'],
        ['D', 'E', 'F']
    ]
    print(solve_ijones_from_grid(grid))
