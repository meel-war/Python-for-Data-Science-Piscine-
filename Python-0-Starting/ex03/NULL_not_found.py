from typing import Any


def NULL_not_found(object: Any) -> int:
    if (object is None):
        print("Nothing: ", object, type(object))
    elif (type(object) is float and object != object):
        print("Cheese: ", object, type(object))
    elif (type(object) is int and object == 0):
        print("Zero: ", object, type(object))
    elif (object == ""):
        print("Empty: ", type(object))
    elif (type(object) is bool and object == False):
        print("Fake: ", object, type(object))
    else:
        print("Type not found")
        return (1)
    return (0)


Nothing = None
Garlic = float("NaN")
Zero = 0
Empty = ""
Fake = False
NULL_not_found(Nothing)
NULL_not_found(Garlic)
NULL_not_found(Zero)
NULL_not_found(Empty)
NULL_not_found(Fake)
print(NULL_not_found("Brian"))
