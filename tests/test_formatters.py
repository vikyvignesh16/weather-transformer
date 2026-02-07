import json

import pytest

from weather_transformer.formatters import (
    format_csv,
    format_json,
    format_text,
    get_formatter,
)


def test_format_text_contains_city(sample_weather_data):
    output = format_text(sample_weather_data)
    assert "London" in output
    assert "GB" in output


def test_format_text_contains_temperature(sample_weather_data):
    output = format_text(sample_weather_data)
    assert "12.3" in output
    assert "10.1" in output


def test_format_text_contains_all_fields(sample_weather_data):
    output = format_text(sample_weather_data)
    assert "light drizzle" in output
    assert "82%" in output
    assert "4.1" in output
    assert "1012" in output
    assert "10000" in output
    assert "75%" in output


def test_format_json_valid(sample_weather_data):
    output = format_json(sample_weather_data)
    parsed = json.loads(output)

    assert parsed["city"] == "London"
    assert parsed["temperature"] == 12.3
    assert parsed["humidity"] == 82
    assert parsed["description"] == "light drizzle"


def test_format_csv_header_and_data(sample_weather_data):
    output = format_csv(sample_weather_data)
    lines = output.strip().split("\n")

    assert len(lines) == 2

    header = lines[0].split(",")
    assert "city" in header
    assert "temperature" in header
    assert "humidity" in header

    data = lines[1].split(",")
    assert "London" in data
    assert "12.3" in data


def test_get_formatter_valid():
    assert get_formatter("text") is not None
    assert get_formatter("json") is not None
    assert get_formatter("csv") is not None


def test_get_formatter_invalid():
    with pytest.raises(ValueError, match="Unknown format"):
        get_formatter("xml")
