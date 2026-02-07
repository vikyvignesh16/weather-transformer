from setuptools import setup, find_packages

setup(
    name="weather-transformer",
    version="0.1.0",
    description="CLI tool to fetch and transform weather data from OpenWeatherMap",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.28,<3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "responses>=0.23",
        ],
    },
    entry_points={
        "console_scripts": [
            "weather-transformer=weather_transformer.cli:main",
        ],
    },
)
