import numpy as np


def apply_slice(family: list, start: int, end: int) -> list:
    """Slice a 2D array, print its original and new shapes,
    and return the sliced result as a list."""
    famSliced = np.array(family)
    print(f"My shape is : {famSliced.shape}")
    famSliced = famSliced[start:end]
    print(f"My new shape is : {famSliced.shape}")
    famSliced = famSliced.tolist()
    return famSliced


def slice_me(family: list, start: int, end: int) -> list:
    """Validate a 2D list and slicing arguments,
    then return the sliced array or None if an error occurs."""
    try:
        if not isinstance(family, list) or not isinstance(start, int) \
             or not isinstance(end, int):
            raise TypeError("Invalid arguments")
        elif not family:
            raise ValueError("the array is empty")
        elif not (all(isinstance(line, list) for line in family)):
            raise TypeError("all rows must be an lists")
        elif not family[0]:
            raise ValueError("The first row is empty")
        elif not (all(isinstance(value, (int, float))
                      for line in family for value in line)):
            raise TypeError("it must be only int and float value in the list")
        ref = len(family[0])
        if not all(len(row) == ref for row in family):
            raise ValueError("all rows must have the same length")
        result = apply_slice(family, start, end)
        return result
    except (TypeError, ValueError) as e:
        print(f"Error: {e}")
        return None


def main():
    family = [[[1.80, 78.4],
              [2.15, 102.7],
              [2.10, 98.5],
              [1.88, 75.2]]]
    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))


if __name__ == "__main__":
    main()
