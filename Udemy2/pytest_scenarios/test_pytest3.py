import pytest


@pytest.fixture(scope="module")
def setup_DB():
    print("setup DB")
    yield
    print("teardown DB")

@pytest.fixture(scope="function")
def set_ios():
    print("set ios")
    yield
    print("teardown ios")

def test_login(setup_DB):
    print("login test")

def test_Inprogress(setup_DB,set_ios):
    print("Inprogress test")

@pytest.mark.usefixtures("setup_DB","set_ios")
def test_Continueprogress():
    print("Inprogress test")

def test_logout(set_ios):
    print("logout test")

