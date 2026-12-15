# Prompts the user for two capitalised strings of letters,
# say s1 and s2, then for two years in the range 1947--2021,
# say Y1 and Y2, with s1 and s2 and with Y1 and Y2 being separated
# by at least one space, and with possibly any extra spaces
# beween s1 and s2, between Y1 and Y2, at the start of either input,
# and at the end of either input.
# - s1 can be lexicographically smaller than or equal to s2 
#   or the other way around;
# - Y1 can be smaller than or equal to Y2 or the other way around.
#
# Outputs an error message if input is incorrect.
# Otherwise, finds out amongst the first name that starts with s1
# and the last name that starts with s2, which name has been given
# as both a female name and a male name in a year between Y1 and Y2
# included. If there is such a name and year, then outputs all such
# names and years for which the absolute value of the difference
# between
# - the ratio defined as the count of the name as a female name
#   in that year over the count of all female names in that year,
# - the ratio defined as the count of the name as a male name
#   in that year over the count of all male names in that year,
# is minimal (so essentially, the popularities in that year
# of the name as a female name and of the name as a male name
# are as close as possible).
# Outputs the name, the year, and both ratios as percentages
# printed out with 5 digits after the decimal point.
# In case there are many solutions (that is, same minimal
# difference in popularities), then outputs all solutions
# in increasing lexicographic order of names, and for
# a given name, in increasing lexicographic order of years.
#
# The directory named names is stored in the working directory.
#
# IF YOU USE ABSOLUTE PATHS, YOUR PROGRAM CAN ONLY FAIL TO RUN PROPERLY
# ON MY MACHINE AND YOU WILL SCORE 0 TO THE QUIZ, WITH NO CHANCE FOR YOU
# TO FIX THIS MISTAKE AFTER RESULTS HAVE BEEN RELEASED.
#
# YOU CANNOT USE pandas FOR THIS QUIZ; IF YOU DO, YOU WILL SCORE 0
# TO THE QUIZ.


from collections import defaultdict
from pathlib import Path
import csv

def find_mid_of_FM(line):
    left = 0
    right = len(line) - 1
    while left + 1 < right:
        mid = (left + right + 1) // 2
        if ',F,' in line[mid]:
            left = mid
        else:
            right = mid
    return right


def find_bigender_names():

    s = input('Enter two capitalised strings of letters: ').split()

    if len(s) != 2 or not all(i.isalpha() and i == i.capitalize() for i in s):
        print('Incorrect input, leaving it there.')
        return
    s1, s2 = sorted(s)

    try:
        y = input('Enter two integers between 1947 and 2021: ').split()

        if len(y) != 2 or not all(
            i.isdecimal() and 1947 <= int(i) <= 2021 for i in y
        ):
            print('Incorrect input, leaving it there.')
            return

    except (EOFError, ValueError):
        print('Incorrect input, leaving it there.')
        return
    y1, y2 = sorted(map(int, y))
    result = defaultdict(list)
    name_path = Path('names')
    files = [
    file
    for file in sorted(name_path.glob('*.txt'))
    if y1 <= int(file.stem[3:]) <= y2
    ]
    namecounts_years = defaultdict(list)
    for file in files:
        total_female_count = 0
        total_male_count = 0
        female_names_nbs = defaultdict(int)
        with open(file, 'r') as fil:
            lines = fil.readlines()
            if not lines[-1]:
                lines.remove(-1)
            start_of_M = find_mid_of_FM(lines)
            for line in lines[0:start_of_M]:
                name, gender, number = line.split(',')      
                total_female_count += int(number) if number else 1
                if s1 <= name and name[:len(s2)] <= s2:
                    female_names_nbs[name] = int(number)
            for line in lines[start_of_M:]:
                name, gender, number = line.split(',')      
                total_male_count += int(number) if number else 1
                if s1 <= name and name[:len(s2)] <= s2 and name in female_names_nbs:
                    result[name].append((int(file.stem[3:]), female_names_nbs[name], int(number)))
            namecounts_years[int(file.stem[3:])] = [total_female_count, total_male_count]
    found_min_gap = []
    if len(result) == 0:
        print('No name was given as both female and male names.')
        return
    else:
        print('Here are the names that were given as both')
        print('female and male names, for the smallest difference')
        print('of ratio as a female name over all female names')
        print('and ratio as a male name over all male names,')
        print('for the years when that happened:')

        min = 1
        for names in sorted(result):
            for years, female_nb, male_nb in sorted(result[names]):
                # print(f'  {names} in {years}, for ratio of')
                fem_ratio = round(female_nb/namecounts_years[years][0] * 100, 5)
                ma_ratio = round(male_nb/namecounts_years[years][1] * 100, 5)
                gap = abs(fem_ratio - ma_ratio)
                if gap < min:
                    min = gap
                    found_min_gap.clear()
                    found_min_gap.append((names, years, fem_ratio, ma_ratio))
                elif gap == min:
                    found_min_gap.append((names, years, fem_ratio, ma_ratio))
        for names, years, fem_ratio, ma_ratio in  found_min_gap:
            print(f'  {names} in {years}, for ratios of')
            print(f'    - {fem_ratio:.5f}% as a female name,')
            print(f'    - {ma_ratio:.5f}% as a male name.')

find_bigender_names()
# INSERT YOUR CODE HERE
