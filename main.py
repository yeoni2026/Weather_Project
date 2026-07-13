from weather_api import get_coordinates, get_weather
from controller import weather_forecast

while True:
    try:
        city_name = input("Enter the name of city to check: ")
        geo_data = get_coordinates(city_name)
        weather_data = get_weather(geo_data)
        weather_forecast(weather_data)
        break
    except ValueError as e:
        print(e)
