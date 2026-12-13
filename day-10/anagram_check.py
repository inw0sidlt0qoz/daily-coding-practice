"""Day 10: anagram check.

Two strings are anagrams when they contain the same characters
with the same multiplicities. Comparison is case-insensitive and
ignores spaces.
"""

from collections import Counter


def _normalize(text):
    return [char.lower() for char in text if not char.isspace()]


def is_anagram(first, second):
    return Counter(_normalize(first)) == Counter(_normalize(second))


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert is_anagram("", "")
    assert not is_anagram("hello", "world")
    assert not is_anagram("aab", "abb")
    print("anagram_check: all tests passed")
