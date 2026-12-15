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

while any(0 in row for row in sudoku):
    for i in range(9):
        updated = False
        for j in range(9):
            if not sudoku[i][j]:
                possible = one_to_nine.copy()
                for k in range(9):
                    # [0,j]~[8,j],[i,0]~[i,8]
                    possible.discard(sudoku[k, j])
                    possible.discard(sudoku[i, k])
                row1 = i // 3 * 3
                col1 = j // 3 * 3
                for row in range(3):
                    for col in range(3):
                        possible.discard(sudoku[row1 + row, col1 + col])
                if len(possible) == 1:
                    sudoku[i][j] = possible.pop()
                    updated = True
                    break
        if updated:
            break

print(sudoku)


