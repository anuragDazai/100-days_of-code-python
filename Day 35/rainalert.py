import os
import requests


MY_LATITUDE = float(os.environ["WEATHER_LATITUDE"])
MY_LONGITUDE = float(os.environ["WEATHER_LONGITUDE"])
MY_API_KEY = os.environ["WEATHER_API_KEY"]

url = "http://api.weatherapi.com/v1/forecast.json "
parameters = {
    "key": MY_API_KEY,
    "q": f"{MY_LATITUDE},{MY_LONGITUDE}",
    "aqi": "no",
    "days":"1"
}

response = requests.get(url=url, params=parameters)
response.raise_for_status()
data = response.json()
# print(data)
# city = data["location"]["name"]
# actual_temp = data["current"]["temp_c"]
# feels_like = data["current"]["feelslike_c"]
# condition = data["current"]["condition"]["text"]
weather_code = data["forecast"]["forecastday"][0]["hour"]
rain_code = {}
rain_time = []

for hour in weather_code:
	weather_code = hour["condition"]["code"]
	time = hour["time"].split(" ")[1]
	rain_code[time] = weather_code

# print(rain_code)

def will_rain(time_dict: dict) -> list:
    """Scans the time matrix and returns a list of specific rainy hours."""
    times_it_will_rain = []  # Initialize inside local scope safely
    
    for time, code in time_dict.items():
        if (1180 <= code <= 1201) or (1240 <= code <= 1246) or (1273 <= code <= 1276) or code == 1063:
            times_it_will_rain.append(time)
            
    return times_it_will_rain  # Hand the list back to the main thread

rain_hours = will_rain(rain_code)


if len(rain_hours) == 0:
    print("No rain expected today")
else:
    print("Bring an umbrella!")
    print(f"Rain is expected at the following times: {', '.join(rain_hours)}")