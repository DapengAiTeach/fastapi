from ch02.hello import add


def test_add_normal():
    """
    测试正常情况
    """
    result = add(1, 2)
    assert result == 3


def test_add_negative():
    """
    测试负数情况
    """
    result = add(-1, -1)
    assert result == -2