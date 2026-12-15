# Implements a function that computes the maximum
# number of primes within a window of a given size,
# the first of which starts from a given lower bound
# and the last of which ends at a given upper bound.
# For all windows that achieve that maximum number
# within the window; outputs those two primes
# from smallest to largest first primes.

from math import sqrt
from collections import deque

def sieve_of_primes_up_to(n):
    sieve = [True] * (n + 1)
    for p in range(2, round(sqrt(n)) + 1):
        if sieve[p]:
            for i in range(p * p, n + 1, p):
                sieve[i] = False
    return sieve

# You can assume that the function will be called with
# size a strictly positive integer,
# lower_bound an integer at least equal to 2, and
# upper_bound an integer at least equal to lower_bound.
# The function won't be tested for values of upper_bound
# greater than 10,000,000.
def primes_in_window(size, lower_bound, upper_bound):
    if size > upper_bound - lower_bound + 1:
        print('Window size is too large for these bounds,',
              'leaving it there.'
             )
        return
    sieve = sieve_of_primes_up_to(upper_bound)

    primes = deque()
    results = set()

    for number in range(lower_bound, lower_bound + size):
        if sieve[number]:
            primes.append(number)
    if primes:
        results.add((primes[0], primes[-1]))
    max_count = len(primes)
    count = max_count
    for i in range(lower_bound + 1, upper_bound - size + 2):
        if sieve[i - 1]:
            primes.popleft()
            count -= 1
        if sieve[i + size -1]:
            primes.append(i + size -1)
            count += 1
        if count > max_count:
            max_count = count
            results.clear()
            results.add((primes[0], primes[-1]))
        elif count == max_count and primes:
            results.add((primes[0], primes[-1]))
    if max_count == 0:
        print(f'There is no prime in a window of size {size}.')
        return
    elif max_count == 1:
        print(f'There is at most one prime in a window of size {size}.')
    else:
        print(f'There are at most {max_count} primes in a window of size {size}.')
    for min, max in sorted(results):
         print(f'In some window, the smallest prime is {min} '
                f'and the largest one is {max}.')
primes_in_window(1, 8_999_999, 9_000_100)
primes_in_window(3, 300_000, 300_300)










    # INSERT YOUR CODE HERE