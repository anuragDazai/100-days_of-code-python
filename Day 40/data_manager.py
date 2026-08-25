import requests

class DataManager:
    def __init__(self):
        self.endpoint = "https://api.sheety.co/3e40b394f525b134b9e48068dd5a9b11/flightDreams/headers"
        self.authorization = {
            "Authorization": "Bearer horhorheheohoheorhehsuhdfsjdjhafniucbfhsadnafbds"
        }

    def get_destination_data(self):
        response = requests.get(url=self.endpoint, headers=self.authorization)
        response.raise_for_status()  
        return response.json()

            
        

