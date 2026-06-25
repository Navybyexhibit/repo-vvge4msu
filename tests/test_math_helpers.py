"""Unit tests for math_helpers module."""

import pytest

from src.utils.math_helpers import (
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    standard_deviation,
)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="n must be non-negative"):
            fibonacci(-1)

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_ten(self):
        result = fibonacci(10)
        assert len(result) == 10
        assert result[-1] == 34


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)


class TestIsPrime:
    def test_zero(self):
        assert is_prime(0) is False

    def test_one(self):
        assert is_prime(1) is False

    def test_two(self):
        assert is_prime(2) is True

    def test_three(self):
        assert is_prime(3) is True

    def test_four(self):
        assert is_prime(4) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_large_composite(self):
        assert is_prime(91) is False  # 7 * 13

    def test_even_number(self):
        assert is_prime(100) is False


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_coprime(self):
        assert lcm(7, 13) == 91

    def test_same_number(self):
        assert lcm(5, 5) == 5


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single(self):
        assert mean([42]) == 42.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="cannot compute mean of empty list"):
            mean([])

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0


class TestMedian:
    def test_odd_count(self):
        assert median([1, 2, 3]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([5]) == 5

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="cannot compute median of empty list"):
            median([])

    def test_unsorted(self):
        assert median([3, 1, 2]) == 2


class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert result == pytest.approx(2.0, abs=0.01)

    def test_all_same(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="cannot compute standard deviation of empty list"):
            standard_deviation([])
