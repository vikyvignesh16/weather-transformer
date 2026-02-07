# weather-transformer

A CLI tool that fetches current weather data from OpenWeatherMap and outputs it in multiple formats (text, JSON, CSV).

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd weather-transformer

# Install in editable mode
pip install -e .

# Or with development dependencies
pip install -e ".[dev]"
```

## Configuration

You need a free OpenWeatherMap API key. Get one at https://openweathermap.org/appid.

**Option 1: Environment variable**

```bash
export WEATHER_TRANSFORMER_API_KEY=your_api_key_here
```

**Option 2: Config file**

```bash
# User-global config
mkdir -p ~/.weather-transformer
cp config.example.ini ~/.weather-transformer/config.ini
# Edit the file and replace YOUR_API_KEY_HERE with your real key

# Or project-local config
cp config.example.ini config.ini
# Edit config.ini
```

## Usage

```bash
# Basic usage (text output)
weather-transformer London

# JSON output
weather-transformer "New York" --format json

# CSV output
weather-transformer Tokyo --format csv

# Imperial units
weather-transformer Chicago --units imperial

# Using python -m
python -m weather_transformer London --format json
```

### Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `city` | | City name (required) | |
| `--format` | `-f` | Output format: text, json, csv | text |
| `--units` | `-u` | Units: metric, imperial, standard | metric |
| `--version` | | Show version | |

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v
```

## Project Structure

```
weather-transformer/
├── src/weather_transformer/    # Source code
│   ├── cli.py                  # CLI entry point and argument parsing
│   ├── client.py               # OpenWeatherMap API client
│   ├── config.py               # Configuration/API key loading
│   ├── formatters.py           # Output formatters (text, JSON, CSV)
│   └── models.py               # WeatherData dataclass
├── tests/                      # Test suite
├── docs/                       # Documentation
├── setup.py                    # Package configuration
└── config.example.ini          # Config file template
```
