"""
01_generate_data.py

Generates a synthetic but realistically-structured used-vehicle listings
dataset for the vehicle pricing & valuation analysis project.

NOTE ON DATA: This dataset is synthetically generated (not scraped or sourced
from a real marketplace). It is built using known real-world used-vehicle
pricing dynamics -- brand tiers, depreciation curves, mileage penalties,
condition and fuel-type effects -- so that the relationships in the data
mirror genuine market behaviour. This keeps the project fully reproducible
and free of licensing/scraping concerns, while still supporting meaningful
pricing analysis and modelling.
"""

import numpy as np
import pandas as pd

RNG = np.random.default_rng(42)
N = 6000

# --- Brand tiers (affects base price + depreciation resilience) ---
BRANDS = {
    "Toyota":   {"base": 32000, "premium": 1.00, "resilience": 0.90},
    "Mazda":    {"base": 29000, "premium": 0.95, "resilience": 0.87},
    "Hyundai":  {"base": 27000, "premium": 0.90, "resilience": 0.83},
    "Ford":     {"base": 30000, "premium": 0.93, "resilience": 0.80},
    "Holden":   {"base": 28000, "premium": 0.88, "resilience": 0.75},
    "BMW":      {"base": 62000, "premium": 1.35, "resilience": 0.70},
    "Mercedes-Benz": {"base": 65000, "premium": 1.38, "resilience": 0.68},
    "Kia":      {"base": 26000, "premium": 0.88, "resilience": 0.84},
    "Subaru":   {"base": 31000, "premium": 0.97, "resilience": 0.88},
    "Volkswagen": {"base": 34000, "premium": 1.02, "resilience": 0.78},
}

BODY_TYPES = ["Sedan", "SUV", "Hatchback", "Ute", "Wagon"]
FUEL_TYPES = ["Petrol", "Diesel", "Hybrid", "Electric"]
TRANSMISSIONS = ["Automatic", "Manual"]
CONDITIONS = ["Excellent", "Good", "Fair", "Poor"]
COND_MULT = {"Excellent": 1.08, "Good": 1.00, "Fair": 0.88, "Poor": 0.72}
FUEL_MULT = {"Petrol": 1.00, "Diesel": 1.03, "Hybrid": 1.10, "Electric": 1.20}

CURRENT_YEAR = 2026

rows = []
for _ in range(N):
    brand = RNG.choice(list(BRANDS.keys()))
    b = BRANDS[brand]

    age = RNG.integers(0, 16)  # years old
    year = CURRENT_YEAR - age

    # mileage roughly correlates with age, with noise + some low/high-usage outliers
    avg_km_per_year = RNG.normal(14000, 3000)
    mileage = max(500, int(age * avg_km_per_year + RNG.normal(0, 8000)))

    body = RNG.choice(BODY_TYPES)
    fuel = RNG.choice(FUEL_TYPES, p=[0.55, 0.20, 0.18, 0.07])
    transmission = RNG.choice(TRANSMISSIONS, p=[0.82, 0.18])
    condition = RNG.choice(CONDITIONS, p=[0.30, 0.45, 0.20, 0.05])

    # --- Price model ---
    base = b["base"] * b["premium"]

    # depreciation curve: steep in early years, flattens later (typical real pattern)
    depreciation = b["resilience"] ** age

    # mileage penalty: price drops with km, diminishing effect at high mileage
    mileage_factor = 1 - min(0.5, (mileage / 250000))

    price = base * depreciation * mileage_factor
    price *= COND_MULT[condition]
    price *= FUEL_MULT[fuel]
    if transmission == "Manual":
        price *= 0.94
    if body == "SUV":
        price *= 1.06
    elif body == "Ute":
        price *= 1.10
    elif body == "Hatchback":
        price *= 0.92

    # noise
    price *= RNG.normal(1.0, 0.07)
    price = max(1500, round(price, -2))  # floor + round to nearest 100

    rows.append({
        "brand": brand,
        "body_type": body,
        "year": year,
        "age_years": age,
        "mileage_km": mileage,
        "fuel_type": fuel,
        "transmission": transmission,
        "condition": condition,
        "price_aud": price,
    })

df = pd.DataFrame(rows)
df.to_csv("data/vehicle_listings.csv", index=False)
print(f"Generated {len(df)} listings -> data/vehicle_listings.csv")
print(df.head())
print(df.describe(include="all").T[["count", "mean", "std", "min", "max"]].head(10))
