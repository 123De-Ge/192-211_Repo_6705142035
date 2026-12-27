from unittest.mock import patch
from weather2 import describe_weather
@patch("weather2.get_temperature")
def test_pleasant_weather(mock_temp):
    mock_temp.return_value = 20
    assert describe_weather() == "Pleasant"
@patch("weather2.get_temperature")
def test_cold_weather(mock_temp):
    mock_temp.return_value = 5

    assert describe_weather() == "Cold"