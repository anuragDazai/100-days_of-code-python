from flight_data import FlightData
from dateutil.relativedelta import relativedelta
import requests
import datetime
import requests_cache



class FlightSearch:
    def __init__(self, flight_data):
        self.api_key = "713e14af8a6f05b243b04c1eccacbcffb7840f5fbed2844e4bd5013e1af9d6a9"
        self.end_point = "https://serpapi.com/search?engine=google"
        self.flight_data = flight_data
        self.all_structured_flights = []
        self.session = requests_cache.CachedSession('flight_search_cache2', expire_after=3600)  # Cache for 1 hour   

    def get_flight_search(self):
        today = datetime.date.today()
        
        # Generate one search date per month for the next 5 months
        search_dates = [
            (today + relativedelta(months=i)).strftime("%Y-%m-%d")
            for i in range(1, 6)  # next 5 months, starting next month
        ]

        for item in self.flight_data:
            for outbound_date in search_dates:
                params = {
                    "engine": "google_flights",
                    "departure_id": "DEL",
                    "currency": "INR",
                    "hl": "en",
                    "type": 2,
                    "gl": "in",
                    "outbound_date": outbound_date,
                    "api_key": self.api_key,
                    "arrival_id": item['iataCode']
                }
                response = requests.get(url=self.end_point, params=params)
                data = response.json()
                self.find_cheap_flights(data)

        return self.all_structured_flights

    def find_cheap_flights(self, data):
        # Convert incoming data to a single iterable list framework if single dict passed
        data_list = data if isinstance(data, list) else [data]

        for destination_block in data_list:
            
            # 1. Safe Processing Loop for "best_flights"
            if "best_flights" in destination_block:
                for option in destination_block["best_flights"]:
                    # Prevent KeyError by fallback retrieving with .get()
                    price = option.get("price")
                    
                    # Skip unpriced or sold-out seats smoothly
                    if price is None:
                        continue
                        
                    flight_legs = option["flights"]
                    first_leg = flight_legs[0]
                    last_leg = flight_legs[-1]
                    
                    airlines = ", ".join(list(set([f["airline"] for f in flight_legs])))

                    self.all_structured_flights.append({
                        "airline": airlines,
                        "price": price,
                        "departure_airport": first_leg["departure_airport"]["id"],
                        "arrival_airport": last_leg["arrival_airport"]["id"],         
                        "departure_time": first_leg["departure_airport"]["time"],
                        "arrival_time": last_leg["arrival_airport"]["time"],
                        "category": "Best Flight"
                    })

            # 2. Safe Processing Loop for "other_flights"
            if "other_flights" in destination_block:
                for option in destination_block["other_flights"]:
                    price = option.get("price")
                    
                    if price is None:
                        continue
                        
                    flight_legs = option["flights"]
                    first_leg = flight_legs[0]
                    last_leg = flight_legs[-1]
                    
                    airlines = ", ".join(list(set([f["airline"] for f in flight_legs])))

                    self.all_structured_flights.append({
                        "airline": airlines,
                        "price": price,
                        "departure_airport": first_leg["departure_airport"]["id"],
                        "arrival_airport": last_leg["arrival_airport"]["id"],         
                        "departure_time": first_leg["departure_airport"]["time"],
                        "arrival_time": last_leg["arrival_airport"]["time"],
                        "category": "Other Flight"
                    })