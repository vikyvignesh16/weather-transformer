import csv
import io
import json
from dataclasses import asdict

from weather_transformer.models import WeatherData


def format_text(weather: WeatherData) -> str:
    """Format weather data as human-readable text."""
    title = f"Weather for {weather.city}, {weather.country}"
    separator = "-" * len(title)

    lines = [
        title,
        separator,
        f"Condition:   {weather.description}",
        f"Temperature: {weather.temperature}° (feels like {weather.feels_like}°)",
        f"Range:       {weather.temp_min}° - {weather.temp_max}°",
        f"Humidity:    {weather.humidity}%",
        f"Wind:        {weather.wind_speed} m/s, {weather.wind_direction}°",
        f"Pressure:    {weather.pressure} hPa",
    ]

    if weather.visibility is not None:
        lines.append(f"Visibility:  {weather.visibility} m")

    lines.append(f"Cloud cover: {weather.clouds}%")

    return "\n".join(lines)


def format_json(weather: WeatherData) -> str:
    """Format weather data as pretty-printed JSON."""
    return json.dumps(asdict(weather), indent=2)


def format_csv(weather: WeatherData) -> str:
    """Format weather data as a CSV string (header row + data row)."""
    fields = [
        "city", "country", "temperature", "feels_like", "temp_min", "temp_max",
        "humidity", "pressure", "description", "wind_speed", "wind_direction",
        "visibility", "clouds",
    ]
    data = asdict(weather)

    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(fields)
    writer.writerow([data[f] for f in fields])
    return buf.getvalue().rstrip("\r\n")


FORMATTERS = {
    "text": format_text,
    "json": format_json,
    "csv": format_csv,
}


def get_formatter(name: str):
    """Look up a formatter by name.

    Raises:
        ValueError: If the format name is not recognized.
    """
    if name not in FORMATTERS:
        raise ValueError(f"Unknown format '{name}'. Choose from: {', '.join(FORMATTERS)}")
    return FORMATTERS[name]
