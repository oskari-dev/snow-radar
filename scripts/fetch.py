"""Holt die Wettervorhersage fuer alle Skigebiete von Open-Meteo und speichert sie als data.json.
Laeuft automatisch alle 3 Stunden per GitHub Actions. Test: python3 scripts/fetch.py beispiel.json"""
import json, sys, urllib.parse, urllib.request, datetime

R = json.load(open("resorts.json", encoding="utf-8"))
elev = lambda r: round(r[5] + (r[4] - r[5]) * 0.65)
DAILY = "snowfall_sum,temperature_2m_max,temperature_2m_min,wind_gusts_10m_max,sunshine_duration,daylight_duration"

def fetch():
    q = urllib.parse.urlencode({
        "latitude": ",".join(str(r[2]) for r in R), "longitude": ",".join(str(r[3]) for r in R),
        "elevation": ",".join(str(elev(r)) for r in R), "daily": DAILY, "hourly": "snow_depth",
        "past_days": 3, "forecast_days": 8, "timezone": "Europe/Berlin"})
    req = urllib.request.Request("https://api.open-meteo.com/v1/forecast?" + q, headers={"User-Agent": "snow-radar"})
    with urllib.request.urlopen(req, timeout=120) as f:
        return json.load(f)

d = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else fetch()
if isinstance(d, dict):
    d = [d]
if len(d) != len(R):
    sys.exit(f"Erwartet {len(R)} Orte, bekommen {len(d)}")

rnd = lambda a, n=1: [None if v is None else round(v, n) for v in a]
out = {"updated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
       "n": len(R), "time": d[0]["daily"]["time"], "r": []}
for x in d:
    D, dep = x["daily"], x["hourly"]["snow_depth"]
    out["r"].append({"sf": rnd(D["snowfall_sum"]), "tx": rnd(D["temperature_2m_max"]), "tn": rnd(D["temperature_2m_min"]),
                     "g": rnd(D["wind_gusts_10m_max"], 0), "sun": rnd(D["sunshine_duration"], 0), "day": rnd(D["daylight_duration"], 0),
                     "dep": rnd([dep[i * 24 + 12] if i * 24 + 12 < len(dep) else None for i in range(len(D["time"]))], 2)})
json.dump(out, open("data.json", "w"), separators=(",", ":"))
print(f"data.json geschrieben: {len(R)} Skigebiete, Stand {out['updated']}")
