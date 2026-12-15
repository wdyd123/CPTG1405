# Prompts the user to rank the four directions—⬆ (North), ⮕ (East),
# ⬇ (South) and ⬅ (West)—from most preferred to least preferred.
#
# Searches for a path from a given start point to a given endpoint.
# The path can move only through stars in the grid and cannot visit the
# same point more than once.
#
# At each point, the search tries the directions in the user's preference
# order. It chooses the first direction that can lead to the endpoint.
# If a direction leads to a dead end, the search backtracks and tries the
# next direction. The same preference order is used at every point.
#
# This search returns the first path it finds according to those
# preferences; it does not necessarily find the shortest path.
#
# If a path exists, the program displays the grid and the path:
# - the endpoint is shown as a red circle;
# - North moves are shown as yellow squares;
# - East moves are shown as brown squares;
# - South moves are shown as green squares;
# - West moves are shown as purple squares;
# - points not on the path are shown as black or white squares,
#   depending on whether they contain a star.
#
# The program also outputs the path length, counted as the number of
# points on the path, including the start and endpoint.


from random import seed, randrange
from collections import defaultdict
import sys


dim = 10

dircs = {
    '⬆':[-1,0], 
    '⮕':[0,1], 
    '⬇':[1,0], 
    '⬅':[0,-1]
}

RIGHT = 2
LEFT = 3
UP = 4
DOWN = 5


dircs2 = {
    '⬆': UP, 
    '⮕': RIGHT, 
    '⬇': DOWN, 
    '⬅': LEFT
}

symbols = {
    UP: '🟨',
    RIGHT: '🟫',
    DOWN: '🟩',
    LEFT: '🟪',
    0: '⬛',
    1: '⬜',
    6: '🔴'
}

def display_grid():
    print('   ', '-' * (2 * dim + 1))
    for i in range(dim):
        print('   |', ' '.join('*' if grid[i][j] else ' '
                                  for j in range(dim)
                              ), end = ' |\n'
             )
    print('   ', '-' * (2 * dim + 1))

def out_of_border(x, y):
    if (
        x < 0
        or y < 0
        or x > dim - 1
        or y > dim - 1
    ):
        return True
    return False

def dfs(this, mark_grid, path):

    path.append(this)
    mark_grid[this[0]][this[1]] = 1

    if this == end:
        return True

    for i in direction_preferences:
        next_x = this[0] + dircs[i][0]
        next_y = this[1] + dircs[i][1]
        if (
            not out_of_border(next_x, next_y)
            and not mark_grid[next_x][next_y] 
            and grid[next_x][next_y]
          ):
            grid[this[0]][this[1]] = dircs2[i]
            if dfs([next_x, next_y], mark_grid, path):
                return True
            grid[this[0]][this[1]] = 1

    path.pop()
    return False

def connect(start, end):
    if not grid[start[0]][start[1]]:
        print('There is no path joining both points.')
        return


    path = []

    mark_grid = [[0 for _ in range(dim)]
             for _ in range(dim)
       ]
    if dfs(start, mark_grid, path):
        grid[end[0]][end[1]] = 6
        print(f'There is a path joining both points, of length {len(path)}:')
        # result = ['   ' + ''.join([symbols[j] for j in i]) for i in grid]
        result = []
        for i in grid:
            temp = '   '
            for j in i:
                temp += symbols[j]
            result.append(temp)
        print('\n'.join(result))
        return

    print('There is no path joining both points.')
    return


    # REPLACE PASS ABOVE WITH YOUR CODE

# POSSIBLY DEFINE OTHER FUNCTIONS

try: 
    for_seed, density, dim = (int(x)
                                  for x in input('Enter three integers, '
                                                 'the second and third ones '
                                                 'being strictly positive: '
                                                ).split()
                             )
    if density <= 0 or dim <= 0:
        raise ValueError
except ValueError:
    print('Incorrect input, giving up.')
    sys.exit()

try: 
    start = [int(x) for x in input('Enter coordinates '
                                   'of start point:'
                                  ).split()
            ]
    if len(start) != 2 or not (0 <= start[0] < dim)\
                       or not (0 <= start[1] < dim):
        raise ValueError
except ValueError:
    print('Incorrect input, giving up.')
    sys.exit()

try: 
    end = [int(x) for x in input('Enter coordinates '
                                 'of end point:'
                                ).split()
          ]
    if len(end) != 2 or not (0 <= end[0] < dim)\
                       or not (0 <= end[1] < dim):
        raise ValueError
except ValueError:
    print('Incorrect input, giving up.')
    sys.exit()


direction_preferences = input('Input the 4 directions, from most '
                              'preferred to least preferred:'
                             )
if set(direction_preferences) != {'⬆', '⮕', '⬇', '⬅'}:
    print('Incorrect input, giving up.')
    sys.exit()


seed(for_seed)
grid = [[int(randrange(density) != 0) for _ in range(dim)]
             for _ in range(dim)
       ]


print('Here is the grid that has been generated:')
display_grid()
print()
connect(start, end)

