import pytest
from calculator import add, divide, modulus, multiply, power, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract_gives_negative():
    assert subtract(2, 5) == -3


def test_multiply_by_zero():
    assert multiply(7, 0) == 0


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (7, 2, 3.5),
    (-9, 3, -3),
    (0, 5, 0),
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_modulus_by_zero_raises():
    with pytest.raises(ZeroDivisionError, match="modulus"):
        modulus(5, 0)


def test_power_and_modulus():
    assert power(2, 10) == 1024
    assert modulus(7, 3) == 1


def test_float_precision_uses_approx():
    assert add(0.1, 0.2) == pytest.approx(0.3)

