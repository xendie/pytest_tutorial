import requests

"""For mocks example.
Mocks are "fake" components we create to simulate the behaviour of some other dependency.
We do this because we don't want our tests to fail because of something that isn't our code.
For example, we don't an external API outage to cause our tests to fail.
"""

def get_weather(city):
    response = requests.get(f'https://api.weather.com/v1/{city}')
    if response.status_code == 200:
        return response.json()
    else:
        raise ValueError('Could not fetch weather data')