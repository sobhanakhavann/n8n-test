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


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, otherwise False.

    - Accepts only integers; raises TypeError for non-integers.
    - Returns False for integers less than 2.
    - Uses trial division up to sqrt(n).
    """
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n < 2:
        return False
    # 2 is prime; check even numbers first to speed up
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Check odd divisors up to sqrt(n)
    limit = int(n ** 0.5)
    i = 3
    while i <= limit:
        if n % i == 0:
            return False
        i += 2
    return True
