import pytest


def get_data():
    return [

        {"suren1@lebyy.com", "1234"},
        {"suren2@lebby.com", "1234"}

    ]

@pytest.mark.parametrize("username,password ", get_data())
def test_login(username,password):
    print(username , "......", password)

