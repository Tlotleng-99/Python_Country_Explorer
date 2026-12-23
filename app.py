from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask import request, jsonify
app = Flask(__name__)


#configurig databse allows you to connect to it
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///countries.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

#pass my app in sql alchemy
db = SQLAlchemy(app)

#my database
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
#displaying all the countries
@app.route('/countries')
def get_countries():
    countries = Countries.query.all()
    output = []
    for country in countries:
        country_data = {'name': country.name, 'capital': country.capital, 'region': country.region}
        output.append(country_data)
    return{"Country" : output}

#flexibility to choose the project i want
@app.route("/countries/<int:id>")
def get_country(id):
    country = Countries.query.get_or_404(id)
    return {'name': country.name, 'capital': country.capital, 'region': country.region}
    

@app.route('/countries',methods=['POST'])
def add_country():
    data = request.get_json()
    existing_country = Countries.query.filter_by(name=data["name"]
                                                 ).first()
    if existing_country:
        return jsonify({"error": "Country alredy exits"}),409
    
    country= Countries(name= request.json['name'],capital=request.json['capital'], region = request.json['region'])
    db.session.add(country)
    db.session.commit()
    return jsonify({"message": "Country added successfully"}), 201