"""Unit tests for validators module."""

import pytest

from src.utils.validators import (
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    sanitize_input,
    validate_range,
)


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@domain.co.uk") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@gmail.com") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_missing_tld(self):
        assert is_valid_email("user@domain") is False

    def test_empty(self):
        assert is_valid_email("") is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_missing_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_protocol(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty(self):
        assert is_valid_url("") is False


class TestIsValidIp:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_out_of_range(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_negative(self):
        assert is_valid_ip("-1.0.0.0") is False

    def test_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_too_many_octets(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_non_numeric(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False


class TestIsValidPhone:
    def test_basic_10_digits(self):
        assert is_valid_phone("5551234567") is True

    def test_with_dashes(self):
        assert is_valid_phone("555-123-4567") is True

    def test_with_parens(self):
        assert is_valid_phone("(555) 123-4567") is True

    def test_with_country_code(self):
        assert is_valid_phone("+1 555 123 4567") is True

    def test_with_1_prefix(self):
        assert is_valid_phone("15551234567") is True

    def test_too_short(self):
        assert is_valid_phone("12345") is False

    def test_with_dots(self):
        assert is_valid_phone("555.123.4567") is True


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Xy#9abcdef!") is True

    def test_too_short(self):
        assert is_strong_password("P@1ab") is False

    def test_too_long(self):
        assert is_strong_password("A@1a" + "x" * 200) is False

    def test_no_uppercase(self):
        assert is_strong_password("p@ssw0rd!") is False

    def test_no_lowercase(self):
        assert is_strong_password("P@SSW0RD!") is False

    def test_no_digit(self):
        assert is_strong_password("P@ssword!") is False

    def test_no_special(self):
        assert is_strong_password("Passw0rdd") is False

    def test_rejects_common_password(self):
        assert is_strong_password("P@ssw0rd!") is False

    def test_rejects_common_password_variant(self):
        assert is_strong_password("Password1!") is False


class TestIsValidDate:
    def test_valid_date(self):
        assert is_valid_date("2024-01-15") is True

    def test_leap_year(self):
        assert is_valid_date("2024-02-29") is True

    def test_non_leap_year(self):
        assert is_valid_date("2023-02-29") is False

    def test_invalid_month(self):
        assert is_valid_date("2024-13-01") is False

    def test_invalid_day(self):
        assert is_valid_date("2024-01-32") is False

    def test_invalid_format(self):
        assert is_valid_date("01-15-2024") is False

    def test_century_leap_year(self):
        assert is_valid_date("2000-02-29") is True

    def test_century_non_leap(self):
        assert is_valid_date("1900-02-29") is False

    def test_unsupported_format(self):
        assert is_valid_date("15/01/2024", "DD/MM/YYYY") is False


class TestSanitizeInput:
    def test_escapes_html(self):
        assert sanitize_input("<script>alert('xss')</script>") == "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;"

    def test_escapes_quotes(self):
        assert sanitize_input('say "hello"') == "say &quot;hello&quot;"

    def test_strips_whitespace(self):
        assert sanitize_input("  hello  ") == "hello"

    def test_plain_text(self):
        assert sanitize_input("normal text") == "normal text"

    def test_escapes_ampersand(self):
        assert sanitize_input("a & b") == "a &amp; b"

    def test_truncates_long_input(self):
        long_text = "x" * 20000
        result = sanitize_input(long_text)
        assert len(result) == 10000

    def test_preserves_safe_content(self):
        assert sanitize_input("Hello, World! 123") == "Hello, World! 123"


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, 0, 10) is True

    def test_at_min(self):
        assert validate_range(0, 0, 10) is True

    def test_at_max(self):
        assert validate_range(10, 0, 10) is True

    def test_below_min(self):
        assert validate_range(-1, 0, 10) is False

    def test_above_max(self):
        assert validate_range(11, 0, 10) is False

    def test_no_min(self):
        assert validate_range(-100, max_val=10) is True

    def test_no_max(self):
        assert validate_range(1000, min_val=0) is True

    def test_non_numeric(self):
        assert validate_range("abc", 0, 10) is False

    def test_none_value(self):
        assert validate_range(None, 0, 10) is False

    def test_string_number(self):
        assert validate_range("5.5", 0, 10) is True
