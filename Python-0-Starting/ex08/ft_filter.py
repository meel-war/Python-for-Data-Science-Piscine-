def ft_filter(function, iterable):
    """Return an iterator yielding those items of iterable for which \
function(item)\n is true. If function is None, \
return the items that are true."""
    if function is None:
        for i in iterable:
            if i:
                yield i
    else:
        for i in iterable:
            if function(i):
                yield i


def main():
    nbr = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(list(ft_filter(lambda x: x % 2 == 0, nbr)))
    print(ft_filter.__doc__ == filter.__doc__)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print(f"AssertionError: {e}")
