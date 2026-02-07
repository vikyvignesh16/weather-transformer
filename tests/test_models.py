import pytest

from weather_transformer.models import WeatherData


def test_from_api_response_success(sample_api_response):
    weather = WeatherData.from_api_response(sample_api_response)

    assert weather.city == "London"
    assert weather.country == "GB"
    assert weather.temperature == 12.3
    assert weather.feels_like == 10.1
    assert weather.temp_min == 11.0
    assert weather.temp_max == 14.2
    assert weather.humidity == 82
    assert weather.pressure == 1012
    assert weather.description == "light drizzle"
    assert weather.wind_speed == 4.1
    assert weather.wind_direction == 220
    assert weather.visibility == 10000
    assert weather.clouds == 75
    assert weather.timestamp == 1700000000


def test_from_api_response_missing_visibility(sample_api_response):
    del sample_api_response["visibility"]
    weather = WeatherData.from_api_response(sample_api_response)

    assert weather.visibility is None


def test_from_api_response_missing_required_field(sample_api_response):
    del sample_api_response["main"]

    with pytest.raises(KeyError):
        WeatherData.from_api_response(sample_api_response)
