import numpy as np


sudoku = np.array([
    [0, 0, 9, 7, 2, 1, 3, 8, 6],
    [8, 0, 0, 3, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 9, 0, 7, 0, 4],
    [4, 0, 0, 0, 3, 0, 0, 0, 9],
    [6, 0, 0, 4, 0, 2, 0, 0, 7],
    [3, 0, 0, 0, 8, 0, 0, 0, 5],
    [7, 0, 3, 0, 4, 0, 6, 0, 0],
    [0, 0, 0, 0, 0, 3, 0, 0, 8],
    [9, 8, 4, 1, 6, 5, 2, 0, 0]])

one_to_nine = set(range(1, 10))













def update_grid(grid, p):
    size = len(grid)
    for row in range(size):
        for col in range(size):
            if grid[row][col] == 0 and np.size(p[row,col]) == 1:
                grid[row][col] = p[row, col][0]
    return grid


def build_candidates(grid):
    size = len(grid)
    box_size = int(np.sqrt(size))
    candidates = np.empty((size, size), dtype=object)

    for row in range(size):
        for col in range(size):
            if grid[row][col] != 0:
                candidates[row, col] = np.array([])
                continue

            box_row = (row // box_size) * box_size
            box_col = (col // box_size) * box_size
            used = set(grid[row, :]) | set(grid[:, col])
            used |= set(grid[box_row:box_row + box_size,
                             box_col:box_col + box_size].flat)
            candidates[row, col] = np.array(sorted(one_to_nine - used))

    return candidates


p = build_candidates(sudoku)
update_grid(sudoku, p)