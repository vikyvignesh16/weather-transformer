import pytest
import responses
import requests

from weather_transformer.client import (
    BASE_URL,
    ApiError,
    AuthenticationError,
    CityNotFoundError,
    RateLimitError,
    fetch_weather,
)


@responses.activate
def test_fetch_weather_success(sample_api_response):
    responses.add(responses.GET, BASE_URL, json=sample_api_response, status=200)

    weather = fetch_weather("London", "test-key")

    assert weather.city == "London"
    assert weather.temperature == 12.3


@responses.activate
def test_fetch_weather_city_not_found():
    responses.add(
        responses.GET,
        BASE_URL,
        json={"cod": "404", "message": "city not found"},
        status=404,
    )

    with pytest.raises(CityNotFoundError):
        fetch_weather("Fakecity", "test-key")


@responses.activate
def test_fetch_weather_bad_api_key():
    responses.add(
        responses.GET,
        BASE_URL,
        json={"cod": 401, "message": "Invalid API key"},
        status=401,
    )

    with pytest.raises(AuthenticationError):
        fetch_weather("London", "bad-key")


@responses.activate
def test_fetch_weather_rate_limited():
    responses.add(responses.GET, BASE_URL, json={}, status=429)

    with pytest.raises(RateLimitError):
        fetch_weather("London", "test-key")


@responses.activate
def test_fetch_weather_server_error():
    responses.add(responses.GET, BASE_URL, body="Internal Server Error", status=500)

    with pytest.raises(ApiError, match="500"):
        fetch_weather("London", "test-key")


@responses.activate
def test_fetch_weather_connection_error():
    responses.add(responses.GET, BASE_URL, body=requests.ConnectionError("No network"))

    with pytest.raises(requests.ConnectionError):
        fetch_weather("London", "test-key")


@responses.activate
def test_fetch_weather_timeout():
    responses.add(responses.GET, BASE_URL, body=requests.Timeout("Timed out"))

    with pytest.raises(requests.Timeout):
        fetch_weather("London", "test-key")
