import collections
import sys

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def read_labyrinth_from_file(filename):
    with open(filename, "r") as f:
        start_line = f.readline().strip().split("#")[0].strip()
        start_row, start_col = map(int, start_line.split(","))
        start_point = (start_row, start_col)

        end_line = f.readline().strip().split("#")[0].strip()
        end_row, end_col = map(int, end_line.split(","))
        end_point = (end_row, end_col)

        dim_line = f.readline().strip().split("#")[0].strip()
        rows, cols = map(int, dim_line.split(","))
        labyrinth = []
        for _ in range(rows):
            line = f.readline().strip()
            row_data = [
                int(x) for x in line.replace("[", "").replace("]", "").split() if x
            ]
            labyrinth.append(row_data)
    return start_point, end_point, labyrinth


def reconstruct_path(came_from, end):
    path = []
    current = end
    while current in came_from:
        path.append(current)
        current = came_from[current]
    path.append(current)
    path.reverse()
    return path


def find_shortest_path(labyrinth, start, end):
    rows = len(labyrinth)
    if rows == 0:
        return -1, []

    cols = len(labyrinth[0])
    start_row, start_col = start
    end_row, end_col = end

    if not (0 <= start_row < rows and 0 <= start_col < cols) or \
       not (0 <= end_row < rows and 0 <= end_col < cols):
        return -1, []

    if labyrinth[start_row][start_col] == 0 or labyrinth[end_row][end_col] == 0:
        return -1, []

    if start == end:
        return 0, [start]

    queue = collections.deque([(start_row, start_col)])
    visited = set()
    visited.add((start_row, start_col))
    came_from = {}

    while queue:
        for _ in range(len(queue)):
            current_row, current_col = queue.popleft()

            if (current_row, current_col) == (end_row, end_col):
                path = reconstruct_path(came_from, (end_row, end_col))
                return len(path) - 1, path

            for dr, dc in DIRECTIONS:
                next_row, next_col = current_row + dr, current_col + dc
                next_pos = (next_row, next_col)

                if 0 <= next_row < rows and 0 <= next_col < cols:
                    if next_pos not in visited and labyrinth[next_row][next_col] == 1:
                        visited.add(next_pos)
                        came_from[next_pos] = (current_row, current_col)
                        queue.append(next_pos)

    return -1, []


if __name__ == "__main__":
    input_file = "../input.txt"
    output_file = "../output.txt"

    data = read_labyrinth_from_file(input_file)

    if data:
        start_point, end_point, labyrinth_data = data
        shortest_distance, path = find_shortest_path(
            labyrinth_data, start_point, end_point
        )

        with open(output_file, "w") as f:
            f.write(f"{shortest_distance}\n")
            for coord in path:
                f.write(f"{coord}\n")

        print(f"Shortest path distance written to '{output_file}'. Result: {shortest_distance}")
        print("Full path:")
        for step in path:
            print(step)
    else:
        print("Failed to read input data.")