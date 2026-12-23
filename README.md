# Python_Country_Explorer
# Python Country Explorer

A Python-based application for exploring country information using Flask, SQLAlchemy and SQLite.

## Features

- Display all countries.
- Retrieve a specific country by ID.
- Display country names, capitals and regions.
- Store country information in a SQLite database.
- Return country information as JSON.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Git and GitHub

## Project Structure

```text
Python_Country_Explorer/
├── app.py
├── api.py
├── display.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd Python_Country_Explorer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
flask --app app run --debug
```

Open your browser at:

http://127.0.0.1:5000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page |
| GET | `/countries` | Retrieve all countries |
| GET | `/countries/1` | Retrieve a country by ID |

## Example JSON Response

```json
{
    "name": "South Africa",
    "capital": "Pretoria",
    "region": "Africa"
}
```

## Database

The application uses SQLite and SQLAlchemy to manage country records.

The local database is excluded from GitHub using `.gitignore`.

## Learning Outcomes

- Building REST API endpoints.
- Working with Flask routing.
- Database management using SQLAlchemy.
- Retrieving and displaying database records.
- Managing Python dependencies.
- Version control using Git and GitHub.

## Future Improvements

- Search for countries.
- Filter countries by region.
- Add, update and delete country records.
- Improve the website interface.
- Add unit tests.

## Author

**Kuseni Tlotleng**

Aspiring Cloud Developer