"""A small original to port to C, used by the README walkthrough."""


def has_at(text: str) -> bool:
    """True when text contains an @."""
    return "@" in text


def clamp(value: int, low: int, high: int) -> int:
    """value kept between low and high."""
    if value < low:
        return low
    if value > high:
        return high
    return value


def initials(name: str) -> str:
    """The first character of each word: "ada lovelace" -> "al"."""
    letters = []
    for word in name.split():
        letters.append(word[0])
    return "".join(letters)
