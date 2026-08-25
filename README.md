# 🏠 StayPriceAI

**Predict Airbnb nightly listing prices with a trained CatBoost regression model, served through a Flask web app.**

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-black?logo=flask&logoColor=white)
![CatBoost](https://img.shields.io/badge/Model-CatBoost-yellow)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Build](https://github.com/Siddharth07777/StayPriceAI/actions/workflows/ci.yml/badge.svg)

---

## 📌 About

StayPriceAI helps hosts and travelers estimate a fair nightly price for an
Airbnb-style listing based on property type, location, amenities, host
reputation, and review history. It's an end-to-end ML project — data
ingestion, feature engineering, model selection, and a deployable web app —
built on ~74,000 real U.S. Airbnb listings.

> 🖼️ *Add a screenshot or short demo GIF of the app here.*

## 🎯 Problem Statement

Predict `log_price` (the natural log of nightly price) for a listing given
19 features covering property details, host attributes, location, and
reviews. The app converts the model's output back to a real dollar amount.

## 📊 Dataset

- **Source:** [Airbnb Price Prediction dataset](https://www.kaggle.com/datasets/stevezhenghp/airbnb-price-prediction) (Kaggle)
- **Size:** ~74,000 listings, 29 raw columns
- **Target:** `log_price`
- Not committed to this repo (see [Retraining the model](#-retraining-the-model) below) — download it yourself and drop it in `Notebook_Experiments/Data/Airbnb_Data.csv` if you want to retrain.

## 🧠 Models Compared

| Model | R² (test) |
|---|---|
| Linear Regression | 0.537 |
| Ridge | 0.537 |
| Lasso | ~0.00 |
| ElasticNet | ~0.00 |
| Gradient Boosting | 0.667 |
| Random Forest | 0.700 |
| **CatBoost (selected)** | **0.713** |

The training pipeline automatically evaluates all candidates and saves the
best-performing one to `Artifacts/Model.pkl`.

## 🗂️ Project Structure

```
StayPriceAI/
├── app.py                          # Flask entry point (form + JSON API)
├── src/Airbnb/
│   ├── components/
│   │   ├── Data_ingestion.py       # Loads raw CSV, splits train/test
│   │   ├── Data_transformation.py  # Encoding, scaling, preprocessing
│   │   └── Model_trainer.py        # Trains & selects the best model
│   ├── pipelines/
│   │   ├── Training_pipeline.py    # Orchestrates the training run
│   │   └── Prediction_Pipeline.py  # Loads artifacts, serves predictions
│   ├── utils/utils.py              # save/load pickle helpers, model evaluation
│   ├── exception.py                # Custom exception with file/line context
│   └── logger.py                   # Timestamped file logging
├── Artifacts/                      # Trained Model.pkl + Preprocessor.pkl (included)
├── Notebook_Experiments/           # EDA + experimentation notebooks
├── templates/                      # index.html (form), error.html
├── static/style.css
├── tests/                          # pytest suite (app routes + pipeline)
├── requirements.txt / requirements-dev.txt
├── Dockerfile / .dockerignore
└── .github/workflows/ci.yml        # Lint + test + Docker build on every push
```

## 🚀 Installation & Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/Siddharth07777/StayPriceAI.git
cd StayPriceAI
```

**2. Create a virtual environment and install dependencies**
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**3. Run the app**
```bash
python app.py
```
Open **http://127.0.0.1:5000** in your browser. The trained model is already
included in `Artifacts/`, so predictions work immediately — no retraining
needed.

### Run with Docker instead
```bash
docker build -t stayprice-ai .
docker run -p 5000:5000 stayprice-ai
```

## 🔧 Environment Variables

| Variable | Default | Description |
|---|---|---|
| `FLASK_DEBUG` | `false` | Set to `true` only for local development. **Never enable in production.** |
| `PORT` | `5000` | Port the app listens on. |

Copy these into a `.env` file locally if you use `python-dotenv`; none are
required to run the app out of the box.

## 💻 How It Works

1. User fills in listing details (property type, location, amenities, host stats, reviews) via the web form.
2. Flask builds a `CustomData` object and converts it to a single-row DataFrame.
3. `Preprocessor.pkl` scales numeric features and ordinal-encodes categorical ones.
4. `Model.pkl` (CatBoost) predicts `log_price`.
5. The app converts it back to a dollar amount: `price = exp(log_price)`.

## 📡 API

**POST** `/predict_api`
```json
{
  "data": {
    "property_type": "Apartment", "room_type": "Entire home/apt",
    "amenities": 10, "accommodates": 4, "bathrooms": 1, "bed_type": "Real Bed",
    "cancellation_policy": "strict", "cleaning_fee": "True", "city": "NYC",
    "host_has_profile_pic": "t", "host_identity_verified": "t",
    "host_response_rate": "95", "instant_bookable": "t",
    "latitude": 40.7128, "longitude": -74.0060,
    "number_of_reviews": 25, "review_scores_rating": 90,
    "bedrooms": 2, "beds": 2
  }
}
```
**Response**
```json
{ "predicted_log_price": 5.37, "predicted_price_usd": 215.57 }
```

## 🔁 Retraining the model

1. Download the [dataset](https://www.kaggle.com/datasets/stevezhenghp/airbnb-price-prediction) and place it at `Notebook_Experiments/Data/Airbnb_Data.csv`.
2. Run:
   ```bash
   python -m src.Airbnb.pipelines.Training_pipeline
   ```
3. This regenerates `Artifacts/Model.pkl` and `Artifacts/Preprocessor.pkl`.

## ✅ Testing

```bash
pip install -r requirements-dev.txt
pytest -v
flake8 src app.py --max-line-length=120 --extend-ignore=E203,W503
```

## 🔮 Future Improvements

- [ ] SHAP explainability - show *why* a price was predicted
- [ ] Hyperparameter tuning (Optuna) on the CatBoost model
- [ ] Add a map-based price heatmap by city
- [ ] Deploy a live demo (Render / Hugging Face Spaces)

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup
and PR guidelines, and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for community
standards.

## 🔒 Security

Found a vulnerability? Please see [SECURITY.md](SECURITY.md) for responsible
disclosure instructions rather than opening a public issue.

## 👨‍💻 Author

**Siddharth Yadav** ([@Siddharth07777](https://github.com/Siddharth07777))

## 🙏 Acknowledgements

- Dataset: [Airbnb Price Prediction, Kaggle (stevezhenghp)](https://www.kaggle.com/datasets/stevezhenghp/airbnb-price-prediction)
- Project scaffolding pattern inspired by common MLOps tutorial structures (ingestion → transformation → training → prediction pipeline).

## 📄 License

Licensed under the [MIT License](LICENSE).

---
⭐ If you find this project useful, consider giving it a star!
