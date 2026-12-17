import subprocess
import time
from pathlib import Path
from urllib.request import urlopen
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
server = subprocess.Popen(["npm", "run", "dev", "--", "--port", "4175", "--strictPort"], cwd=root / "weather-app")
base = "http://127.0.0.1:4175"
try:
    for _ in range(60):
        try:
            with urlopen(base, timeout=1):
                break
        except OSError:
            time.sleep(0.25)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        place = {"id": 1, "name": "Hyderabad", "admin1": "Telangana", "country": "India", "latitude": 17.4, "longitude": 78.5}
        dates = [f"2026-12-{i:02}" for i in range(17,24)]
        weather = {"current":{"time":"2026-12-17T10:00","temperature_2m":26,"apparent_temperature":27,"relative_humidity_2m":50,"wind_speed_10m":8,"weather_code":0},"daily":{"time":dates,"weather_code":[0]*7,"temperature_2m_min":[18]*7,"temperature_2m_max":[28]*7,"precipitation_probability_max":[10]*7}}
        geo = "**/v1/search?*"
        forecast = "**/v1/forecast?*"
        page.route(geo, lambda route: route.fulfill(json={"results":[place]}, headers={"Access-Control-Allow-Origin":"*"}))
        page.route(forecast, lambda route: route.fulfill(json=weather, headers={"Access-Control-Allow-Origin":"*"}))
        page.goto(base)
        page.get_by_role("button", name="Search").click()
        page.get_by_role("button", name="Hyderabad, Telangana, India").click()
        expect(page.get_by_role("heading", name="7-day forecast")).to_be_visible()
        expect(page.get_by_text("26°C",exact=True)).to_be_visible()
        expect(page.get_by_text("2026-12-23",exact=False)).to_be_visible()
        page.unroute(geo)
        page.unroute(forecast)
        page.route(geo, lambda route: route.abort())
        page.route(forecast, lambda route: route.abort())
        page.reload()
        page.get_by_role("button", name="Search").click()
        page.get_by_role("button", name="Hyderabad, Telangana, India").click()
        expect(page.get_by_text("Offline or API unavailable:",exact=False)).to_be_visible()
        expect(page.get_by_role("heading", name="7-day forecast")).to_be_visible()
        browser.close()
        print("Weather forecast and cached fallback passed using mocked API responses.")
finally:
    server.terminate()
    try:
        server.wait(timeout=5)
    except subprocess.TimeoutExpired:
        server.kill()
