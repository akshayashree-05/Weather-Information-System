
def get_weather_description(code):
    weather_conditions = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Slight Snow",
        80: "Rain Showers",
        95: "Thunderstorm"
    }

    return weather_conditions.get(code, "Unknown Weather")
