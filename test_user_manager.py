import pytest
from user_manager import UserManager

@pytest.fixture # run this before each test
def user_manager():
    """Creates a fresh instance of UserManager before each test.:"""
    return UserManager()

# We create a fresh instance of UserManager before each test to avoid the tests interfering with each other
# Instead they run in isolation on a new instance of UserManager

def test_add_user(user_manager): # inject user_manager fixture into the test to create a fresh instance of UserManager before each test
    assert user_manager.add_user("john_doe", "john@example.com") == True
    assert user_manager.get_user("john_doe") == "john@example.com"

def test_add_duplicate_user(user_manager):
    user_manager.add_user("john_doe", "john@example.com")
    with pytest.raises(ValueError):
        user_manager.add_user("john_doe", "another@example.com")

# stopped at 15:26 - https://www.youtube.com/watch?v=EgpLj86ZHFQ