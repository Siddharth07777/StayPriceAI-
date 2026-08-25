import json

import pytest

import app as flask_app_module

VALID_FORM = {
    "property_type": "Apartment",
    "room_type": "Entire home/apt",
    "bedrooms": "2",
    "beds": "2",
    "amenities": "10",
    "accommodates": "4",
    "bathrooms": "1",
    "bed_type": "Real Bed",
    "cancellation_policy": "strict",
    "cleaning_fee": "True",
    "city": "NYC",
    "host_has_profile_pic": "t",
    "host_identity_verified": "t",
    "host_response_rate": "95",
    "instant_bookable": "t",
    "latitude": "40.7128",
    "longitude": "-74.0060",
    "number_of_reviews": "25",
    "review_scores_rating": "90",
}

VALID_API_PAYLOAD = {
    "property_type": "Apartment",
    "room_type": "Entire home/apt",
    "amenities": 10,
    "accommodates": 4,
    "bathrooms": 1,
    "bed_type": "Real Bed",
    "cancellation_policy": "strict",
    "cleaning_fee": "True",
    "city": "NYC",
    "host_has_profile_pic": "t",
    "host_identity_verified": "t",
    "host_response_rate": "95",
    "instant_bookable": "t",
    "latitude": 40.7128,
    "longitude": -74.0060,
    "number_of_reviews": 25,
    "review_scores_rating": 90,
    "bedrooms": 2,
    "beds": 2,
}


@pytest.fixture
def client():
    flask_app_module.app.config["TESTING"] = True
    with flask_app_module.app.test_client() as client:
        yield client


def test_home_get_renders_form(client):
    resp = client.get("/")
    assert resp.status_code == 200


def test_home_post_valid_form_returns_price(client):
    resp = client.post("/", data=VALID_FORM)
    assert resp.status_code == 200
    assert b"Your Airbnb Room Price will be" in resp.data


def test_home_post_missing_field_returns_400(client):
    incomplete_form = dict(VALID_FORM)
    del incomplete_form["city"]
    resp = client.post("/", data=incomplete_form)
    assert resp.status_code == 400


def test_predict_api_valid_payload_returns_price(client):
    resp = client.post("/predict_api", json={"data": VALID_API_PAYLOAD})
    assert resp.status_code == 200
    body = resp.get_json()
    assert "predicted_price_usd" in body
    assert body["predicted_price_usd"] > 0


def test_predict_api_missing_data_key_returns_400(client):
    resp = client.post("/predict_api", json={"wrong_key": {}})
    assert resp.status_code == 400


def test_predict_api_bad_field_returns_400(client):
    bad_payload = dict(VALID_API_PAYLOAD)
    del bad_payload["city"]
    resp = client.post("/predict_api", json={"data": bad_payload})
    assert resp.status_code == 400


def test_404_page(client):
    resp = client.get("/this-route-does-not-exist")
    assert resp.status_code == 404
