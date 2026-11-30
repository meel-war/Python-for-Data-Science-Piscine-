from typing import Any


def all_thing_is_obj(object: Any) -> int:
    if (type(object) is list):
        print("List : ", type(object))
    elif (type(object) is tuple):
        print("Tuple : ", type(object))
    elif (type(object) is set):
        print("Set : ", type(object))
    elif (type(object) is dict):
        print("Dict : ", type(object))
    elif (type(object) is str and object == "Brian"):
        print("Brian is in the kitchen : ", type(object))
    elif (type(object) is str) and object == "Toto":
        print("Toto is in the kitchen : ", type(object))
    else:
        print("Type not found")
    return (42)
