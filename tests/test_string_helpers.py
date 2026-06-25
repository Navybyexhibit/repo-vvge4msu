"""Unit tests for string_helpers module."""

import pytest

from src.utils.string_helpers import (
    caesar_cipher,
    caesar_decipher,
    count_consonants,
    count_vowels,
    is_palindrome,
    reverse_string,
    slugify,
    title_case,
    truncate,
    word_frequency,
)


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_with_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("rhythm") == 0

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2

    def test_empty(self):
        assert count_vowels("") == 0


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("h3ll0") == 3

    def test_empty(self):
        assert count_consonants("") == 0


class TestWordFrequency:
    def test_basic(self):
        result = word_frequency("the cat sat on the mat")
        assert result["the"] == 2
        assert result["cat"] == 1

    def test_case_insensitive(self):
        result = word_frequency("Hello hello HELLO")
        assert result["hello"] == 3

    def test_punctuation(self):
        result = word_frequency("hello, world! hello.")
        assert result["hello"] == 2
        assert result["world"] == 1

    def test_empty(self):
        assert word_frequency("") == {}


class TestCaesarCipher:
    def test_basic_encrypt(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_preserves_case(self):
        assert caesar_cipher("Hello", 1) == "Ifmmp"

    def test_preserves_non_alpha(self):
        assert caesar_cipher("Hello, World!", 5) == "Mjqqt, Btwqi!"

    def test_decipher(self):
        encrypted = caesar_cipher("secret message", 7)
        assert caesar_decipher(encrypted, 7) == "secret message"

    def test_zero_shift(self):
        assert caesar_cipher("hello", 0) == "hello"


class TestTruncate:
    def test_no_truncation(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, "~") == "hello wo~"

    def test_negative_max_length_raises(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("hello", -1)

    def test_max_length_less_than_suffix_raises(self):
        with pytest.raises(ValueError, match="max_length must be at least as long as suffix"):
            truncate("hello world", 2)


class TestTitleCase:
    def test_basic(self):
        assert title_case("the lord of the rings") == "The Lord of the Rings"

    def test_single_word(self):
        assert title_case("hello") == "Hello"

    def test_empty(self):
        assert title_case("") == ""

    def test_articles(self):
        result = title_case("a tale of two cities")
        assert result == "A Tale of Two Cities"


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("Hello   World") == "hello-world"

    def test_leading_trailing_spaces(self):
        assert slugify("  Hello World  ") == "hello-world"
