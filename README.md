# Weather App with Live OpenWeather API

A Python desktop app that fetches real-time weather data and 5-day forecasts using the OpenWeatherMap API, displayed in a clean Tkinter GUI.

## Features

- Current temperature, humidity, feels-like, and wind speed
- 5-day forecast with min/max temps and weather description
- Dark-themed Tkinter UI
- Error handling for invalid cities and network issues

## Setup

**1. Install dependency**
```bash
pip install -r requirements.txt
```

**2. Add your API key**

Open `weather_app.py` and set your key on line 6:
```python
API_KEY = "your_api_key_here"
```

Get a free key at [openweathermap.org/api](https://openweathermap.org/api) — no credit card required.

**3. Run the app**
```bash
python weather_app.py
```

## Usage

- Type a city name in the search box (e.g. `London`, `Tokyo`, `Haldwani`)
- Press **Enter** or click **Search**
- Current weather and 5-day forecast will display instantly

## Project Structure

```
├── weather_app.py      # Main application
├── requirements.txt    # Dependencies
└── README.md
```

## API Used

[OpenWeatherMap](https://openweathermap.org/api) — Free tier (1,000 calls/day)

| Endpoint | Purpose |
|---|---|
| `/data/2.5/weather` | Current weather |
| `/data/2.5/forecast` | 5-day / 3-hour forecast |

## Requirements

- Python 3.10+
- `requests` library
- Tkinter (included with Python)
