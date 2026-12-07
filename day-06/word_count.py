"""Day 6: Word count.

Count how many times each word appears in a piece of text.
"""


def word_count(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def main() -> None:
    text = "the cat sat on the mat and the cat slept"
    for word, count in sorted(word_count(text).items()):
        print(f"{word}: {count}")


if __name__ == "__main__":
    assert word_count("the cat and the dog") == {
        "the": 2,
        "cat": 1,
        "and": 1,
        "dog": 1,
    }
    assert word_count("One one ONE") == {"one": 3}
    assert word_count("") == {}
    main()
