def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number, with fibonacci(0) == 0."""
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    current, following = 0, 1
    for _ in range(n):
        current, following = following, current + following
    return current
