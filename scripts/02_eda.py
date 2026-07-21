"""
02_eda.py

Exploratory analysis of the vehicle listings dataset, producing the plots
and summary tables used in the README's "Key Insights" section.
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
TEAL = "#1A7A6E"

df = pd.read_csv("data/vehicle_listings.csv")

# --- 1. Depreciation curve by brand ---
plt.figure(figsize=(9, 6))
brand_age = df.groupby(["brand", "age_years"])["price_aud"].median().reset_index()
top_brands = ["Toyota", "BMW", "Holden", "Kia"]
for brand in top_brands:
    sub = brand_age[brand_age["brand"] == brand]
    plt.plot(sub["age_years"], sub["price_aud"], marker="o", label=brand)
plt.title("Median Price vs Vehicle Age, by Brand", fontsize=13, fontweight="bold")
plt.xlabel("Age (years)")
plt.ylabel("Median Price (AUD)")
plt.legend(title="Brand")
plt.tight_layout()
plt.savefig("plots/depreciation_by_brand.png", dpi=150)
plt.close()

# --- 2. Mileage vs price ---
plt.figure(figsize=(9, 6))
sample = df.sample(1500, random_state=1)
plt.scatter(sample["mileage_km"], sample["price_aud"], alpha=0.35, color=TEAL, s=15)
plt.title("Price vs Mileage", fontsize=13, fontweight="bold")
plt.xlabel("Mileage (km)")
plt.ylabel("Price (AUD)")
plt.tight_layout()
plt.savefig("plots/price_vs_mileage.png", dpi=150)
plt.close()

# --- 3. Price distribution by condition ---
plt.figure(figsize=(8, 6))
order = ["Excellent", "Good", "Fair", "Poor"]
sns.boxplot(data=df, x="condition", y="price_aud", order=order, color=TEAL)
plt.title("Price Distribution by Condition Rating", fontsize=13, fontweight="bold")
plt.xlabel("Condition")
plt.ylabel("Price (AUD)")
plt.tight_layout()
plt.savefig("plots/price_by_condition.png", dpi=150)
plt.close()

# --- 4. Median price by body type ---
plt.figure(figsize=(8, 6))
body_order = df.groupby("body_type")["price_aud"].median().sort_values(ascending=False).index
sns.barplot(data=df, x="body_type", y="price_aud", order=body_order, estimator="median",
            color=TEAL, errorbar=None)
plt.title("Median Price by Body Type", fontsize=13, fontweight="bold")
plt.xlabel("Body Type")
plt.ylabel("Median Price (AUD)")
plt.tight_layout()
plt.savefig("plots/price_by_body_type.png", dpi=150)
plt.close()

# --- Summary stats for README ---
print("=== Key summary stats ===")
print("\nMedian price by brand (sorted):")
print(df.groupby("brand")["price_aud"].median().sort_values(ascending=False).round(0))

print("\nCorrelation of numeric features with price:")
print(df[["age_years", "mileage_km", "price_aud"]].corr()["price_aud"].round(3))

print("\nMedian price by fuel type:")
print(df.groupby("fuel_type")["price_aud"].median().sort_values(ascending=False).round(0))

print("\nMedian price drop, year 0 -> year 5, by brand:")
for brand in top_brands:
    y0 = df[(df.brand == brand) & (df.age_years == 0)]["price_aud"].median()
    y5 = df[(df.brand == brand) & (df.age_years == 5)]["price_aud"].median()
    if pd.notna(y0) and pd.notna(y5):
        pct = (1 - y5 / y0) * 100
        print(f"  {brand}: {y0:.0f} -> {y5:.0f}  ({pct:.1f}% drop)")

print("\nPlots saved to plots/")
