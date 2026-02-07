import requests

from weather_transformer.models import WeatherData

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


class ApiError(Exception):
    """Base class for API-related errors."""
    pass


class CityNotFoundError(ApiError):
    """Raised when the city name doesn't match any known location."""
    pass


class AuthenticationError(ApiError):
    """Raised when the API key is invalid or missing."""
    pass


class RateLimitError(ApiError):
    """Raised when the API rate limit is exceeded."""
    pass


def fetch_weather(city: str, api_key: str, units: str = "metric") -> WeatherData:
    """Fetch current weather for a city from OpenWeatherMap.

    Args:
        city: City name (e.g. "London" or "New York,US").
        api_key: Valid OpenWeatherMap API key.
        units: "metric", "imperial", or "standard".

    Returns:
        A WeatherData instance with the current conditions.

    Raises:
        CityNotFoundError: If the city is not recognized (HTTP 404).
        AuthenticationError: If the API key is rejected (HTTP 401).
        RateLimitError: If rate limit is exceeded (HTTP 429).
        ApiError: For any other non-200 response.
    """
    response = requests.get(
        BASE_URL,
        params={"q": city, "appid": api_key, "units": units},
        timeout=10,
    )

    if response.status_code == 401:
        raise AuthenticationError("Invalid API key.")
    if response.status_code == 404:
        raise CityNotFoundError(f"City '{city}' not found.")
    if response.status_code == 429:
        raise RateLimitError("API rate limit exceeded.")
    if response.status_code != 200:
        raise ApiError(f"API returned status {response.status_code}: {response.text}")

    return WeatherData.from_api_response(response.json())
