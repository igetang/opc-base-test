from calc import add, area


def test_add_large():
    assert add(1000, 2345) == 3345


def test_area_zero():
    assert area(0, 9) == 0


def test_area_square():
    assert area(5, 5) == 25
