import math

FRONT = 0
TOP = 1
RIGHTT = 2

RIGHT = 'right'
LEFT = 'left'
UP = 'up'
DOWN = 'down'

def turn_one_dir(phase, times, dir):
    if not times:
        return
    if dir == RIGHT:
        for i in range(times):
            phase[RIGHTT], phase[TOP] = phase[TOP], phase[RIGHTT][::-1]
    elif dir == LEFT:
        for i in range(times):
            phase[RIGHTT], phase[TOP] = phase[TOP][::-1], phase[RIGHTT]
    elif dir == UP:
        for i in range(times):
            phase[FRONT], phase[TOP] = phase[TOP][::-1], phase[FRONT]
    elif dir == DOWN:
        for i in range(times):
            phase[FRONT], phase[TOP] = phase[TOP], phase[FRONT][::-1]


def turn_one_round(phase):
    phase[FRONT], phase[TOP], phase[RIGHTT] = phase[TOP], phase[RIGHTT], phase[FRONT]

def turn_last_round(phase, times_left, is_even, max_rounds):

    if not times_left:
        return
    if is_even:
        if times_left <= 2 * max_rounds - 1:
            turn_one_dir(phase, times_left, RIGHT)
        elif times_left <= 4 * max_rounds - 2:
            turn_one_dir(phase, 3, RIGHT)
            turn_one_dir(phase, times_left - (2 * max_rounds - 1), DOWN)
        elif times_left <= 6 * max_rounds - 2:
            turn_one_dir(phase, 3, RIGHT)
            turn_one_dir(phase, 3, DOWN)
            turn_one_dir(phase, times_left - (4 * max_rounds - 2), LEFT)
        else:
            turn_one_dir(phase, 3, RIGHT)
            turn_one_dir(phase, 3, DOWN)
            turn_one_dir(phase, times_left - (6 * max_rounds - 2), UP)
    else:
        if times_left <= 2 * max_rounds - 1:
            turn_one_dir(phase, times_left, RIGHT)
        elif times_left <= 4 * max_rounds - 2:
            turn_one_dir(phase, 1, RIGHT)
            turn_one_dir(phase, times_left - (2 * max_rounds - 1), DOWN)
        elif times_left <= 6 * max_rounds - 2:
            turn_one_dir(phase, 1, RIGHT)
            turn_one_dir(phase, 1, DOWN)
            turn_one_dir(phase, times_left - (4 * max_rounds - 2), LEFT)
        else:
            turn_one_dir(phase, 1, RIGHT)
            turn_one_dir(phase, 1, DOWN)
            turn_one_dir(phase, 2, LEFT)
            turn_one_dir(phase, times_left - (6 * max_rounds - 2), UP)


def turning():
    phase = {
        FRONT: [2, 5],
        TOP :[3, 4],
        RIGHTT: [1, 6],
    }
    while 1:
        try:
            number = input('Enter the desired goal cell number: ')
            if not number.isdigit() or int(number) <= 0:
                raise ValueError
            break
        except ValueError:
            print('Incorrect value, try again')

    number = int(number)


    max_rounds = math.floor((3 + math.sqrt(4 * number - 3)) / 4)
    rounds, is_even = divmod(max_rounds - 1, 2)

    for i in range(rounds):
        turn_one_round(phase)
    if is_even:
        turn_one_dir(phase, 1, RIGHT)
        turn_one_dir(phase, 1, DOWN)

        turn_one_dir(phase, 2, LEFT)
        turn_one_dir(phase, 2, UP)
    times_left = number - (4 * max_rounds ** 2 - 6 * max_rounds + 3)

    turn_last_round(phase, times_left, is_even, max_rounds)

    print(f'On cell {number}, {phase[TOP][0]} is at the top, {phase[FRONT][0]} at the front, and {phase[RIGHTT][0]} on the right.')
    # turn_one_dir(phase, 1, RIGHT)
    # turn_one_dir(phase, 1, DOWN)

    # turn_one_dir(phase, 2, LEFT)
    # turn_one_dir(phase, 2, UP)
    # turn_one_dir(phase, 3, RIGHT)
    # turn_one_dir(phase, 3, DOWN)
    # print(phase)

turning()
# turning(2)
# turning(3)
# turning(4)
# turning(5)
# turning(6)

# turning(8)
# turning(9)
# turning(10)
# turning(11)
# turning(12)
# turning(13)