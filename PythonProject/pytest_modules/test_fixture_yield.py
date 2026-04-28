import pytest

@pytest.fixture
def setup():
    print("Browser setup is done")
    yield

    print("Close Browser")

def test_one(setup):
    print("test_one done")


def test_two():
    print("test_two done")

def test_three():
    print("test_three done")
