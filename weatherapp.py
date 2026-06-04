import requests

class WeatherFetcher:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):
        params = {
            'q': city,
            'appid': self.api_key,
            'units': 'metric'
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            city_name = data['name']
            temp = data['main']['temp']
            humidity = data['main']['humidity']
            weather_desc = data['weather'][0]['description']

            print(f"\nWeather in {city_name}")
            print(f"Temperature: {temp}°C")
            print(f"Humidity: {humidity}%")
            print(f"Condition: {weather_desc.title()}")

        except requests.exceptions.HTTPError:
            print("Error: City not found. Check spelling and try again.")
        except requests.exceptions.ConnectionError:
            print("Error: No internet connection.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    API_KEY = "b1c9dabd20cdfec08895d28aa4c409bf"

    city = input("Enter city name: ")
    weather = WeatherFetcher(API_KEY)
    weather.get_weather(city)