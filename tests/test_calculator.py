import pytest

from calculator import add, subtract, multiply, divide


def test_add_returns_sum() -> None:
    assert add(2, 3) == 5


def test_subtract_returns_difference() -> None:
    assert subtract(5, 3) == 2


def test_multiply_returns_product() -> None:
    assert multiply(4, 2.5) == 10.0


def test_divide_returns_quotient() -> None:
    assert divide(10, 2) == 5


def test_divide_by_zero_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)
