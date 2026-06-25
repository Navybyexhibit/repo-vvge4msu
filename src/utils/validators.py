"""Input validation utility functions."""

import html
import re
from typing import Any, Optional

MAX_INPUT_LENGTH = 10000

COMMON_WEAK_PASSWORDS = frozenset([
    "password", "12345678", "123456789", "1234567890", "qwerty123",
    "abc12345", "password1", "iloveyou", "sunshine1", "princess1",
    "admin123", "welcome1", "monkey123", "master123", "dragon12",
    "login123", "letmein1", "football1", "shadow12", "trustno1",
])


def is_valid_email(email: str) -> bool:
    """Validate email address format."""
    if len(email) > 254:
        return False
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Validate URL format."""
    if len(url) > MAX_INPUT_LENGTH:
        return False
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip: str) -> bool:
    """Validate IPv4 address format."""
    if len(ip) > 15:
        return False
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Validate phone number (US format)."""
    if len(phone) > 20:
        return False
    cleaned = re.sub(r"[\s\-\(\)\.]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def _normalize_leet(text: str) -> str:
    """Normalize common leet-speak substitutions."""
    replacements = {"@": "a", "0": "o", "1": "i", "3": "e", "$": "s", "5": "s"}
    return "".join(replacements.get(c, c) for c in text)


def is_strong_password(password: str) -> bool:
    """Check if password meets strength requirements."""
    if len(password) < 8:
        return False
    if len(password) > 128:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    base = re.sub(r'[^a-zA-Z@0-9$]', '', password.lower()).rstrip("0123456789")
    normalized = _normalize_leet(base)
    if normalized in COMMON_WEAK_PASSWORDS:
        return False
    return True


def is_valid_date(date_str: str, fmt: str = "YYYY-MM-DD") -> bool:
    """Validate date string in given format."""
    if fmt == "YYYY-MM-DD":
        pattern = r"^\d{4}-\d{2}-\d{2}$"
        if not re.match(pattern, date_str):
            return False
        parts = date_str.split("-")
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        if month < 1 or month > 12:
            return False
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
            days_in_month[1] = 29
        if day < 1 or day > days_in_month[month - 1]:
            return False
        return True
    return False


def sanitize_input(text: str) -> str:
    """Sanitize input by HTML-escaping dangerous characters.

    Uses html.escape for proper encoding rather than stripping characters,
    which preserves the original meaning while preventing injection attacks.
    """
    if len(text) > MAX_INPUT_LENGTH:
        text = text[:MAX_INPUT_LENGTH]
    result = html.escape(text, quote=True)
    return result.strip()


def validate_range(
    value: Any, min_val: Optional[float] = None, max_val: Optional[float] = None
) -> bool:
    """Validate that a numeric value is within a range."""
    try:
        num = float(value)
    except (TypeError, ValueError):
        return False
    if min_val is not None and num < min_val:
        return False
    if max_val is not None and num > max_val:
        return False
    return True
