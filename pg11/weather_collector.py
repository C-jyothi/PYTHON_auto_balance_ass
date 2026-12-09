
import requests
import csv

# Function to get weather information
def get_weather(city):

    try:
        # Step 1: Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        # Check whether city exists
        if not geo_data.get("results"):
            print(f"{city}: City not found!")
            return None

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]

        # Step 2: Get weather information
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m"
            },
            timeout=10
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        # Step 3: Extract weather details
        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        weather_code = current["weather_code"]

        # Step 4: Convert weather code into description
        descriptions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Foggy",
            51: "Light drizzle",
            61: "Rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Snow",
            80: "Rain showers",
            95: "Thunderstorm"
        }

        description = descriptions.get(weather_code, "Other weather conditions")

        # Store results in a dictionary
        return {
            "City": city_name,
            "Temperature": temperature,
            "Humidity": humidity,
            "Weather": description,
            "Wind Speed": wind_speed
        }

    except requests.exceptions.RequestException:
        print(f"{city}: API or network error!")
        return None

    except (KeyError, IndexError, ValueError):
        print(f"{city}: Unable to process weather data!")
        return None


# Main program
cities = input("Enter city names separated by commas: ").split(",")

results = []

for city in cities:

    city = city.strip()

    if city:
        data = get_weather(city)

        if data:
            results.append(data)

            print("\nCity:", data["City"])
            print("Temperature:", data["Temperature"], "°C")
            print("Humidity:", data["Humidity"], "%")
            print("Weather:", data["Weather"])
            print("Wind Speed:", data["Wind Speed"], "km/h")
            print("------------------------")


# Step 5: Save results into CSV
if results:

    with open("weather_report.csv", "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=results[0].keys())

        writer.writeheader()
        writer.writerows(results)

    print("\nWeather report saved successfully!")

else:
    print("\nNo weather information collected.")
