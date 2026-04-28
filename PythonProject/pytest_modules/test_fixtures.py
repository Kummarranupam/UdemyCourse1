import pytest

@pytest.fixture()
def setup():
    print("setup")


@pytest.fixture()
def teardown():
    print("teardown")


def test_one(setup):
    print("test_one")

def test_two(teardown):
    print("test_two")

def test_three():
    print("test_three")