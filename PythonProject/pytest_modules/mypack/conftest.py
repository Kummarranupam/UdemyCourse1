import pytest

@pytest.fixture()
def setup():
    print("\nSetup is done smoothly")
    yield

    print("\nteardown is done smoothly")