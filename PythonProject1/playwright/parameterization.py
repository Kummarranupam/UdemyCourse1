import pytest

def get_data():
    return [
        ("anupam@gmail.com","12345"),
        ("anupamk@gmail.com","12345"),
    ]

@pytest.mark.parametrize("username,password", get_data())
def test(username, password):
    print("username:",username,"password:",password)

