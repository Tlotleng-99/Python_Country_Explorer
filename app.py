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
    
