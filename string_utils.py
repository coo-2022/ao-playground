"""Small string helper utilities: `reverse`, `word_count`, `is_palindrome`."""


def reverse(s):
    """Return `s` with its characters in reverse order."""
    return s[::-1]


def word_count(s):
    """Return the number of whitespace-separated words in `s`."""
    return len(s.split())


def is_palindrome(s):
    """Return True if `s` reads the same forwards and backwards.

    Comparison is case-insensitive and ignores non-alphanumeric
    characters, so e.g. "Racecar" and "A man, a plan, a canal: Panama"
    both count as palindromes.
    """
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    return cleaned == cleaned[::-1]
