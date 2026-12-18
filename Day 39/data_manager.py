import os
import requests

class DataManager:
    def __init__(self):
        self.endpoint = os.environ["FLIGHT_TRACKER_SHEETY_ENDPOINT"]
        self.authorization = {
            "Authorization": f"Bearer {os.environ['SHEETY_BEARER_TOKEN']}"
        }

    def get_destination_data(self):
        response = requests.get(url=self.endpoint, headers=self.authorization)
        response.raise_for_status()  
        return response.json()

            
        

