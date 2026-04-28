import pytest

def test_loginbyemail():
    print("test_one loginbyemail done")

@pytest.mark.sanity
def test_loginbyfacebook():
    print("test_two loginbyfacebook done")

def test_loginbyphone():
    print("test_three loginbyphone done")

@pytest.mark.regression
def test_signupbyemail():
    print("test_one signupbyemail done")

@pytest.mark.sanity
def test_signupbyfacebook():
    print("test_two signupbyfacebook done")

def test_signupbyphone():
    print("test_three signupbyphone done")