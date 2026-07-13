from dotenv import load_dotenv
import requests
import os


load_dotenv()
api_key = os.getenv("OPENWEATHER_API_KEY")

city_name = input("조회할 도시 이름을 입력해주세요: ")
url1 = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=1&appid={api_key}"
geo_response = requests.get(url1)
geo_data = geo_response.json()

lat = geo_data[0]['lat']
lon = geo_data[0]['lon']
url2 = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
weather_response = requests.get(url2)
weather_data = weather_response.json()

temp = weather_data['main']['temp']
print(temp)

