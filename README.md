# VoltPredict AI

AI-powered electricity bill forecasting tool designed for Indian residential pricing slabs (INR). Predicts monthly bills from usage (kWh), average temperature, and number of appliances using a Random Forest regression model with tiered Indian electricity pricing.

## Features

- **Synthetic Data Generation** — Generates realistic Indian electricity bills using tiered slab pricing: ₹3.50 (0–100 kWh), ₹5.50 (101–300), ₹8.00 (301–500), ₹10.00 (>500), with temperature penalties for AC usage (>27°C adds ₹45 per °C) and appliance load factor (₹15/appliance)
- **Random Forest Regression** — Trained on 3 features (usage, temperature, appliances); uses StandardScaler and reports MAE / R² metrics
- **CLI Interactive Predictor** — Prompts for inputs, displays a styled result card with the forecasted INR amount, and shows contextual insights (high temp warnings, slab tier alerts, appliance load notes)
- **Web UI (Partial)** — Dark-themed glassmorphism UI (`templates/index.html`) with form inputs, loading spinner, animated result card; requires a Flask backend to serve predictions

## Tech Stack

| Component | Library |
|-----------|---------|
| ML Model | scikit-learn (RandomForestRegressor, StandardScaler) |
| Data Handling | Pandas, NumPy |
| Serialization | joblib |
| CLI | Python (argparse-free, stdin prompts) |
| Web UI | HTML + CSS (no framework) |

## Project Structure

```
voltpredict/
├── data_generator.py       # Synthetic dataset generation script
├── model_trainer.py        # Model training and evaluation script
├── cli_app.py              # CLI interactive predictor
├── templates/
│   └── index.html          # Web UI (requires Flask backend to function)
├── static/
│   └── css/
│       └── style.css       # Web UI styles (dark theme, glassmorphism)
├── electricity_data_india.csv  # Generated dataset
├── model.pkl               # Trained Random Forest model
└── scaler.pkl              # Fitted StandardScaler
```

## Setup

### 1. Install Dependencies

```bash
pip install pandas numpy scikit-learn joblib
```

### 2. Generate Training Data

```bash
python data_generator.py
```

Creates 1,000 samples with Indian tier pricing and saves to `electricity_data_india.csv`.

### 3. Train the Model

```bash
python model_trainer.py
```

Trains a RandomForestRegressor (100 estimators, 80/20 split), evaluates, and saves `model.pkl` and `scaler.pkl`.

### 4. Run the CLI Predictor

```bash
python cli_app.py
```

Enter usage (kWh), temperature (°C), and number of appliances when prompted. Type `exit` to quit.

### 5. Web UI (Requires Flask Backend)

The web UI in `templates/index.html` has a `/predict` POST endpoint expected. It is **non-functional** without a Flask server. To make it work, create a Flask app that:

1. Loads `model.pkl` and `scaler.pkl`
2. Exposes `POST /predict` accepting `{usage, temp, appliances}`
3. Returns `{prediction: <float>}`

## Indian Electricity Slab Pricing

| Tier | Range (kWh) | Rate (₹/kWh) |
|------|-------------|-------------|
| 1 | 0–100 | ₹3.50 |
| 2 | 101–300 | ₹5.50 |
| 3 | 301–500 | ₹8.00 |
| 4 | >500 | ₹10.00 |

Additional costs in synthetic data:
- **Temperature Penalty**: ₹45 per °C above 27°C (AC/cooling cost proxy)
- **Appliance Load**: ₹15 per major appliance (fixed charges)

## CLI Insights

The predictor displays contextual insights based on input values:

- High temperature (>32°C): warns about AC driving costs
- High usage (>300 kWh): notes higher slab tier
- Many appliances (>8): flags increased fixed load charges
