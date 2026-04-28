# Fixture  : This is reuseable function

# Scope : 'Function'  Fixture will be called before every test function executes
# Scope :  'Module' Fixture will be called only once before test functions executes
# Scope : 'Class' Fixture will be called only before the class
# Scope : 'Session' Fixture will be called only once for session
# Functions under classes are called modules
#module --> class --> methods
#module --> functions
import pytest

@pytest.fixture
def setup():
    print("setup")

def test_one():
    print("test_one")

def test_two():
    print("test_two")

def test_three():
    print("test_three")
