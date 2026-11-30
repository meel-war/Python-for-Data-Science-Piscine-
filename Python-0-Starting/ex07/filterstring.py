import sys


def main():
    """Filter words by minimum lenght using lambda and list comprehension."""
    if len(sys.argv) != 3:
        raise AssertionError("the arguments are bad")
    try:
        lenght = int(sys.argv[2])
    except ValueError:
        raise AssertionError("the arguments are bad")
    arg_split = sys.argv[1].split()
    result = [i for i in arg_split if (lambda x, y: len(x) > y)(i, lenght)]
    print(result)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
