"""
Mini Weather Dashboard (No API Key Version)

Goal:
Learn API communication and JSON parsing without needing API keys.

Features:
- Fetch weather data
- Parse JSON
- City search (via coordinates)
- Error handling
"""

import requests


# -------------------------------
# CITY → COORDINATES (MANUAL MAP)
# -------------------------------

# Since Open-Meteo uses latitude/longitude
cities = {
    "delhi": (28.61, 77.23),
    "mumbai": (19.07, 72.87),
    "bangalore": (12.97, 77.59),
    "london": (51.50, -0.12)
}


# -------------------------------
# USER INPUT
# -------------------------------

city = input("Enter city name: ").lower()


# -------------------------------
# VALIDATION
# -------------------------------

if city not in cities:
    print("❌ City not available in demo list.")
    print("Try: Delhi, Mumbai, Bangalore, London")
    exit()


lat, lon = cities[city]


# -------------------------------
# API URL (NO KEY NEEDED)
# -------------------------------

url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"


# -------------------------------
# API REQUEST
# -------------------------------

try:
    print("\nFetching weather data...\n")

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()


# -------------------------------
# ERROR HANDLING
# -------------------------------

except requests.exceptions.RequestException as e:
    print("❌ Error:", e)


else:

    # -------------------------------
    # PARSE JSON DATA
    # -------------------------------

    weather = data["current_weather"]

    temperature = weather["temperature"]
    windspeed = weather["windspeed"]


    # -------------------------------
    # FILTERING LOGIC
    # -------------------------------

    if temperature > 35:
        advice = "🔥 Very hot"
    elif temperature < 10:
        advice = "🧥 Cold weather"
    else:
        advice = "✅ Comfortable weather"


    # -------------------------------
    # OUTPUT
    # -------------------------------

    print("====== WEATHER DASHBOARD ======\n")

    print(f"City        : {city.capitalize()}")
    print(f"Temperature : {temperature}°C")
    print(f"Wind Speed  : {windspeed} km/h")

    print("\nAdvice:", advice)

print("\nProgram finished.")