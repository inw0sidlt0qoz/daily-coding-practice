"""Day 9: two-sum.

Return the indices of two numbers that add up to the target.
Each input is assumed to have at most one solution, and the same
element may not be used twice. Return None when no pair exists.
"""


def two_sum(numbers, target):
    seen = {}
    for index, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return (seen[complement], index)
        seen[value] = index
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 10) is None
    assert two_sum([], 0) is None
    print("two_sum: all tests passed")
