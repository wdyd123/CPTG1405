# Implements a function that takes as argument a string
# consisting of arrows pointing North, East, South or West.
#
# Following the provided directions,
# - if the exploration gets back to the starting point, then this
#   common location will be represented by a black circle;
# - otherwise, the starting point will be represented by a blue circle
#   and the final destination by a red circle.

# All other visited locations will be represented by a square, of colour:
# - yellow if visited exactly once, 6 times, 11 times, 16 times...
# - orange if visited exactly twice, 7 times, 12 times, 17 times...
# - brown if visited exactly trice, 8 times, 13 times, 18 times...
# - green if visited exactly 4 times, 9 times, 14 times, 19 times...
# - purple if visited exactly 5 times, 10 times, 15 times, 20 times...

# The explored area is displayed within the smallest rectangle in
# which it fits; all unvisited locations within that rectangle are
# represented by white squares.
#
# The code points of the arrows involved in this quiz are:
# 11013, 11014, 11015, 11157 
# The code points of the characters involved in this quiz are:
# 9899, 11036, 128308, 128309, 128999, 129000, 129001, 129002, 129003

MOVES = {
    chr(11014): (0, 1),
    chr(11015): (0, -1),
    chr(11013): (-1, 0),
    chr(11157): (1, 0)
}


BLACK_CIRCLE = '\N{MEDIUM BLACK CIRCLE}'
BLUE_CIRCLE = '\N{LARGE BLUE CIRCLE}'
RED_CIRCLE = '\N{LARGE RED CIRCLE}'

squares = ['\N{LARGE PURPLE SQUARE}', '\N{LARGE YELLOW SQUARE}', '\N{LARGE ORANGE SQUARE}', '\N{LARGE BROWN SQUARE}', \
           '\N{LARGE GREEN SQUARE}']

WHITE_SQUARE = '\N{WHITE LARGE SQUARE}'

def move_by_step(ite, x, y, points):

    x += MOVES[ite][0]
    y += MOVES[ite][1]

    if (x, y) in points:
        points[(x, y)] += 1
    else:
        points[(x, y)] = 1

    return x, y

def print_grid(x, y, max_x, min_x, max_y, min_y, points):
    is_round = (x, y) == (0, 0)
    for j in range(max_y, min_y - 1, -1):
            for i in range(min_x, max_x + 1):
                if (i, j) == (0, 0):
                    if is_round:
                        print(BLACK_CIRCLE, end = '')
                    else:
                        print(BLUE_CIRCLE, end = '')
                    continue
                if (i, j) == (x, y):
                    print(RED_CIRCLE, end = '')
                    continue
                if (i, j) in points:
                    print(squares[points[(i, j)] % 5], end = '')
                else:
                    print(WHITE_SQUARE, end = '')
            print()
        
def explore_this_way(directions):
    points = {
        (0, 0): 1
    }
    x = 0
    y = 0
    for ite in directions:
        x, y = move_by_step(ite, x, y, points)

    max_x = max(x[0] for x in points)
    min_x = min(x[0] for x in points)
    max_y = max(y[1] for y in points)
    min_y = min(y[1] for y in points)


    print_grid(x, y, max_x, min_x, max_y, min_y, points)

explore_this_way('')
print()
explore_this_way('⬆')
print('⬆')
explore_this_way('⬆' + '⮕' * 3)
print('⬆' + '⮕' * 3)
explore_this_way('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3)
print('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3)
explore_this_way('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3 + '⬆' + '⮕' * 2)
print('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3 + '⬆' + '⮕' * 2)
explore_this_way(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 2 + '⬆' + '⮕' * 2)
print(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 2 + '⬆' + '⮕' * 2)
explore_this_way(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 3 + '⬆' + '⮕' * 2)
print(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 3 + '⬆' + '⮕' * 2)
explore_this_way(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 4 + '⬆' + '⮕' * 2)
print(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 4 + '⬆' + '⮕' * 2)
explore_this_way(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 5 + '⬆' + '⮕' * 2)
print(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 5 + '⬆' + '⮕' * 2)
explore_this_way(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 6 + '⬆' + '⮕' * 2)
print(('⬆' + '⮕' * 3 + '⬇' + '⬅' * 3) * 6 + '⬆' + '⮕' * 2)
explore_this_way('⬅⬅⬆⬇⬅⬅⬇⬅')
print('⬅⬅⬆⬇⬅⬅⬇⬅')
explore_this_way('⬆⬆⬆⬇⮕⬇⬇⮕⬆⮕⬅⬅')
print('⬆⬆⬆⬇⮕⬇⬇⮕⬆⮕⬅⬅')
explore_this_way('⮕⮕⬇⬅⬆⬆⬅⬇⮕⮕⬅⬅⬅⮕⮕⮕⬅⬆⬆⮕')
print('⮕⮕⬇⬅⬆⬆⬅⬇⮕⮕⬅⬅⬅⮕⮕⮕⬅⬆⬆⮕')