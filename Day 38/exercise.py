import os
import requests
import datetime

API_KEY = os.environ["NUTRITIONIX_API_KEY"]
APP_ID = os.environ["NUTRITIONIX_APP_ID"]
sheety_endpoint = os.environ["SHEETY_WORKOUTS_ENDPOINT"]


url = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"

user_input = input("What exercise did you do? ")


headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
    "Content-Type": "application/json"
}

body = {
    "query": user_input,
    "weight_kg": float(os.environ["NUTRITIONIX_WEIGHT_KG"]),
    "height_cm": float(os.environ["NUTRITIONIX_HEIGHT_CM"]),
    "age": int(os.environ["NUTRITIONIX_AGE"]),
    "gender": os.environ["NUTRITIONIX_GENDER"]
}

response = requests.post(url, json=body, headers=headers)

data = response.json()
calories = data["exercises"][0]["nf_calories"]
exercise = data["exercises"][0]["name"]
duration = data["exercises"][0]["duration_min"]

authorization = {
    "Authorization": f"Bearer {os.environ['SHEETY_BEARER_TOKEN']}"
}
sheety_body = {
    "workout": {
        "date": datetime.datetime.now().strftime("%Y-%m-%d"),   
        "time": datetime.datetime.now().strftime("%H:%M:%S"),
        "exercise": exercise,
        "duration": duration,
        "calories":calories
    }
}
sheety_response = requests.post(sheety_endpoint, json=sheety_body, headers=authorization)
print(sheety_response.text)