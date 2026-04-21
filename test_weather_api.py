import pytest
from weather_api import get_weather

"""
Mocks are "fake" components we create to simulate the behaviour of some other dependency.
We do this because we don't want our tests to fail because of something that isn't our code.
For example, we don't an external API outage to cause our tests to fail.
"""

def test_get_weather(mocker):
    # Create a "fake" version of requests.get
    mock_get = mocker.patch('weather_api.requests.get')

    # Set return values
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {'temperature': 25, 'condition': 'Sunny'}

    # Call function
    result = get_weather('London')

    # Assertions
    assert result == {'temperature': 25, 'condition': 'Sunny'}
    mock_get.assert_called_once_with('https://api.weather.com/v1/London')