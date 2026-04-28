import pytest
def test_assertions():
    input = "Anupamkumar"
    output = "Anupam"
#the text after comma will execute once failed, it will not display on pass
    assert  input == output, "Both the values are not same"

    assert "Anupam" in input
    