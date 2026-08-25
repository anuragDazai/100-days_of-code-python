import datetime
import requests

USERNAME = "dazai"
TOKEN = "imnotsayingitsatokenbutitstoken"
GRAPH_ID = "graph1"

pixela_endpoint = "https://pixe.la/v1/users"
user_params = {
    "token": TOKEN,
    "username": USERNAME ,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Productive Days",
    "unit": "day",
    "type": "int",
    "color": "ajisai"
}

headers = { # so headers are used as an additional layer of security, so that even if someone gets hold of the token, they won't be able to use it without the correct headers, headers contains the information we don't need to be exposed on public url and other security measures, so we can use headers to add an extra layer of security to our API requests.
    "X-USER-TOKEN": TOKEN
}

'''
Headers
# Notes
1. The header sits at the front of the packet to serve as a Translator Flag. It explicitly tells the computer's CPU: "Stop guessing. The binary data right behind me is a JSON string. Parse it using your UTF-8 text decoder layout.
2. helps not to expose the valuable information in the public url but we can send it in the header, so that it won't be visible in the url and it will be more secure, so we can use headers to add an extra layer of security to our API requests.
'''
# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

pixel_post_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"
today = datetime.datetime.now()
pixel_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": "1"
}
# response = requests.post(url=pixel_post_endpoint, json=pixel_data, headers=headers)
# print(response.text)

# PUT AND DELETE REQUESTS

update_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"
update_data = {
    "quantity": "2"
}
# response = requests.put(url=update_endpoint, json=update_data, headers=headers)# we are using headers for the token
# print(response.text)

update_graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"
update_graph_data = {
    "unit": "hours"
}
# response = requests.put(url=update_graph_endpoint, json=update_graph_data, headers=headers)
# print(response.text)

delete_pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"
response = requests.delete(url=delete_pixel_endpoint, headers=headers)
print(response.text)