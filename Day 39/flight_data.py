from data_manager import DataManager

class FlightData:
    def __init__(self, managed_data):
        self.data = managed_data # we are getting the data from the data manager and storing it in the flight data class

    def get_flight_data(self):
        flight_data = []
        for item in self.data['headers']: # we are looping throught the json we got to form a list of dictionaries with the data we need
            flight_data.append({
                'city': item['city'],
                'iataCode': item['lataCode'],
                'lowestPrice': item['lowestPrice']
            })
        return flight_data # returns a list of dictionaries with the data we need to search a flight
    
   