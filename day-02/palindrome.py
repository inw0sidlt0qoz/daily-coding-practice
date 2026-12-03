"""Day 2: palindrome check.

Check whether a string reads the same forwards and backwards,
ignoring case and non-alphanumeric characters.
"""


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    samples = ["racecar", "A man, a plan, a canal: Panama", "hello", "No 'x' in Nixon"]
    for s in samples:
        print(f"{s!r}: {is_palindrome(s)}")


if __name__ == "__main__":
    assert is_palindrome("racecar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True
    assert is_palindrome("No 'x' in Nixon") is True
    main()
