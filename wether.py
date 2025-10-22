import requests
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Replace with your WeatherAPI.com key
API_KEY = "d316b609c3e44c9b8dd95022251510"
BASE_URL = "https://api.weatherapi.com/v1/current.json"

def get_weather(city):
    params = {"key": API_KEY, "q": city}
    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        response.raise_for_status()  # raise exception for HTTP errors
        data = response.json()

        location = data['location']
        current = data['current']

        print(f"\n{Fore.CYAN}Weather in {location['name']}, {location['country']}:")
        print(f"{Fore.YELLOW}Temperature: {current['temp_c']}°C")
        print(f"{Fore.GREEN}Condition: {current['condition']['text']}")
        print(f"{Fore.MAGENTA}Humidity: {current['humidity']}%")
        print(f"{Fore.BLUE}Wind: {current['wind_kph']} kph\n")

    except requests.exceptions.HTTPError as http_err:
        print(f"{Fore.RED}HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"{Fore.RED}Request error: {req_err}")
    except KeyError:
        print(f"{Fore.RED}City '{city}' not found or API response invalid!{Style.RESET_ALL}")

def main():
    print(f"{Fore.CYAN}=== Weather CLI App ==={Style.RESET_ALL}")
    city = input("Enter city name (e.g., Delhi or Mirzapur): ")
    get_weather(city.strip())

if __name__ == "__main__":
    main()
