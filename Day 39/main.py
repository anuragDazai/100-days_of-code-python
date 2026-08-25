from flight_data import FlightData
from flight_search import FlightSearch
from data_manager import DataManager
from notification_manager import NotificationManager
  
    

data_manager = DataManager()
flight_data = FlightData(data_manager.get_destination_data())

# This returns a list of dictionaries [{}, {}, {}]
flight_search = FlightSearch(flight_data.get_flight_data()).get_flight_search() 

class FindCheapFlights:
    def __init__(self, flight_search_results):
        self.flights = flight_search_results # This is a list of structured flights

    def get_absolute_cheapest(self):
        # Handle the case where no flights were returned at all to avoid a ValueError
        if not self.flights:
            print("No flights found for the specified dates and destinations.")
            return None
        
        # Use min() with a lambda key targeting the 'price' field
        cheapest_flight = min(self.flights, key=lambda flight: flight["price"])
        return cheapest_flight

# Instantiate and run
finder = FindCheapFlights(flight_search)
cheapest = finder.get_absolute_cheapest()
notification = NotificationManager(cheapest).send_notification()

print(f"Absolute Cheapest Flight: {cheapest}")