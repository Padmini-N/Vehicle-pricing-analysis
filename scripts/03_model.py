"""
03_model.py

Trains an XGBoost regression model to predict used-vehicle price from
listing attributes, and produces a feature-importance chart plus a
performance summary used in the README.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score, mean_absolute_percentage_error
from xgboost import XGBRegressor

TEAL = "#1A7A6E"

df = pd.read_csv("data/vehicle_listings.csv")

# --- Encode categoricals ---
cat_cols = ["brand", "body_type", "fuel_type", "transmission", "condition"]
df_enc = pd.get_dummies(df, columns=cat_cols, drop_first=False)

feature_cols = [c for c in df_enc.columns if c not in ["price_aud", "year"]]
X = df_enc[feature_cols]
y = df_enc["price_aud"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = XGBRegressor(
    n_estimators=400,
    max_depth=5,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
)
model.fit(X_train, y_train)

pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
r2 = r2_score(y_test, pred)
mape = mean_absolute_percentage_error(y_test, pred) * 100

print("=== Model performance (held-out test set) ===")
print(f"R^2:  {r2:.3f}")
print(f"MAE:  AUD {mae:,.0f}")
print(f"MAPE: {mape:.1f}%")

# --- Feature importance ---
importances = pd.Series(model.feature_importances_, index=feature_cols)
importances = importances.sort_values(ascending=False).head(12)

plt.figure(figsize=(9, 6))
importances.sort_values().plot(kind="barh", color=TEAL)
plt.title("Top Feature Importances - Price Prediction Model", fontsize=13, fontweight="bold")
plt.xlabel("Relative Importance")
plt.tight_layout()
plt.savefig("plots/feature_importance.png", dpi=150)
plt.close()

print("\nTop 12 features:")
print(importances.round(3))

# --- Predicted vs actual ---
plt.figure(figsize=(7, 7))
plt.scatter(y_test, pred, alpha=0.3, color=TEAL, s=15)
lims = [0, max(y_test.max(), pred.max())]
plt.plot(lims, lims, "k--", linewidth=1)
plt.xlabel("Actual Price (AUD)")
plt.ylabel("Predicted Price (AUD)")
plt.title("Predicted vs Actual Price", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("plots/predicted_vs_actual.png", dpi=150)
plt.close()

print("\nPlots saved to plots/")
