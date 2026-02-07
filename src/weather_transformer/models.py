from dataclasses import dataclass
from typing import Optional


@dataclass
class WeatherData:
    city: str
    country: str
    temperature: float
    feels_like: float
    temp_min: float
    temp_max: float
    humidity: int
    pressure: int
    description: str
    wind_speed: float
    wind_direction: int
    visibility: Optional[int]
    clouds: int
    timestamp: int

    @classmethod
    def from_api_response(cls, data: dict) -> "WeatherData":
        """Parse a raw OpenWeatherMap API response dict into a WeatherData instance."""
        return cls(
            city=data["name"],
            country=data["sys"]["country"],
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            temp_min=data["main"]["temp_min"],
            temp_max=data["main"]["temp_max"],
            humidity=data["main"]["humidity"],
            pressure=data["main"]["pressure"],
            description=data["weather"][0]["description"],
            wind_speed=data["wind"]["speed"],
            wind_direction=data["wind"]["deg"],
            visibility=data.get("visibility"),
            clouds=data["clouds"]["all"],
            timestamp=data["dt"],
        )
