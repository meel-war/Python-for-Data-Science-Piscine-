def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Calculate BMI values from height and weight lists.
    Return the BMI results or None if the inputs are invalid."""
    try:
        result = []

        if type(weight) is not list or type(height) is not list:
            raise TypeError("Weight or Height aren't a type list")

        elif len(weight) != len(height):
            raise ValueError("Weight and Height doesnt have the same size !")

        elif not all(type(value) in (int, float) for value in height):
            raise TypeError("Height must contain only int or float !")

        elif not all(type(value) in (int, float) for value in weight):
            raise TypeError("Weight must contain only int or float !")

        elif not all(value > 0 for value in weight):
            raise ValueError("Weight values must be positive !")

        elif not all(value > 0 for value in height):
            raise ValueError("Height values must be positive !")

        for h, w in zip(height, weight):
            result.append(w / (h * h))
        return (result)

    except (TypeError, ValueError) as e:
        print(f"Error: {e}")
        return None


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Check whether each BMI value exceeds the given limit.
    Return a list of booleans or None if the inputs are invalid."""
    try:
        if type(bmi) is not list:
            raise TypeError("BMI must be a list !")

        elif not all(type(value) in (int, float) for value in bmi):
            raise TypeError("BMI must contain only int or float !")

        elif type(limit) is not int:
            raise TypeError("Limit must be an int !")
        result = [value > limit for value in bmi]
        return result

    except (TypeError) as e:
        print(f"Error: {e}")
        return None


def main():
    """Calcul the bmi with two differents values then test a limit
    fix to 26."""
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    bmi = give_bmi(height, weight)
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))


if __name__ == "__main__":
    main()
