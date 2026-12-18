import requests


response = requests.get("http://restcountries.com/v3.1/name/japan")
print(response.status_code)
print(response.json())