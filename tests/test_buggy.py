from buggy_code import broken
import pytest

def test_broken():
    with pytest.raises(TypeError):
        broken()
