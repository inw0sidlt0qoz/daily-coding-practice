# Day 12: Level-Order Traversal

Traverse a binary tree level by level (breadth-first) and return a
list of lists, one inner list per level.

## Approach

Use a queue seeded with the root. Each round, drain exactly the
nodes currently in the queue as one level while enqueueing their
children for the next level. This visits every node once, O(n) time.

## Run

```bash
python3 day-12/level_order_traversal.py
```
