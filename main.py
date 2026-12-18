import requests


#response = requests.get("http://restcountries.com/v3.1/name/japan")

def fetch_countries(name):
    try:
        response = requests.get("http://restcountries.com/v3.1/name/japan",
        params= {'fields': 'name,capital,region,population,area,languages,currencies'},
        timeout=10)
        print('Status: ' ,response.status_code)
        return response.json().get('docs', [])
    except requests.exceptions.RequestException as error:
        print('request failed ',repr(error))
        return None
print(fetch_countries("Tokyo"))    