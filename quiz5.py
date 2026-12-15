# Identifies in a grid the rhombuses (of any size)
# that are not included in any other rhombus.
#
# This is a rhombus of size 1:
#        *
#      *   *
#        *
#
# This is a rhombus of size 2:
#        *
#      *   *
#    *       *
#      *   *
#        *


from collections import defaultdict
from random import seed, randrange
import sys


def display_grid():
    print('  ', '-' * (2 * dim + 3))
    for row in grid:
        print('   |', *row, '|')
    print('  ', '-' * (2 * dim + 3))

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
seed(for_seed)
grid = [['*' if randrange(density) != 0 else ' ' for _ in range(dim)]
            for _ in range(dim)
       ]
print('Here is the grid that has been generated:')
display_grid()

results = defaultdict(list)

max_size = dim if dim % 2 == 1 else dim - 1
dy = dx = (max_size - 1) // 2



def check(i, j, size):
    for r_size in range(size + 1, max(results) + 2):
        inf_size = r_size + 1 - size
        for row, col in results.get(r_size - 1, []):
            for ddx in range(inf_size):
                if i == row + ddx and j >= col - ddx and  j <= col + ddx\
                    or i == row + 2 * (inf_size - 1) - ddx and j >= col - ddx and  j <= col + ddx:
                    return False
                
    return True
    # INSERT YOUR CODE HERE

if dim > 2:
    for rho_size in range (dx + 1, 1, -1):
        for row in range(dim + 2 - 2 * rho_size):
            for col in range(rho_size - 1, dim - (rho_size - 1)):
                is_rhombus = True
                for ddx in range(rho_size):
                    if not(grid[row + ddx][col - ddx] == grid[row + ddx][col + ddx] == '*' and\
                        grid[row + 2 * (rho_size - 1) - ddx][col - ddx] == grid[row + 2 * (rho_size - 1) - ddx][col + ddx] == '*'):
                        is_rhombus = False
                        break
                if not is_rhombus:
                    continue
                if not results or check(row, col, rho_size):
                    results[rho_size - 1].append((row, col))


print('Here are the rhombuses that are not included in any other:')
for size in sorted(results):
    print(f'Of size {size}:')
    for (i, j) in results[size]:
        print(f'  - with top vertex at location ({i}, {j})')
