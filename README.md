# 🌦️ Weather Explorer

A Python weather app built with Streamlit and the free [Open-Meteo](https://open-meteo.com/) API (no API key needed). It started as a Jupyter notebook for practicing APIs and grew into a three-page web app.

**Live demo:** https://weather-explorer-app.streamlit.app/

![Current Weather page](screenshots/current.png)

![Hottest City page](screenshots/hottest.png)

![Weather Trend page](screenshots/trend.png)

## Features

| Page | What it does |
|---|---|
| **Current Weather** | Enter a city to see a card with the temperature, wind speed, and a plain-English description (WMO weather code lookup) |
| **Compare Cities** | Enter 2+ comma-separated cities to find the hottest one right now |
| **Weather Trend** | Enter a city to see the average daily high for the past 3 days and the next 2 days |

Unknown or misspelled cities show a friendly error instead of crashing.

## Tech

Python · Streamlit · requests · NumPy · Open-Meteo Geocoding and Forecast APIs

## How it works

City name → Geocoding API → latitude and longitude → Forecast API → parsed JSON → styled card.

## Run locally

```bash
git clone https://github.com/ArmeenK/api-web-scraping.git
cd api-web-scraping
pip install -r requirements.txt
streamlit run weather_app.py
```

## Project structure

```
weather_app.py          # entry point: sidebar navigation + shared styling
current.py              # Current Weather page
compare_cities.py       # Compare Cities page
forcast_weather.py      # Weather Trend page
weather_api.ipynb       # notebook where the logic was built step by step
.streamlit/config.toml  # theme colors
requirements.txt
```

## Notebook versions

- **Single-city lookup:** geocoding, then current weather
- **Version 1:** multi-city temperatures using a `Temp` class
- **Version 2:** hottest city using `max()` with a `lambda` key
- **Version 3:** current temperature plus past 3-day and next 2-day averages with NumPy

## What I learned

- Chaining two REST APIs and parsing nested JSON
- Handling missing results and bad input
- Classes, lists of objects, and `max()` with `key=lambda`
- List slicing and dictionary lookups (weather codes)
- Streamlit multipage apps and custom CSS with `st.html()`

## Limitations

- The geocoding API matches cities and countries, not states or regions (for example, "Maharashtra" is not found)
- The first geocoding match is used, so ambiguous names may resolve to a different city than intended
- "Trend" means the average of daily highs, not hourly data

## Credits

Weather data by [Open-Meteo.com](https://open-meteo.com/).

## Author

Armeen Kaur, BCA student · [GitHub](https://github.com/ArmeenK)
