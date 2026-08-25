# A. GET (Read)
# Description: Requests data from a specified resource. It is strictly used to retrieve information and should not modify any data on the server.
# Real-World Example: Opening Google Finance to check a stock price, or your Python script calling requests.get(STOCK_ENDPOINT).
# Data Payload: Data is sent in the URL string itself as Query Parameters (e.g., ?symbol=TSLA&apikey=123).

# B. POST (Create)
# Description: Sends data to a server to create a new resource.
# Real-World Example: Typing a password and clicking "Log In", submitting a new post on a forum, or signing up for an API key.
# Data Payload: Data is securely hidden inside the Request Body (often as JSON or form data), not visible in the URL.

# C. PUT (Update/Replace)
# Description: Sends data to a server to update an existing resource, or create it if it doesn't exist yet. Crucially, PUT replaces the entire target resource with the new payload.
# Real-World Example: Updating your user profile information where you submit your name, email, and location all over again to overwrite the old profile database file.

# D. PATCH (Partial Update)
# Description: Applies partial modifications to a resource. Unlike PUT, it doesn’t replace everything; it only changes the specific fields you send.
# Real-World Example: Changing only your account password. You send a PATCH request with just the new password string, leaving your username and profile picture untouched.

# E. DELETE (Delete)
# Description: Deletes the specified resource from the server database completely.
# Real-World Example: Deleting a saved watch-list stock ticker from your portfolio app or clicking "Delete Account".

# Post example

import requests

pixela_endpoint = "https://pixe.la/v1/users"
user_params = {
    "token": "imnotsayingitsatokenbutitstoken",
    "username": "dazai",
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

response = requests.post(url=pixela_endpoint, json=user_params)
print(response.text)

# so we use json to post the data needed for the API and proceed further more
