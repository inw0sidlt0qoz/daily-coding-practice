"""Day 3: Prime check.

Check whether a number is prime by trial division up to its square root.
"""

import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    for d in range(3, math.isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def main() -> None:
    for n in [1, 2, 3, 4, 17, 25, 97, 100]:
        print(f"{n}: {is_prime(n)}")


if __name__ == "__main__":
    assert is_prime(2) is True
    assert is_prime(17) is True
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(25) is False
    assert is_prime(100) is False
    main()
