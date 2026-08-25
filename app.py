"""
StayPriceAI - Flask web app for Airbnb listing price prediction.

Loads the trained CatBoost model + preprocessor from Artifacts/ and serves
predictions through a simple HTML form (/) and a JSON API (/predict_api).
"""

import math
import os

from flask import Flask, request, jsonify, render_template

from src.Airbnb.exception import customexception
from src.Airbnb.logger import logging
from src.Airbnb.pipelines.Prediction_Pipeline import CustomData, PredictPipeline

app = Flask(__name__)

# Debug mode is controlled by an env var, never hardcoded - must be OFF in production.
app.config["DEBUG"] = os.environ.get("FLASK_DEBUG", "false").lower() == "true"

predict_pipeline = PredictPipeline()


def to_dollar_price(log_price: float) -> float:
    """The model was trained on log_price, so convert back to a real dollar amount."""
    return round(math.exp(log_price), 2)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html", result=None)

    try:
        form = request.form
        data = CustomData(
            property_type=form["property_type"],
            room_type=form["room_type"],
            amenities=int(form["amenities"]),
            accommodates=int(form["accommodates"]),
            bathrooms=int(form["bathrooms"]),
            bed_type=form["bed_type"],
            cancellation_policy=form["cancellation_policy"],
            cleaning_fee=form["cleaning_fee"],
            city=form["city"],
            host_has_profile_pic=form["host_has_profile_pic"],
            host_identity_verified=form["host_identity_verified"],
            host_response_rate=form["host_response_rate"],
            instant_bookable=form["instant_bookable"],
            latitude=float(form["latitude"]),
            longitude=float(form["longitude"]),
            number_of_reviews=int(form["number_of_reviews"]),
            review_scores_rating=int(form["review_scores_rating"]),
            bedrooms=int(form["bedrooms"]),
            beds=int(form["beds"]),
        )
        df = data.get_data_as_dataframe()
        log_price = predict_pipeline.predict(df)[0]
        price = to_dollar_price(log_price)

        return render_template("index.html", result=f"${price:,.2f}")

    except KeyError as e:
        logging.info(f"Missing form field: {e}")
        return render_template("error.html", error_message=f"Missing field: {e}"), 400
    except ValueError as e:
        logging.info(f"Invalid input value: {e}")
        return render_template("error.html", error_message="Please check your input values and try again."), 400
    except customexception as e:
        logging.info(f"Prediction pipeline error: {e}")
        return render_template("error.html", error_message="Something went wrong while predicting the price."), 500
    except Exception as e:
        logging.info(f"Unexpected error: {e}")
        return render_template("error.html", error_message="An unexpected error occurred."), 500


@app.route("/predict_api", methods=["POST"])
def predict_api():
    """JSON API: POST a JSON body {"data": {<19 CustomData fields>}}"""
    try:
        payload = request.get_json(force=True)
        if not payload or "data" not in payload:
            return jsonify({"error": "Request body must be {'data': {...}}"}), 400

        data = CustomData(**payload["data"])
        df = data.get_data_as_dataframe()
        log_price = predict_pipeline.predict(df)[0]

        return jsonify(
            {
                "predicted_log_price": float(log_price),
                "predicted_price_usd": to_dollar_price(log_price),
            }
        )

    except TypeError as e:
        logging.info(f"Bad payload shape: {e}")
        return jsonify({"error": f"Invalid or missing field(s): {e}"}), 400
    except customexception as e:
        logging.info(f"Prediction pipeline error: {e}")
        return jsonify({"error": "Prediction failed"}), 500
    except Exception as e:
        logging.info(f"Unexpected error: {e}")
        return jsonify({"error": "An unexpected error occurred"}), 500


@app.errorhandler(404)
def not_found(_e):
    return render_template("error.html", error_message="Page not found."), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
