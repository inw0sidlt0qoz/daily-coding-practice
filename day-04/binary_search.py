"""Day 4: Binary search.

Find a target value in a sorted list, returning its index or -1.
"""


def binary_search(values: list[int], target: int) -> int:
    lo, hi = 0, len(values) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def main() -> None:
    nums = [1, 3, 5, 7, 9, 11, 13]
    for target in [1, 7, 13, 8, 0]:
        print(f"{target}: {binary_search(nums, target)}")


if __name__ == "__main__":
    nums = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(nums, 1) == 0
    assert binary_search(nums, 7) == 3
    assert binary_search(nums, 13) == 6
    assert binary_search(nums, 8) == -1
    assert binary_search([], 5) == -1
    main()
