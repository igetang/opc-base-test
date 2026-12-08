from calc import add


def test_add_positive():
    assert add(2, 3) == 5


def test_add_zero_sum():
    assert add(-2, 2) == 0
