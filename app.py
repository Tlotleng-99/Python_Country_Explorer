from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

#configurig databse allows you to connect to it
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///countries.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

#pass my app in sql alchemy
db = SQLAlchemy(app)

class Countries(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable = False)
    capital = db.Column(db.String(100))
    region = db.Column(db.String(100))

    def __repr__(self):
        return f"{self.name} - {self.capital}- {self.region}"
    
@app.route('/')
def index():
    return 'hello!'

@app.route('/countries')
def get_countries():
    countries = Countries.query.all()
    output = []
    for country in countries:
        country_data = {'name': country.name, 'capital': country.capital, 'region': country.region}
        output.append(country_data)
    return{"Country" : output}

@app.route("/countries/<int:id>")
def get_country(id):
    country = Countries.query.get_or_404(id)
    return {'name': country.name, 'capital': country.capital, 'region': country.region}
    