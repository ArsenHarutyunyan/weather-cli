import requests

API_KEY = "your_openweather_key"  # openweathermap.org (free)
CITY    = "London"

def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    r = requests.get(url).json()
    if r.get("cod") != 200:
        print("City not found")
        return
    temp = r["main"]["temp"]
    desc = r["weather"][0]["description"]
    print(f"Weather in {city}: {temp}C, {desc}")

if __name__ == "__main__":
    get_weather(CITY)
