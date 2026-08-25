import requests
import datetime

API_KEY = "nix_live_nvtRIxprBSoJefOPmoygP6k62KBKqGiL"
APP_ID = "app_23d09688b95d4a8899fe6cae"
sheety_endpoint = "https://api.sheety.co/3e40b394f525b134b9e48068dd5a9b11/workoutDetails/workouts"


url = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"

user_input = input("What exercise did you do? ")


headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
    "Content-Type": "application/json"
}

body = {
    "query": user_input,
    "weight_kg": 70,
    "height_cm": 175,
    "age": 30,
    "gender": "male"
}

response = requests.post(url, json=body, headers=headers)

data = response.json()
calories = data["exercises"][0]["nf_calories"]
exercise = data["exercises"][0]["name"]
duration = data["exercises"][0]["duration_min"]

aurthorization = {
    "Authorization": "Bearer jdifljaidlfklundihifha;neiyiyifhaishfudgugabrfgdjhabgf"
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
sheety_response = requests.post(sheety_endpoint, json=sheety_body, headers=aurthorization)
print(sheety_response.text)