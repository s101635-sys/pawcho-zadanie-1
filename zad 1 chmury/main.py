import datetime
import os
import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
import requests

app = FastAPI()

PORT = int(os.getenv("PORT", 8080))
AUTHOR_NAME = "Tomasz Nowak" 


print(f"=== URUCHOMIENIE APLIKACJI ===")
print(f"Data uruchomienia: {datetime.datetime.now().isoformat()}")
print(f"Autor programu: {AUTHOR_NAME}")
print(f"Port TCP: {PORT}")
print(f"==============================")


CITIES = {
    "Lublin": {"lat": 51.2465, "lon": 22.5684, "country": "Polska"},
    "Warszawa": {"lat": 52.2297, "lon": 21.0122, "country": "Polska"},
    "Nowy Jork": {"lat": 40.7128, "lon": -74.0060, "country": "USA"},
    "Londyn": {"lat": 51.5074, "lon": -0.1278, "country": "Wielka Brytania"},
    "Tokio": {"lat": 35.6762, "lon": 139.6503, "country": "Japonia"}
}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Aplikacja Pogodowa</title>
    <style>
        body { font-family: sans-serif; margin: 50px; background-color: #f0f2f5; text-align: center; }
        .card { background: white; padding: 30px; border-radius: 12px; display: inline-block; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        select, button { padding: 12px; margin: 10px; font-size: 16px; border-radius: 6px; border: 1px solid #ccc; }
        button { background-color: #007bff; color: white; border: none; cursor: pointer; }
        button:hover { background-color: #0056b3; }
    </style>
</head>
<body>
    <div class="card">
        <h2>Wybierz lokalizacje</h2>
        <form method="POST" action="/weather">
            <select name="city">
                {% for city in cities %}
                    <option value="{{ city }}">{{ city }} ({{ cities[city].country }})</option>
                {% endfor %}
            </select>
            <button type="submit">Sprawdz pogode</button>
        </form>
        {% if weather %}
            <hr>
            <h3>Pogoda dla: {{ chosen_city }}</h3>
            <p><b>Temperatura:</b> {{ weather.temp }}°C</p>
            <p><b>Predkosc wiatru:</b> {{ weather.wind }} km/h</p>
        {% endif %}
    </div>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def index():
    from jinja2 import Template
    return Template(HTML_TEMPLATE).render(cities=CITIES, weather=None)

@app.post("/weather", response_class=HTMLResponse)
async def get_weather(city: str = Form(...)):
    from jinja2 import Template
    loc = CITIES.get(city)
    weather_data = None
    if loc:
        try:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={loc['lat']}&longitude={loc['lon']}&current_weather=true"
            response = requests.get(url).json()
            if "current_weather" in response:
                weather_data = {
                    "temp": response["current_weather"]["temperature"],
                    "wind": response["current_weather"]["windspeed"]
                }
        except Exception:
            pass
    return Template(HTML_TEMPLATE).render(cities=CITIES, weather=weather_data, chosen_city=city)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=PORT)