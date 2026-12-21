
import requests

API_KEY = "YOUR_API_KEY"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]

            print("\n----- WEATHER INFORMATION -----")
            print("City:", city)
            print("Temperature:", temperature, "°C")
            print("Humidity:", humidity, "%")
            print("Weather Condition:", condition)

        else:
            print("City not found or API error.")

    except requests.exceptions.RequestException:
        print("Unable to connect. Check your internet connection.")


city = input("Enter city name: ")
get_weather(city)

