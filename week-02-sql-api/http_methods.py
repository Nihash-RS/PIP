import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

print(response.status_code)
print(response.json())

import requests

url = "https://jsonplaceholder.typicode.com/users"

data = {
    "name": "Nihash",
    "email": "nihash@gmail.com"
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.json())

