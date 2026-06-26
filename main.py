import requests
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("API_KEY")
def get_weather(city,country):
    if (len(city.strip())<2 and not city.strip().isalpha()):
        print("Error: City name must be at least 2 characters long and contain only letters.")
        return None
    parameters={
        "q":f"{city},{country}"if country else city,
        "limit":1,
        "appid":API_KEY}
    url ="http://api.openweathermap.org/geo/1.0/direct"
    r=requests.get(url,params=parameters)
    if r.status_code!=200 or not r.json():
        print(f"Error: Unable to fetch data. Status code: {r.status_code}")
        return None
    else:
       try:
        # 2. Try parsing the JSON
        location_data = r.json()[0]
        lat=location_data["lat"]
        lon=location_data["lon"]
        weather_parameters={
            "lat":lat,
            "lon":lon,
            "appid":API_KEY,
            "units":"metric"
        }
        weather_url="https://api.openweathermap.org/data/2.5/weather"
        weather_r=requests.get(weather_url,params=weather_parameters)
        if weather_r.status_code==200:
            weather_data=weather_r.json()
            temp=weather_data["main"]["temp"]
            humidity=weather_data["main"]["humidity"]
            description=weather_data["weather"][0]["description"]
            print(f"The temperature in {city} is {temp}°C.\nThe humidity is {humidity}%.\nWeather description: {description}.")
        else:
            print(f"Error: Unable to fetch weather data. Status code: {weather_r.status_code}")
       except Exception as e: 
         # 3. If r.json() crashes, catch the error and print out the raw text response
        print("Error: The server did NOT return JSON.")
        print("--- ACTUAL SERVER RESPONSE START ---")
        print(f"error:{e}")  # This will show you the HTML error or empty string causing the crash
        print("--- ACTUAL SERVER RESPONSE END ---")
while True:
   city=input("enter City name: or 'exit' to quit: ")
   if city.lower()=="exit":
       break
   country=input("enter Country code (optional):")
   get_weather(city,country)