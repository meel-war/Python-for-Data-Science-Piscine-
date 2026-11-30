import sys


def main():
    """Encode an alphanumeric string into Morse code."""
    NESTED_MORSE = {" ": "/ ",   "A": ".- ", "B": "-... ",
                    "C": "-.-. ", "D": "-.. ", "E": ". ",
                    "F": "..-. ", "G": "--. ", "H": ".... ",
                    "I": ".. ", "J": ".--- ", "K": "-.- ",
                    "L": ".-.. ", "M": "-- ", "N": "-. ",
                    "O": "--- ", "P": ".--. ", "Q": "--.- ",
                    "R": ".-. ", "S": "... ", "T": "- ",
                    "U": "..- ", "V": "...- ", "W": ".-- ",
                    "X": "-..- ", "Y": "-.-- ", "Z": "--.. ",
                    "1": ".---- ", "2": "..--- ", "3": "...-- ",
                    "4": "....- ", "5": "..... ", "6": "-.... ",
                    "7": "--... ", "8": "---.. ", "9": "----. ",
                    "0": "----- "}
    if len(sys.argv) != 2:
        raise AssertionError("the arguments are bad")
    result = ""
    try:
        for i in sys.argv[1]:
            i = i.upper()
            result += (NESTED_MORSE[i])
    except KeyError:
        raise AssertionError("the arguments are bad")
    print(result.rstrip())


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
