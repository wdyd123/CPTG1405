scores = {
    'a': 2,
    'b': 5,
    'c': 4,
    'd': 4,
    'e': 1,
    'f': 6,
    'g': 5,
    'h': 5,
    'i': 1,
    'j': 7,
    'k': 6,
    'l': 3,
    'm': 5,
    'n': 2,
    'o': 3,
    'p': 5,
    'q': 7,
    'r': 2,
    's': 1,
    't': 2,
    'u': 4,
    'v': 6,
    'w': 6,
    'x': 7,
    'y': 5,
    'z': 7,
}

def check_is_word(word, table):
    left = 0
    right = len(table) - 1
    while left <= right:
        mid = (left + right) // 2
        if word == table[mid]:
            return sum(scores[char] for char in word)
        elif word > table[mid]:
            left = mid + 1
        else:
            right = mid - 1
    return 0



def find_all_permutation(inputs, permutations):
    if len(inputs) == 1:
        permutations.add(*inputs)
        return inputs
    else:
        result = []
        for idx, char in enumerate(inputs):    
            for x in find_all_permutation((inputs[:idx] + inputs[idx +1:]), permutations):
                result.append(char + x)
                permutations.add(char + x)
    return result


with open('dictionary.txt') as file1:
    table = [line.rstrip('\n') for line in file1]



def highest_scoring_words():
    try:
        string = input('Enter between 3 and 10 lowercase letters: ')
        str_input = ''.join(string.split())
        if not (str_input.isalpha() and str_input.islower()) or  len(str_input) < 3 or len(str_input) > 10:
            raise ValueError
    except ValueError:
        print('Incorrect input, giving up...')
        return


    permutations = set()

    max_score = 0

    result = []
    find_all_permutation(list(str_input), permutations)
    for x in permutations:
        score = check_is_word(x, table)
        if score > max_score:
            result.clear()
            result.append(x)
            max_score = score
        elif score == max_score:
            result.append(x)
    if not max_score:
        print('No word is built from some of those letters.')
        return
    print(f'The highest score is {max_score}.')
    if len(result) == 1:
        print(f'The highest scoring word is {result[0]}')
    else:
        print('The highest scoring words are, in alphabetical order:')
        for x in sorted(result):
            print(f'    {x}')


highest_scoring_words()
# highest_scoring_words('abc2ef')
# highest_scoring_words('ab')
# highest_scoring_words('abcdefghijk')
# highest_scoring_words('zz zz zz')
# highest_scoring_words('a a a')
# highest_scoring_words('a e i o u')
# highest_scoring_words('prmgroa')
# highest_scoring_words('a b e\
# o\
# \
# r a t\
# ')
# highest_scoring_words('r a m m o x y')
# highest_scoring_words('eaeo rtsmn')