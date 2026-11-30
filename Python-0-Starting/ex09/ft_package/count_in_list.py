def count_in_list(lst: list, string: str):
    """Count occurences of a given string in a list."""
    count = 0
    for i in lst:
        if i == string:
            count += 1
    return count
