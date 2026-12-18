from api import fetch_countries
from display import extract_facts, show_country

def main():
    while True:
        name = input("Country name (or quit): ").strip()
        if name.lower== 'quit':
            break
        if name == "":
            continue
        names = fetch_countries(name)
        if names is None:
            continue
        if not names:
            print(f'Found {len(names)} result(s): \n')
            for name in names:
                show_country(extract_facts(name))
if __name__ == "__main__":
    main()