import requests

OWN_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
api_key = "a8889f2dd3b5e7d3269d59c5a3df33b3"

weather_params = {
    "lat": 51.507351,
    "lon": -8.127758,
    "appid": api_key,
}

response = requests.get(OWN_Endpoint, params=weather_params)
print(response.json)