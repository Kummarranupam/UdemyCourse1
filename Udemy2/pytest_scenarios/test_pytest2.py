import pytest



def setup_module(module):
    print("setup DB connection")

def teardown_module(module):
    print("teardown DB connection")

def setup_function(function):
    print("Starting Appium Server")


def teardown_function(function):
    print("Ending Appium Server")


def test_login():
    print("login test")

def test_logout():
    print("logout test")

