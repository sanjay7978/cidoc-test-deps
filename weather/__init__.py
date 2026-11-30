"""Tiny weather client."""

import requests

API = "https://api.open-meteo.com/v1/forecast"


def build_params(lat: float, lon: float) -> dict:
    return {"latitude": round(lat, 2), "longitude": round(lon, 2), "current_weather": "true"}


def current_temp(lat: float, lon: float, session: requests.Session | None = None) -> float:
    s = session or requests.Session()
    resp = s.get(API, params=build_params(lat, lon), timeout=10)
    resp.raise_for_status()
    return resp.json()["current_weather"]["temperature"]
