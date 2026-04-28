import pytest

@pytest.fixture
def setup():
    print("setup is done")
    return "Chrome"

def test_one(setup):
    print("test_one done")
    print("Browser is:", setup)

def test_two():
    print("test_two done")

def test_three():
    print("test_three done")
