import pytest

@pytest.mark.order(1)
def test_loginbyemail():
    print("test_one loginbyemail done")

@pytest.mark.order(4)
def test_loginbyfacebook():
    print("test_two loginbyfacebook done")

@pytest.mark.order(5)
def test_loginbyphone():
    print("test_three loginbyphone done")

@pytest.mark.order(6)
def test_signupbyemail():
    print("test_one signupbyemail done")

@pytest.mark.order(2)
def test_signupbyfacebook():
    print("test_two signupbyfacebook done")

@pytest.mark.order(3)
def test_signupbyphone():
    print("test_three signupbyphone done")