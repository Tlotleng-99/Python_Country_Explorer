from flask import request, jsonify
from app import app, db, Countries


@app.route('/')
def index():
    return 'hello!'


# GET all countries
@app.route('/countries', methods=['GET'])
def get_countries():
    countries = Countries.query.all()
    output = []

    for country in countries:
        country_data = {
            'id': country.id,
            'name': country.name,
            'capital': country.capital,
            'region': country.region
        }
        output.append(country_data)

    return jsonify({"Country": output}), 200


# GET a country by ID
@app.route('/countries/<int:id>', methods=['GET'])
def get_country(id):
    country = db.session.get(Countries, id)

    if country is None:
        return jsonify({"error": "Country does not exist"}), 404

    return jsonify({
        "id": country.id,
        "name": country.name,
        "capital": country.capital,
        "region": country.region
    }), 200


# POST - Create a country
@app.route('/countries', methods=['POST'])
def add_country():
    data = request.get_json()

    existing_country = Countries.query.filter_by(
        name=data["name"]
    ).first()

    if existing_country:
        return jsonify({"error": "Country already exists"}), 409

    country = Countries(
        name=data["name"],
        capital=data["capital"],
        region=data["region"]
    )

    db.session.add(country)
    db.session.commit()

    return jsonify({
        "message": "Country added successfully",
        "id": country.id
    }), 201


# PUT - Update a country
@app.route('/countries/<int:id>', methods=['PUT'])
def update_country(id):
    data = request.get_json()
    country = db.session.get(Countries, id)

    if country is None:
        return jsonify({"error": "Country does not exist"}), 404

    country.name = data["name"]
    country.capital = data["capital"]
    country.region = data["region"]

    db.session.commit()

    return jsonify({
        "message": "Country updated successfully"
    }), 200


# DELETE - Delete a country
@app.route('/countries/<int:id>', methods=['DELETE'])
def delete_country(id):
    country = db.session.get(Countries, id)

    if country is None:
        return jsonify({"error": "Country does not exist"}), 404

    db.session.delete(country)
    db.session.commit()

    return jsonify({
        "message": "Country has been deleted successfully"
    }), 200