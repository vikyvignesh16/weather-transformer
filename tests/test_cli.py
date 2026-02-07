from unittest.mock import patch

import pytest
import requests

from weather_transformer.cli import main
from weather_transformer.client import AuthenticationError, CityNotFoundError
from weather_transformer.config import ConfigError


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather")
def test_main_success(mock_fetch, mock_config, sample_weather_data, capsys):
    mock_fetch.return_value = sample_weather_data

    exit_code = main(["London"])

    assert exit_code == 0
    output = capsys.readouterr().out
    assert "London" in output


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather")
def test_main_json_format(mock_fetch, mock_config, sample_weather_data, capsys):
    mock_fetch.return_value = sample_weather_data

    exit_code = main(["London", "--format", "json"])

    assert exit_code == 0
    import json
    output = capsys.readouterr().out
    parsed = json.loads(output)
    assert parsed["city"] == "London"


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather")
def test_main_csv_format(mock_fetch, mock_config, sample_weather_data, capsys):
    mock_fetch.return_value = sample_weather_data

    exit_code = main(["London", "--format", "csv"])

    assert exit_code == 0
    output = capsys.readouterr().out
    assert "city" in output
    assert "London" in output


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather", side_effect=CityNotFoundError("not found"))
def test_main_city_not_found(mock_fetch, mock_config, capsys):
    exit_code = main(["FakeCity"])

    assert exit_code == 1
    assert "not found" in capsys.readouterr().err.lower()


@patch("weather_transformer.cli.load_api_key", side_effect=ConfigError("No API key found"))
def test_main_no_config(mock_config, capsys):
    exit_code = main(["London"])

    assert exit_code == 1
    assert "configuration error" in capsys.readouterr().err.lower()


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather", side_effect=AuthenticationError("bad key"))
def test_main_bad_api_key(mock_fetch, mock_config, capsys):
    exit_code = main(["London"])

    assert exit_code == 1
    assert "invalid api key" in capsys.readouterr().err.lower()


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather", side_effect=requests.ConnectionError("no internet"))
def test_main_network_error(mock_fetch, mock_config, capsys):
    exit_code = main(["London"])

    assert exit_code == 2
    assert "connect" in capsys.readouterr().err.lower()


@patch("weather_transformer.cli.load_api_key", return_value="test-key")
@patch("weather_transformer.cli.fetch_weather", side_effect=requests.Timeout("timeout"))
def test_main_timeout(mock_fetch, mock_config, capsys):
    exit_code = main(["London"])

    assert exit_code == 2
    assert "timed out" in capsys.readouterr().err.lower()
