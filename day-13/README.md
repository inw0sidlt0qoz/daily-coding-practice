# Day 13: Fibonacci

Compute the nth Fibonacci number, with `fib(0) = 0` and `fib(1) = 1`.
Negative inputs raise `ValueError`.

## Approach

Iterate while keeping only the last two values, instead of naive
recursion which recomputes the same subproblems exponentially many
times. This runs in O(n) time and O(1) extra space.

## Run

```bash
python3 day-13/fibonacci.py
```
