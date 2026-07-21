# Vehicle Pricing & Valuation Analysis

A used-vehicle pricing analysis and valuation model, built to explore how
brand, age, mileage, and condition drive resale value in the automotive
market — the kind of pricing and valuation problem that sits behind
retail vehicle marketplaces and automotive data products.

**[Open the interactive dashboard](dashboard.html)** · Static charts in [`/plots`](plots) · Data + code in [`/data`](data) and [`/scripts`](scripts)

## Why this project

Vehicle pricing analysis blends a few things I wanted to demonstrate together
in one place: end-to-end data product delivery (raw data → model → dashboard),
a genuine valuation/pricing use case, and a predictive model with business-readable
outputs rather than just an accuracy score.

## Data

The dataset is **synthetically generated** (`scripts/01_generate_data.py`) rather
than scraped from a live marketplace, to keep the project fully reproducible and
free of any data-sourcing or licensing concerns. It's built directly from known
real-world used-vehicle pricing dynamics rather than random noise:

- Brand-tier base pricing and differential depreciation resilience (e.g. mainstream
  Japanese brands retaining value more slowly than European luxury brands)
- A depreciation curve that's steep in early years and flattens with age
- A mileage penalty with diminishing effect at high odometer readings
- Condition, fuel type, transmission, and body-type price effects

6,000 listings across 10 brands, 5 body types, and a 0–15 year age range.

## Key insights

- **Age and mileage are the two strongest price drivers**, with correlations of
  ‑0.68 and ‑0.63 respectively against price.
- **Depreciation speed varies sharply by brand.** BMW listings lose roughly
  88% of their value in the first 5 years, versus ~57% for Toyota over the same
  window — Toyota and Subaru hold value the most steadily, while European
  luxury brands and Holden depreciate fastest.
- **Condition rating matters as much as several years of age**: the gap
  between "Excellent" and "Poor" condition listings is large enough to shift
  a vehicle's price bracket entirely.
- **Body type carries a consistent premium**: Utes and SUVs price above
  sedans and hatchbacks at the same age and mileage, consistent with
  demand patterns in the real market.

See [`plots/`](plots) for the full chart set, or the [interactive dashboard](dashboard.html)
for a single view combining all four.

## Pricing model

An XGBoost regression model predicts listing price from vehicle attributes
(brand, age, mileage, condition, body type, fuel type, transmission).

| Metric | Result |
|---|---|
| R² (held-out test set) | 0.987 |
| MAE | ~AUD 790 |
| MAPE | 8.4% |

Feature importance confirms the EDA findings: **vehicle age** is the single
strongest predictor, followed by **brand** (particularly for high-depreciation
premium brands like BMW and Mercedes-Benz) and **mileage**. See
[`plots/feature_importance.png`](plots/feature_importance.png) and
[`plots/predicted_vs_actual.png`](plots/predicted_vs_actual.png).

## Project structure

```
vehicle-pricing-analysis/
├── data/
│   └── vehicle_listings.csv       # synthetic dataset (6,000 listings)
├── scripts/
│   ├── 01_generate_data.py        # dataset generation
│   ├── 02_eda.py                  # exploratory analysis + static charts
│   ├── 03_model.py                # XGBoost price prediction model
│   └── 04_dashboard.py            # interactive Plotly dashboard build
├── plots/                         # static PNG charts from EDA + model
├── dashboard.html                 # interactive dashboard (open in browser)
└── README.md
```

## How to run

```bash
pip install pandas numpy scikit-learn xgboost matplotlib seaborn plotly

python scripts/01_generate_data.py   # generates data/vehicle_listings.csv
python scripts/02_eda.py             # generates plots/*.png (EDA)
python scripts/03_model.py           # trains model, generates model plots
python scripts/04_dashboard.py       # builds dashboard.html
```

## Tech stack

Python · pandas · NumPy · scikit-learn · XGBoost · Matplotlib · Seaborn · Plotly

---

*Note: this is a demonstration project using synthetic data designed to mirror real
used-vehicle pricing dynamics. It's intended to show an end-to-end approach to a
pricing/valuation problem — from data through modelling to a business-facing
dashboard — rather than to represent findings from a live market dataset.*
