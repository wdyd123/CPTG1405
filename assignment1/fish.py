# 20 300
# 40 400
# 340 700
# 360 600

from pathlib import Path

def check_if_okay(x, vills):
    # if x <= least:
    #     return True
    
    supply = vills[0][1] - x
    for idx in range(1, len(vills)):
        segment = vills[idx][0] - vills[idx - 1][0]
        if supply > segment or supply < 0:
            supply += vills[idx][1] - x
            supply -= (vills[idx][0] - vills[idx - 1][0])
        else:
            supply =  vills[idx][1] - x
        
    if supply >= 0:
        return True
    else:
        return False



def fistribute():
    vills = [] 
    text_name = input('Which datafile do you want to use? ')
    text_name = "coast_1.txt"
    file_path = Path(__file__).parent / text_name
    print(file_path)
    with open(file_path) as values:
        for value in values:
            vills.append(list(map(int, value.split())))
            
    least = min(vills, key = lambda x: x[1])
    left = least[1] + 1
    right = sum(x[1] for x in vills) // len(vills)
    found = False
    while left < right:
        mid = (left + right + 1) // 2

        if check_if_okay(mid, vills):
            left = mid
            found = True
        else:
            right = mid - 1
    if found:
        print(f'The maximumquantity of fish thateach town canhave is {int(left)}.')
    else:
        print(f'The maximumquantity of fish thateach town canhave is {least[1]}.')


fistribute()
# print(check_if_okay(25, [[5, 70], [15, 100], [1200, 20]], 20))
# print(check_if_okay(24, [[5, 70], [15, 100], [1200, 20]], 20))
# print(check_if_okay(23, [[5, 70], [15, 100], [1200, 20]], 20))
# print(check_if_okay(22, [[5, 70], [15, 100], [1200, 20]], 20))
# print(check_if_okay(21, [[5, 70], [15, 100], [1200, 20]], 20))
# print(check_if_okay(20, [[5, 70], [15, 100], [1200, 20]], 20))
# # print(check_if_okay(416, [[20, 300], [40, 400], [340, 700], [360, 600]]))
# print(check_if_okay(19, [[5, 70], [15, 100], [1200, 20]], 20))
# import os

# print(os.getcwd())
# print(__file__)