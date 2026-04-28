import pytest
@pytest.mark.order(1)
def test_login():
    print("this is login")
@pytest.mark.order(5)
def test_create():
    print("this is create")
@pytest.mark.order(4)
def test_edit():
    print("this is edit")
@pytest.mark.order(2)
def test_update():
    print("this is update")
@pytest.mark.order(3)
def test_logout():
    print("this is logout")