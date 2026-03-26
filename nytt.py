import requests

url = "http://127.0.0.1:8000/sitat"
data = {
    "quote":"I am vengeance, I am the night, I am Batman."
}

response = requests.post(url, json=data)
data = response.json()
print(f"{data['message']} - ID:{data['id']}")