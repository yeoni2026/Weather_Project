import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENWEATHER_API_KEY")
def get_coordinates(city_name):
    url1 = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=1&appid={api_key}"
    geo_response = requests.get(url1)
    geo_data = geo_response.json()
    if geo_data:
        return geo_data
    else : 
        raise ValueError(f"그런 이름의 도시를 찾지 못했어요.")
    
def get_weather(geo_data):
    lat = geo_data[0]['lat']
    lon = geo_data[0]['lon']
    url2 = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    weather_response = requests.get(url2)
    return weather_response.json()