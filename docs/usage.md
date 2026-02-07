# Usage Guide

## Getting Started

After installation and configuration (see README.md), you can fetch weather data for any city.

## Commands

### Basic weather lookup

```bash
weather-transformer London
```

Output:
```
Weather for London, GB
----------------------
Condition:   light drizzle
Temperature: 12.3° (feels like 10.1°)
Range:       11.0° - 14.2°
Humidity:    82%
Wind:        4.1 m/s, 220°
Pressure:    1012 hPa
Visibility:  10000 m
Cloud cover: 75%
```

### JSON output

```bash
weather-transformer London --format json
```

Returns structured JSON with all weather fields. Useful for piping to `jq` or other tools:

```bash
weather-transformer London -f json | jq '.temperature'
```

### CSV output

```bash
weather-transformer London --format csv
```

Returns a header row and data row. Useful for appending to files:

```bash
weather-transformer London -f csv >> weather_log.csv
```

### Units

```bash
# Celsius (default)
weather-transformer London --units metric

# Fahrenheit
weather-transformer London --units imperial

# Kelvin
weather-transformer London --units standard
```

## Configuration Priority

The API key is loaded from (first match wins):

1. `WEATHER_TRANSFORMER_API_KEY` environment variable
2. `./config.ini` in the current directory
3. `~/.weather-transformer/config.ini` in your home directory

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | User error (bad city name, missing config, invalid API key) |
| 2 | Network error (no connection, timeout) |
