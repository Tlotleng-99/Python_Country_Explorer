import pytest
from flask import Flask
from app import db
from api import app


@pytest.fixture
def client():
    test_app = Flask(__name__)

    test_app.config["TESTING"] = True
    test_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    test_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(test_app)

    for rule in app.url_map.iter_rules():
        if rule.endpoint != "static":
            test_app.add_url_rule(
                rule.rule,
                endpoint=rule.endpoint,
                view_func=app.view_functions[rule.endpoint],
                methods=rule.methods
            )

    with test_app.app_context():
        db.create_all()

        with test_app.test_client() as client:
            yield client

        db.session.remove()
        db.drop_all()