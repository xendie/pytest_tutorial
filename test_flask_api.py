import pytest
from flask_api import app

@pytest.fixture
def client():
    """Provides a test client for the Flask app."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client # Provide the test client instance

def test_add_user(client):
    """Test adding a new user."""
    response = client.post('/users', json = {"id": 1, "name": "Alice"})

    assert response.status_code == 201
    assert response.json == {"id": 1, "name": "Alice"}

def test_get_user(client):
    """Test retrieving a user."""
    # First, add a user
    client.post('/users', json = {"id": 2, "name": "Bob"})