from string_utils import reverse, word_count, is_palindrome


def test_reverse_basic():
    assert reverse("hello") == "olleh"
    assert reverse("Python") == "nohtyP"


def test_reverse_empty_and_single():
    assert reverse("") == ""
    assert reverse("a") == "a"


def test_reverse_preserves_spaces_and_case():
    assert reverse("Ab C") == "C bA"


def test_word_count_basic():
    assert word_count("hello world") == 2
    assert word_count("one two three four") == 4


def test_word_count_collapses_whitespace():
    assert word_count("  leading and  trailing  ") == 3
    assert word_count("tab\tand\nnewline") == 3


def test_word_count_empty_and_single():
    assert word_count("") == 0
    assert word_count("   ") == 0
    assert word_count("solo") == 1


def test_is_palindrome_simple():
    assert is_palindrome("racecar") is True
    assert is_palindrome("hello") is False


def test_is_palindrome_case_insensitive():
    assert is_palindrome("Racecar") is True
    assert is_palindrome("RacECaR") is True


def test_is_palindrome_ignores_non_alphanumeric():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Was it a car or a cat I saw?") is True
    assert is_palindrome("no 'x' in Nixon") is True


def test_is_palindrome_edge_cases():
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("ab") is False
