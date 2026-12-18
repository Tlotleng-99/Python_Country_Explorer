def extract_facts(country):
    name = country.get("country_name", [])
    return{
        "region" : country.get("region", "Not available"),
        "population" : country.get("population", "Not available"),
        "area" : country.get("area", "Not available")
    }

def show_country(facts):
    print(f"Region:  {facts['region']}")
    print(f"Population:  {facts['population']}")
    print(f"Area: {facts['area']}")

