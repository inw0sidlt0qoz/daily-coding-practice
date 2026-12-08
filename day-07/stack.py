"""Day 7: Stack.

A simple stack (last in, first out) built on a list.
"""


class Stack:
    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, value: int) -> None:
        self._items.append(value)

    def pop(self) -> int:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> int:
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def main() -> None:
    stack = Stack()
    for value in [1, 2, 3]:
        stack.push(value)
    print(f"peek: {stack.peek()}, size: {len(stack)}")
    while not stack.is_empty():
        print(f"pop: {stack.pop()}")


if __name__ == "__main__":
    s = Stack()
    assert s.is_empty()
    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert len(s) == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()
    try:
        s.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop from empty stack should raise")
    main()
