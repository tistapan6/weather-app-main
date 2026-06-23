import requests

try:
    user_input = input("Enter city name: ")
    api_key = "2eddde764fa53eb6d2c5eeadfed616d3"
    api_url = f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&appid={api_key}&units=metric"
    weather_data = requests.get(api_url)

    weather = weather_data.json()['weather'][0]['main']
    description = weather_data.json()['weather'][0]['description']
    temp = weather_data.json()['main']['temp']
    feels_like = weather_data.json()['main']['feels_like']
    humidity = weather_data.json()['main']['humidity']
    wind = weather_data.json()['wind']['speed']
except Exception as e:
    user_input = "Unknown"
    weather = "N/A"
    description = "N/A"
    temp = "N/A"
    feels_like = "N/A"
    humidity = "N/A"
    wind = "N/A"
    
print(f"\nWeather in {user_input.capitalize()}:")
print(f"Conition: {weather}")
print(f"Temperature: {temp}°C (Feels like {feels_like}°C)")
print(f"Condition: {description}")
print(f"Humidity: {humidity}%")
print(f"Wind Speed: {wind} m/s")
