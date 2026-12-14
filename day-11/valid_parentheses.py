"""Day 11: valid parentheses.

Check whether a string of brackets is correctly matched and nested.
Only (), [] and {} are considered; other characters make it invalid.
"""


def is_valid(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            return False
    return not stack


if __name__ == "__main__":
    assert is_valid("")
    assert is_valid("()[]{}")
    assert is_valid("({[]})")
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("(")
    assert not is_valid("a()")
    print("valid_parentheses: all tests passed")
