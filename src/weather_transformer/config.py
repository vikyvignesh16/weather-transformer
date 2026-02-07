import configparser
import os
from pathlib import Path


class ConfigError(Exception):
    """Raised when configuration is missing or invalid."""
    pass


PLACEHOLDER_KEY = "YOUR_API_KEY_HERE"


def load_api_key() -> str:
    """Load the OpenWeatherMap API key from environment or config file.

    Search order:
      1. WEATHER_TRANSFORMER_API_KEY environment variable
      2. ./config.ini
      3. ~/.weather-transformer/config.ini

    Returns:
        The API key string.

    Raises:
        ConfigError: If no API key is found in any location.
    """
    # 1. Check environment variable
    env_key = os.environ.get("WEATHER_TRANSFORMER_API_KEY")
    if env_key:
        return env_key

    # 2. Check config files
    config_paths = [
        Path("config.ini"),
        Path.home() / ".weather-transformer" / "config.ini",
    ]

    parser = configparser.ConfigParser()
    for path in config_paths:
        if path.is_file():
            parser.read(path)
            try:
                key = parser.get("openweathermap", "api_key")
            except (configparser.NoSectionError, configparser.NoOptionError):
                continue

            if key == PLACEHOLDER_KEY:
                raise ConfigError(
                    f"API key in {path} is still the placeholder value. "
                    f"Replace '{PLACEHOLDER_KEY}' with your real OpenWeatherMap API key."
                )
            return key

    raise ConfigError(
        "No API key found. Set the WEATHER_TRANSFORMER_API_KEY environment variable, "
        "or create a config.ini file (see config.example.ini for the format)."
    )
