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

import sys
from functools import cache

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

def to_roman(value, symbols):

    if value <= 0:
        raise InputError(error_message_ara)
    parts = []
    place = 1
    while value:
        value, digit = divmod(value, 10)
        try:
            if digit == 9:
                part = symbols[place] + symbols[10 * place]
            elif digit >= 5:
                part = symbols[5 * place]
                if digit > 5:
                    part += symbols[place] * (digit - 5)
            elif digit == 4:
                part = symbols[place] + symbols[5 * place]
            elif digit:
                part = symbols[place] * digit
            else:
                part = ''
        except KeyError:
            raise InputError(error_message_ara) from None
        parts.append(part)
        place *= 10
    return ''.join(reversed(parts))

class RomanNumeral:
    """Validate and decode a numeral using the default or supplied dictionary."""
    def __init__(self, text, symbols=None):
        if symbols is None:
            symbols = alphabet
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
    
    constructor: validates argument counts and keywords
    run() method: performs the conversion and returns the output string
    """
    def __init__(self, argv):
        if (
            len(argv) not in {1, 2, 3}
            or (len(argv) == 2 and argv[1] != "minimally")
            or (len(argv) == 3 and argv[1] != "using")
        ):
            raise ArgumentError(
                "I expect one, two or three command line arguments,\n"
                'the second one being "minimally" in case two of those are provided\n'
                'and "using" in case three of those are provided.'
            )
        self.argv = argv
        self.alphabet = alphabet.copy()
        if len(argv) == 3:
            symbols = argv[2]
            if not symbols.isalpha() or len(set(symbols)) != len(symbols):
                raise SymbolSequenceError(
                    "The provided sequence of so-called generalised roman symbols is invalid,\n"
                    "either because it does not consist of letters only\n"
                    "or because some letters are repeated."
                )
            self.alphabet = {}
            for index, symbol in enumerate(reversed(symbols)):
                value = (1 if index % 2 == 0 else 5) * 10 ** (index // 2)
                self.alphabet[value] = symbol
        count = len(self.alphabet)
        self.maximum = (4 if count % 2 else 9) * 10 ** ((count - 1) // 2) - 1

    def run(self):
        text = self.argv[0]
        if len(self.argv) in (1, 3):
            if text and text[0] in '0123456789':
                number = ArabicNumber(text, self.maximum)
                return to_roman(number.value, self.alphabet)
            return str(RomanNumeral(text, self.alphabet).value)
        return self.minimally(text)

    def minimally(self, text):
        if not text.isalpha():
            raise InputError(error_message_ara)

        # Each decimal digit uses the one, five, and ten symbols (roles 0, 1, 2).
        patterns = (
            (1, (0,)), (2, (0, 0)), (3, (0, 0, 0)),
            (4, (0, 1)), (5, (1,)), (6, (1, 0)),
            (7, (1, 0, 0)), (8, (1, 0, 0, 0)), (9, (0, 2)),
        )
        last_position = {symbol: index for index, symbol in enumerate(text)}
        choices = {}

        @cache
        def smallest(end, reserved):
            """Decode the remaining prefix, working from low to high places."""
            if end == 0:
                return 0
            best = None
            for digit, roles in patterns:
                start = end - len(roles)
                if start < 0:
                    continue
                bindings = {}
                symbol_roles = {}
                for symbol, role in zip(text[start:end], roles):
                    if (
                        (role in bindings and bindings[role] != symbol)
                        or (symbol in symbol_roles and symbol_roles[symbol] != role)
                        or (role == 0 and reserved is not None and symbol != reserved)
                        or (last_position[symbol] >= end
                            and not (role == 0 and symbol == reserved))
                    ):
                        break
                    bindings[role] = symbol
                    symbol_roles[symbol] = role
                else:
                    # A digit 9 shares its ten symbol with the next place's one.
                    next_reserved = bindings.get(2)
                    higher = smallest(start, next_reserved)
                    if higher is not None:
                        candidate = 10 * higher + digit
                        if best is None or candidate < best:
                            best = candidate
                            choices[end, reserved] = (start, next_reserved, bindings)

            # Skip a place only when a lower digit 9 has already fixed its one.
            # Without that constraint, skipping only makes the result larger.
            if reserved is not None:
                higher = smallest(end, None)
                if higher is not None:
                    candidate = 10 * higher
                    if best is None or candidate < best:
                        best = candidate
                        choices[end, reserved] = (end, None, {})
            return best

        value = smallest(len(text), None)
        if value is None:
            raise InputError(error_message_ara)

        self.alphabet = {}
        end, reserved, place = len(text), None, 1
        while end:
            end, reserved, bindings = choices[end, reserved]
            for role, symbol in bindings.items():
                self.alphabet[(1, 5, 10)[role] * place] = symbol
            place *= 10

        # Include underscores for unused positions between the inferred symbols.
        sequence = []
        rank = 0
        highest = max(self.alphabet)
        while True:
            amount = (1 if rank % 2 == 0 else 5) * 10 ** (rank // 2)
            if amount > highest:
                break
            sequence.append(self.alphabet.get(amount, '_'))
            rank += 1
        return f"{value} using {''.join(reversed(sequence))}"


def main():
    """
    Entry point: instantiate Converter, run, print result or
    catch exceptions and print the correct error message.
    """
    try:
        converter = Converter(sys.argv[1:])
        print(converter.run())
    except RomanArabicError as error:
        print(error)

if __name__ == "__main__":
    main()
