import pytest

from weather_transformer.models import WeatherData


@pytest.fixture
def sample_api_response() -> dict:
    """A realistic OpenWeatherMap API response dict."""
    return {
        "coord": {"lon": -0.1257, "lat": 51.5085},
        "weather": [
            {
                "id": 300,
                "main": "Drizzle",
                "description": "light drizzle",
                "icon": "09d",
            }
        ],
        "base": "stations",
        "main": {
            "temp": 12.3,
            "feels_like": 10.1,
            "temp_min": 11.0,
            "temp_max": 14.2,
            "pressure": 1012,
            "humidity": 82,
        },
        "visibility": 10000,
        "wind": {"speed": 4.1, "deg": 220},
        "clouds": {"all": 75},
        "dt": 1700000000,
        "sys": {
            "type": 2,
            "id": 2075535,
            "country": "GB",
            "sunrise": 1699944000,
            "sunset": 1699976000,
        },
        "timezone": 0,
        "id": 2643743,
        "name": "London",
        "cod": 200,
    }


@pytest.fixture
def sample_weather_data() -> WeatherData:
    """A pre-built WeatherData instance for formatter tests."""
    return WeatherData(
        city="London",
        country="GB",
        temperature=12.3,
        feels_like=10.1,
        temp_min=11.0,
        temp_max=14.2,
        humidity=82,
        pressure=1012,
        description="light drizzle",
        wind_speed=4.1,
        wind_direction=220,
        visibility=10000,
        clouds=75,
        timestamp=1700000000,
    )
