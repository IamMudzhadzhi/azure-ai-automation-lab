#Hande Errors
import requests 

url = "https://jsonplaceholder.typicode.com/todos/1"

try: 

    response = requests.get(url, timeout = 10)
    response.raise_for_status
    data = response.json()

    print(data["title"])

except requests.exceptions.RequestException as error:
    print("The call failed:" , error)


#STEPS TO UPLOAD TO GITHUB USING POWERSHELL
#git status
#git add
#git commit -m "ADD FILES TO REPOSITORY"
#git push