import pytest

@pytest.mark.smoke
def test_login():
    print("login test")

@pytest.mark.sanity
def test_logout():
    print("logout test")


@pytest.mark.skip
def test_edit():
    print("edit test")


@pytest.mark.regression
def test_create():
    print("create test")

