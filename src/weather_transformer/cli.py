import argparse
import sys
from typing import List, Optional

import requests

from weather_transformer import __version__
from weather_transformer.client import (
    ApiError,
    AuthenticationError,
    CityNotFoundError,
    RateLimitError,
    fetch_weather,
)
from weather_transformer.config import ConfigError, load_api_key
from weather_transformer.formatters import FORMATTERS, get_formatter


def build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser."""
    parser = argparse.ArgumentParser(
        prog="weather-transformer",
        description="Fetch weather data and output in various formats.",
    )
    parser.add_argument(
        "city",
        help="City name (e.g. 'London' or 'New York,US')",
    )
    parser.add_argument(
        "-f", "--format",
        choices=list(FORMATTERS.keys()),
        default="text",
        dest="format",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "-u", "--units",
        choices=["metric", "imperial", "standard"],
        default="metric",
        help="Unit system (default: metric)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """Main entry point for the CLI.

    Args:
        argv: Command-line arguments. None means use sys.argv.

    Returns:
        Exit code: 0 for success, 1 for user errors, 2 for network errors.
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        api_key = load_api_key()
    except ConfigError as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        return 1

    try:
        weather = fetch_weather(args.city, api_key, args.units)
    except CityNotFoundError:
        print(f"Error: City '{args.city}' not found.", file=sys.stderr)
        return 1
    except AuthenticationError:
        print("Error: Invalid API key. Check your configuration.", file=sys.stderr)
        return 1
    except RateLimitError:
        print("Error: API rate limit exceeded. Try again later.", file=sys.stderr)
        return 1
    except ApiError as e:
        print(f"API error: {e}", file=sys.stderr)
        return 1
    except requests.ConnectionError:
        print("Error: Could not connect. Check your internet connection.", file=sys.stderr)
        return 2
    except requests.Timeout:
        print("Error: Request timed out. Try again.", file=sys.stderr)
        return 2

    formatter = get_formatter(args.format)
    print(formatter(weather))
    return 0


if __name__ == "__main__":
    sys.exit(main())
