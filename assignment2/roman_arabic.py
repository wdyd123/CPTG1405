# Assignment 2 - CPTG1405
#
# This program provides an object-oriented command-line utility to convert
# between Arabic numbers and Roman numerals, including support for generalised
# Roman symbol sets.  It supports three modes of operation: a single argument
# for classical conversions up to 3999, a two-argument “minimally” mode to
# infer the shortest symbol set that reproduces a given numeral, and a
# three-argument “using” mode to convert with a user-supplied symbol sequence.
# All errors are reported via a custom exception hierarchy for clear control flow.
#

import re
import sys

# TODO: define exception hierarchy
alphabet = {
    1000: 'M',
    500: 'D',
    100: 'C',
    50: 'L',
    10: 'X',
    5: 'V',
    1: 'I'
}

error_message_ara = (
    "The input is not a valid arabic number,\n"
    "or is too large an arabic number,\n"
    "or is not a valid (possibly generalised) roman number,\n"
    "depending on what is expected."
)

class RomanArabicError(Exception):
    pass

class ArgumentError(RomanArabicError):
    pass

class InputError(RomanArabicError):
    pass

class SymbolSequenceError(RomanArabicError):
    pass

class ArabicNumber:
    """
    Parses and validates a strictly positive Arabic number
    (no leading zero, ≤ 3999). On success, sets self.value:int.
    """

    def __init__(self, text, maximum=3999):

        limit = str(maximum)
        if (
            isinstance(text, str)
            and text
            and text[0] != "0"
            and text.isascii()
            and text.isdecimal()
            and (len(text) < len(limit) or (len(text) == len(limit) and text <= limit))
        ):
            self.value = int(text)
        else:
            raise InputError(error_message_ara)

def to_roman(total, symbols):



class RomanNumeral:
    """
    Parses and converts classical Roman numerals (I…MMMCMXCIX).
    On success, sets self.value:int.
    """
    def __init__(self, text, symbols=alphabet):

        values = {symbol: value for value, symbol in symbols.items()}
        if not (
            isinstance(text, str)
            and text
            and all(symbol in values for symbol in text)
        ):
            raise InputError(error_message_ara)

        total = 0
        for index, symbol in enumerate(text[:-1]):
            value = values[symbol]
            total += -value if value < values[text[index + 1]] else value
        total += values[text[-1]]
        
        if to_roman(total, symbols) != text:
            raise InputError(error_message_ara)
        self.value = total


class Converter:
    """
    Controls the program flow based on command‐line arguments.
    
    constructor: validares arg counts & keywords
    run() method: performs the conversion and returns the output string
    """
    def __init__(self, argv):
        # TODO: validate len(argv) in {1,2,3} and keywords
        pass

    def run(self):
        # TODO: implement cases and return the result string
        pass

def main():
    """
    Entry point: instantiate Converter, run, print result or
    catch exceptions and print the correct error message.
    """
    pass

if __name__ == "__main__":
    main()
