from main import get_weather

def test_get_weather():
    #assert get_weather(21) == "cold"
    assert get_weather(25) == "hot"

def test_get_weather2():
    assert get_weather(11) == "cold"