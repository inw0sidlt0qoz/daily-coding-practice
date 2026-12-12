# Day 9: Two Sum

Given a list of numbers and a target, return the indices of the two
numbers that add up to the target, or `None` if no such pair exists.

## Approach

Scan the list once while remembering each value and its index in a
dictionary. For the current value, check whether its complement
(`target - value`) has already been seen; if so, those two indices
form the answer. This runs in O(n) time and O(n) extra space.

## Run

```bash
python3 day-09/two_sum.py
```
