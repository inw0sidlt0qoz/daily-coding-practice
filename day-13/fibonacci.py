"""Day 13: fibonacci.

Compute the nth Fibonacci number iteratively, keeping only the last
two values. fib(0) = 0 and fib(1) = 1.
"""


def fib(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(10) == 55
    assert fib(50) == 12586269025
    try:
        fib(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("fib(-1) should raise ValueError")
    print("fibonacci: all tests passed")
