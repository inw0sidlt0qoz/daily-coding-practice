"""Day 5: Bubble sort.

Sort a list by repeatedly swapping adjacent out-of-order elements.
"""


def bubble_sort(values: list[int]) -> list[int]:
    result = list(values)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    for values in [[5, 2, 9, 1, 7], [3, 3, 1], [1, 2, 3], []]:
        print(f"{values} -> {bubble_sort(values)}")


if __name__ == "__main__":
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([3, 3, 1]) == [1, 3, 3]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([]) == []
    main()
