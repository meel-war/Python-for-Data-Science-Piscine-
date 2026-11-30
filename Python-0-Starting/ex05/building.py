import sys


def count_words(string: str):
    """Count and display the different character categories."""
    char = len(string)
    upChar = 0
    lowerChar = 0
    punct = 0
    spaces = 0
    digits = 0
    punctuation_marks = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    for i in range(len(string)):
        if (string[i].isupper()):
            upChar += 1
        elif (string[i].islower()):
            lowerChar += 1
        elif (string[i].isspace()):
            spaces += 1
        elif (string[i].isdigit()):
            digits += 1
        elif (string[i] in punctuation_marks):
            punct += 1

    print(f"The text contains {char} characters:")
    print(f"{upChar} upper letters")
    print(f"{lowerChar} lower letters")
    print(f"{punct} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main():
    """Check if inputs is valid and call the count_words function"""
    try:
        if len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")
        if (len(sys.argv) == 2 and sys.argv[1]):
            string = sys.argv[1]
        else:
            try:
                print("What is the text to count?")
                string = sys.stdin.read()
            except KeyboardInterrupt:
                return
        count_words(string)
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
