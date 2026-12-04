# Snow Radar

**Where's the best skiing this weekend?** Snow Radar ranks 107 ski resorts in Austria, Switzerland, France and Italy with a score from 0 to 100, based on fresh snow, sun, snow depth, wind and temperature.

👉 **https://oskari-dev.github.io/snow-radar/**

- Finds the best resort within your drive time (1–5 h)
- 7-day forecast and score breakdown for every resort
- Route planning, webcam links, favourites, search
- TikTok-ready top-3 image (1080×1920)
- English and German, works offline, installable on your phone

## How it works

- `resorts.json`: list of resorts (name, country, lat, lon, top and base altitude)
- `scripts/fetch.py`: fetches the forecast from Open-Meteo and writes `data.json`
- `.github/workflows/wetter.yml`: runs the script every 3 hours
- `index.html`: the whole app (no build step)

Weather data by [Open-Meteo.com](https://open-meteo.com/) (CC BY 4.0). Forecasts only, always check lift and piste status with the resort.
