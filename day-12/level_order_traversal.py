"""Day 12: level-order traversal.

Traverse a binary tree level by level (breadth-first), returning a
list of lists where each inner list holds one level's values.
"""

from collections import deque


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def level_order(root):
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels


if __name__ == "__main__":
    assert level_order(None) == []
    assert level_order(Node(1)) == [[1]]
    tree = Node(3, Node(9), Node(20, Node(15), Node(7)))
    assert level_order(tree) == [[3], [9, 20], [15, 7]]
    skewed = Node(1, Node(2, Node(3)))
    assert level_order(skewed) == [[1], [2], [3]]
    print("level_order_traversal: all tests passed")
