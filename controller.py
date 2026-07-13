def weather_forecast(weather_data):
    city = weather_data['name']
    temp = weather_data['main']['temp']
    desc = weather_data['weather'][0]['description']
    humid = weather_data['main']['humidity']
    print(f"The weather in {city} is {desc}, {temp}°C with {humid}% humidity.")