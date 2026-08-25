import requests


parameters = { # some API need parameters to get the data, we can pass them in the request, parameters are the specific data request we want from the API.
    "lat": 51.5072,
    "lng": 0.1276,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
data = response.json()
sunrise = data["results"]["sunrise"]
sunset = data["results"]["sunset"]
print(f"Sunrise: {sunrise}, Sunset: {sunset}")
response.raise_for_status()

# https://api.sunrise-sunset.org/json?lat=36.7201600&lng=-4.4203400. This is the URL with the parameters we passed in. We can see that the parameters are added to the URL as query parameters, here after "?" we put the longitude and latitude. We can also see that the parameters are separated by "&" if we have multiple parameters. In this case, we have three parameters: lat, lng, and formatted.