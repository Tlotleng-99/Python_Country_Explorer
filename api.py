from flask import Flask, request
from flask import request, jsonify
app = Flask(__name__)
from app import app, db, Countries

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
@app.route('/countries/<int:id>', methods=['PUT'])
def update_country(id):
    data = request.get_json()
    country = db.session.get(Countries, id)
    if country is None:
        return jsonify({"error": "databse already exits"}),404

    country= Countries(name = request.json['name'], capital = request.json['capital'],region = request.json['region'])
    db.session.commit()
    return jsonify({"message": "Country updated successfully"}), 200

@app.route('/countries/<int:id>', methods=['DELETE'])
def delete_country(id):
    country =db.session.get(Countries, id)
    if country is None:
        return jsonify({"error": "Country does not exits"}), 404
    db.session.delete(country)
    db.session.commit()
    return jsonify({"message": "Country has been deleted successfully"}),200
    
    

