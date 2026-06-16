import pytest

@pytest.fixture
def test_setup_data():
    return {"user": "Alice", "age": 30}