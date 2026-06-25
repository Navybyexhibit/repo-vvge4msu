"""String utility functions."""

from typing import Dict, List


def strip_non_alnum(s: str, keep_spaces: bool = False) -> str:
    """Remove non-alphanumeric characters, optionally keeping spaces."""
    if keep_spaces:
        return "".join(c for c in s if c.isalnum() or c == " ")
    return "".join(c for c in s if c.isalnum())


def reverse_string(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    cleaned = strip_non_alnum(s.lower())
    return cleaned == cleaned[::-1]


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    return sum(1 for c in s.lower() if c in "aeiou")


def count_consonants(s: str) -> int:
    """Count the number of consonants in a string."""
    return sum(1 for c in s.lower() if c.isalpha() and c not in "aeiou")


def word_frequency(text: str) -> Dict[str, int]:
    """Count the frequency of each word in a text."""
    words = text.lower().split()
    freq: Dict[str, int] = {}
    for word in words:
        cleaned = strip_non_alnum(word)
        if cleaned:
            freq[cleaned] = freq.get(cleaned, 0) + 1
    return freq


def caesar_cipher(text: str, shift: int) -> str:
    """Encrypt text using Caesar cipher."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)


def caesar_decipher(text: str, shift: int) -> str:
    """Decrypt Caesar cipher text."""
    return caesar_cipher(text, -shift)


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate string to max_length, adding suffix if truncated."""
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def title_case(s: str) -> str:
    """Convert string to title case, handling common articles."""
    small_words = {"a", "an", "the", "and", "but", "or", "for", "nor", "on", "at", "to", "in", "of"}
    words = s.split()
    if not words:
        return s
    result = [words[0].capitalize()]
    for word in words[1:]:
        if word.lower() in small_words:
            result.append(word.lower())
        else:
            result.append(word.capitalize())
    return " ".join(result)


def slugify(s: str) -> str:
    """Convert string to URL-friendly slug."""
    slug = s.lower().strip()
    slug = strip_non_alnum(slug, keep_spaces=True)
    slug = "-".join(slug.split())
    return slug
