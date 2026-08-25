import math

import pandas as pd
import pytest

from src.Airbnb.pipelines.Prediction_Pipeline import CustomData, PredictPipeline

VALID_SAMPLE = dict(
    property_type="Apartment",
    room_type="Entire home/apt",
    amenities=10,
    accommodates=4,
    bathrooms=1,
    bed_type="Real Bed",
    cancellation_policy="strict",
    cleaning_fee="True",
    city="NYC",
    host_has_profile_pic="t",
    host_identity_verified="t",
    host_response_rate="95",
    instant_bookable="t",
    latitude=40.7128,
    longitude=-74.0060,
    number_of_reviews=25,
    review_scores_rating=90,
    bedrooms=2,
    beds=2,
)


def test_custom_data_returns_single_row_dataframe():
    data = CustomData(**VALID_SAMPLE)
    df = data.get_data_as_dataframe()

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (1, 19)
    assert list(df.columns) == list(VALID_SAMPLE.keys())


def test_predict_pipeline_returns_finite_log_price():
    data = CustomData(**VALID_SAMPLE)
    df = data.get_data_as_dataframe()

    pipeline = PredictPipeline()
    prediction = pipeline.predict(df)

    assert len(prediction) == 1
    log_price = float(prediction[0])
    assert math.isfinite(log_price)
    # log_price for a real-world nightly rate should land in a sane range
    # (roughly $1 to $10,000/night)
    assert 0 < log_price < 10


def test_predict_pipeline_unknown_category_raises():
    bad_sample = dict(VALID_SAMPLE)
    bad_sample["cleaning_fee"] = "1"  # not a category the encoder was trained on
    data = CustomData(**bad_sample)
    df = data.get_data_as_dataframe()

    pipeline = PredictPipeline()
    with pytest.raises(Exception):
        pipeline.predict(df)
