# Create a file hierarchy identical to the one
# rooted at First_10_words_per_letter_sol,
# with just the top directory being named
# First_10_words_per_letter rather than
# First_10_words_per_letter_sol.
#
# Inside First_10_words_per_letter, create TWO subdirectories:
#   1) Vowels
#   2) Consonants
#
# The first 10 words that start with a given letter
# come from the file dictionary.txt
#
# Your program must read dictionary.txt and create ONE text file
# for EACH letter of the alphabet (A to Z), placing it in the
# correct subdirectory:
#
#   - Under Vowels, create:
#       A.txt, E.txt, I.txt, O.txt, U.txt
#
#   - Under Consonants, create:
#       <LETTER>.txt for every consonant letter
#       (e.g., B.txt, C.txt, D.txt, ..., Z.txt excluding vowels)
#
# Each file must contain (exactly) the first 10 words from
# dictionary.txt that start with that letter, one word per line.
#
# Notes / requirements:
# - Treat the matching as "starts with this letter" (the first character).
# - Use uppercase letters for file names (A.txt ... Z.txt).
# - Do NOT use the existing solution folder/hierarchy in any way.
#   Your code must generate everything from scratch.

import string
from collections import defaultdict
import os
import shutil
from pathlib import Path
from string import ascii_uppercase


def return_letter_start_idx(lines):
    result = defaultdict(int) 
    result['A'] = 0

    for i in ascii_uppercase[1:]:
        left = 0
        right = len(lines) - 1

        while left + 1 < right:
            mid = (left + right + 1) // 2
            if i <= lines[mid][0]:
                right = mid
            elif i > lines[mid][0]:
                left = mid
        result[i] = right
    return result

# INSERT YOUR CODE HERE
with open('dictionary.txt', 'r') as alphabet:
    lines = alphabet.readlines()

First_10_words_per_letter = Path('First_10_words_per_letter')
if First_10_words_per_letter.exists():
    shutil.rmtree(First_10_words_per_letter)
First_10_words_per_letter.mkdir(exist_ok=True)

Consonants = 'Consonants'
Vowels = 'Vowels'

(First_10_words_per_letter / Consonants).mkdir(exist_ok=True)
(First_10_words_per_letter / Vowels).mkdir(exist_ok=True)


alphabet_idx = return_letter_start_idx(lines)
for i in 'AEIOU':
    with open(First_10_words_per_letter / Vowels / f'{i}.txt', 'w') as f:
        for j in range(10):
            f.write(f'{lines[alphabet_idx[i] + j]}')

consonants = [c for c in ascii_uppercase if c not in 'AEIOU']

for i in consonants:
    with open(First_10_words_per_letter / Consonants / f'{i}.txt', 'w') as f:
        for j in range(10):
            f.write(f'{lines[alphabet_idx[i] + j]}')
# ABCDEFGHIJKLMNOPQRSTUVWXYZ
