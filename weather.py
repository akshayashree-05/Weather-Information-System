
import requests
from weather_utils import get_weather_description
def get_weather(city):
    try:
        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1}
        )
        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("City not found!")
            return

        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]

        # Get weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,weather_code"
            }
        )

        weather_data = weather_response.json()
        current = weather_data["current"]

        print("\n--- WEATHER INFORMATION ---")
        print("City:", city_name)
        print("Temperature:", current["temperature_2m"], "°C")
        print("Humidity:", current["relative_humidity_2m"], "%")
        description = get_weather_description(current["weather_code"])
        print("Weather Condition:", description)

    except requests.exceptions.RequestException:
        print("Connection error. Please try again.")


city = input("Enter city name: ")
get_weather(city)
