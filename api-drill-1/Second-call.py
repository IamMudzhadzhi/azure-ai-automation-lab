import requests 
import json

API_KEY = "rc_live_81659fc5e88b46cf98fcdbbc07691c01"

response = requests.get("https://api.restcountries.com/currencies/v1/convert?from=USD&to=EUR&amount=100", headers={'Authorization': f'Bearer {API_KEY}'})

data = response.json()

with open("results.json", "w") as file:
    json.dump(data, file, indent = 2)


