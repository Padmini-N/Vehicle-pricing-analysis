"""
04_dashboard.py

Builds a single self-contained interactive HTML dashboard (Plotly) covering
the core pricing insights - depreciation curves, mileage effects, condition
and body-type breakdowns. Designed as a portfolio artifact that opens
directly in a browser with no server required.
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

TEAL = "#1A7A6E"
GREY = "#3A3A3A"

df = pd.read_csv("data/vehicle_listings.csv")

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "Median Price vs Age, by Brand",
        "Price vs Mileage",
        "Price Distribution by Condition",
        "Median Price by Body Type",
    ),
    specs=[[{"type": "scatter"}, {"type": "scatter"}],
           [{"type": "box"}, {"type": "bar"}]],
    vertical_spacing=0.16,
    horizontal_spacing=0.10,
)

# 1. Depreciation by brand
brand_age = df.groupby(["brand", "age_years"])["price_aud"].median().reset_index()
palette = ["#1A7A6E", "#C0562D", "#3A6EA5", "#8A3A8A", "#B58900"]
for i, brand in enumerate(["Toyota", "BMW", "Holden", "Kia"]):
    sub = brand_age[brand_age["brand"] == brand]
    fig.add_trace(
        go.Scatter(x=sub["age_years"], y=sub["price_aud"], mode="lines+markers",
                   name=brand, line=dict(color=palette[i % len(palette)])),
        row=1, col=1,
    )

# 2. Price vs mileage
sample = df.sample(1200, random_state=1)
fig.add_trace(
    go.Scatter(x=sample["mileage_km"], y=sample["price_aud"], mode="markers",
               marker=dict(color=TEAL, size=5, opacity=0.4), name="Listings",
               showlegend=False),
    row=1, col=2,
)

# 3. Price by condition
order = ["Excellent", "Good", "Fair", "Poor"]
for cond in order:
    fig.add_trace(
        go.Box(y=df[df.condition == cond]["price_aud"], name=cond,
               marker_color=TEAL, showlegend=False),
        row=2, col=1,
    )

# 4. Median price by body type
body_med = df.groupby("body_type")["price_aud"].median().sort_values(ascending=False)
fig.add_trace(
    go.Bar(x=body_med.index, y=body_med.values, marker_color=TEAL, showlegend=False),
    row=2, col=2,
)

fig.update_layout(
    title=dict(
        text="Vehicle Pricing & Valuation Dashboard",
        font=dict(size=22, color=GREY, family="Arial"),
    ),
    height=850,
    width=1150,
    template="plotly_white",
    font=dict(family="Arial", color=GREY),
    legend=dict(title="Brand", x=1.02, y=1.0),
    margin=dict(t=100),
)
fig.update_xaxes(title_text="Age (years)", row=1, col=1)
fig.update_yaxes(title_text="Median Price (AUD)", row=1, col=1)
fig.update_xaxes(title_text="Mileage (km)", row=1, col=2)
fig.update_yaxes(title_text="Price (AUD)", row=1, col=2)
fig.update_yaxes(title_text="Price (AUD)", row=2, col=1)
fig.update_yaxes(title_text="Median Price (AUD)", row=2, col=2)

fig.write_html("dashboard.html", include_plotlyjs="cdn")
print("Dashboard saved to dashboard.html")
