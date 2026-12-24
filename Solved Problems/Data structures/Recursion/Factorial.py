"""Recursive factorial for small nonnegative integers."""


def factorial(n):
    if type(n) is not int or n < 0:
        raise ValueError("Expected a nonnegative integer")
    return 1 if n == 0 else n * factorial(n - 1)


if __name__ == "__main__":
    assert factorial(0) == factorial(1) == 1
    assert factorial(5) == 120
