"""Day 8: Queue.

A simple queue (first in, first out) built on a deque.
"""

from collections import deque


class Queue:
    def __init__(self) -> None:
        self._items: deque[int] = deque()

    def enqueue(self, value: int) -> None:
        self._items.append(value)

    def dequeue(self) -> int:
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self) -> int:
        if not self._items:
            raise IndexError("peek at empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def main() -> None:
    queue = Queue()
    for value in [1, 2, 3]:
        queue.enqueue(value)
    print(f"peek: {queue.peek()}, size: {len(queue)}")
    while not queue.is_empty():
        print(f"dequeue: {queue.dequeue()}")


if __name__ == "__main__":
    q = Queue()
    assert q.is_empty()
    q.enqueue(1)
    q.enqueue(2)
    assert q.peek() == 1
    assert len(q) == 2
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.is_empty()
    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("dequeue from empty queue should raise")
    main()
