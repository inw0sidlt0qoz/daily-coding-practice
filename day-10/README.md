# Day 10: Anagram Check

Check whether two strings are anagrams: they must contain the same
characters with the same multiplicities. The comparison ignores
letter case and spaces.

## Approach

Normalize both strings (lowercase, drop spaces), then compare their
character counts with `collections.Counter`. Equal counters mean the
strings are anagrams. This runs in O(n) time.

## Run

```bash
python3 day-10/anagram_check.py
```
