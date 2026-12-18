import requests


#response = requests.get("http://restcountries.com/v3.1/name/japan")

def fetch_countries(name):
    try:
        response = requests.get('https://api.restcountries.com/countries/v5/name',
        headers={'Authorization' : 'Bearer rc_live_demo'},
        params= {
            'q' : name,
            'response_fields': 'name.common,names.official,capital,region,population,area,languages,currencies', 'limit': 10},
        timeout=10)
        print('Status: ' ,response.status_code)
        return response.json().get('data', {}.get('objects', []))
    except requests.exceptions.RequestException as error:
        print('request failed ',repr(error))
        return None
print(fetch_countries("japan"))    