#STEP 1: Make a Web Call to a REST API
from dbm import error

import requests
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

print(response.status_code)
print(response.json())

#This is a Web Call to a REST API using the requests library in Python. The code sends a GET request to the specified URL, which returns a JSON response containing a to-do item. The status code of the response is printed, followed by the JSON content of the response.

#Step 2: pick out one value and save the result to a file
import json
import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
data = response.json()

print(data["title"])

with open("result.json", "w") as file:
    json.dump(data, file, indent=2)

print("Saved to result.json")

#ON MY OWN THIS TIME:
import json
import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
data = response.json()

print(data["id"], data["title"], data["completed"])

with open("result.json", "w") as file:
          json.dump(data, file, indent=2)

print('saved to result.json')

#Step 3: handle a failed call
import requests
url = "https://jsonplaceholder.typicode.com/todos/1"  # 

try: 
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(data["title"])
except requests.exceptions.RequestException as error:
  print("The call failed:", error)

#Step 4: put the project on GitHub