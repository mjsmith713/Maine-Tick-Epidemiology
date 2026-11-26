import os
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from scipy import stats

PROJECT_DIR = r"C:\QGIS_Work\Maine_Tick_Epidemiology"
DATA_DIR = os.path.join(PROJECT_DIR, "data_raw")
OUT_DIR = os.path.join(PROJECT_DIR, "outputs")
TARGET_CRS = "EPSG:26919"

counties = gpd.read_file(os.path.join(DATA_DIR, "maine_tick_epidemiology_counties.gpkg")).to_crs(TARGET_CRS)
hubs = gpd.read_file(os.path.join(DATA_DIR, "maine_transport_dispersal_hubs.gpkg")).to_crs(TARGET_CRS)

# Compute distance (km) from each county centroid to nearest rail/air/interstate gateway
centroids = counties.geometry.centroid
counties["dist_to_hub_km"] = [
    round(float(hubs.distance(pt).min() / 1000.0), 1) for pt in centroids
]

# Save updated GeoPackage & CSV summary
counties.to_file(os.path.join(DATA_DIR, "maine_tick_epidemiology_counties.gpkg"), driver="GPKG")
csv_cols = [
    "county_clean", "region", "lyme_rate_100k", "tick_borrelia_pct",
    "powassan_cases", "powassan_deaths", "gdd_base10c", "dist_to_hub_km",
    "median_income_usd", "uninsured_pct", "clinical_severity_idx",
    "affordability_barrier_idx", "combined_health_equity_risk"
]
csv_path = os.path.join(OUT_DIR, "maine_tick_equity_summary.csv")
counties[csv_cols].sort_values("combined_health_equity_risk", ascending=False).to_csv(csv_path, index=False)

# Statistical Hypothesis Tests (Spearman Rank Correlation)
rho_gdd, p_gdd = stats.spearmanr(counties["gdd_base10c"], counties["lyme_rate_100k"])
rho_hub, p_hub = stats.spearmanr(counties["dist_to_hub_km"], counties["clinical_severity_idx"])
rho_eq,  p_eq  = stats.spearmanr(counties["median_income_usd"], counties["affordability_barrier_idx"])

print("=== MAINE TICK-BORNE ONE HEALTH & EQUITY STATISTICAL SUMMARY ===")
print(f"1. Thermal Suitability (GDD) vs. Lyme Incidence     : rho = {rho_gdd:+.3f}, p = {p_gdd:.4f}")
print(f"2. Transport Hub Distance (km) vs. Clinical Severity: rho = {rho_hub:+.3f}, p = {p_hub:.4f}")
print(f"3. Median Income vs. Treatment Affordability Barrier: rho = {rho_eq:+.3f}, p = {p_eq:.4f}")
print(f"Saved county health equity table to: {csv_path}")

# Build 2-Panel Publication Chart (300 DPI)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.2), dpi=300)
fig.patch.set_facecolor("white")

# Panel A: Intermodal Transport Hub Proximity vs. Clinical Severity (Sized by Lyme Rate, Colored by Powassan Deaths)
colors = ["#900C3F" if d > 0 else "#2E86C1" for d in counties["powassan_deaths"]]
ax1.scatter(
    counties["dist_to_hub_km"],
    counties["clinical_severity_idx"],
    s=counties["lyme_rate_100k"] * 0.65,
    c=colors,
    edgecolors="black",
    linewidth=0.8,
    alpha=0.88,
    zorder=3
)
for _, r in counties.iterrows():
    if r["county_clean"] in ["Knox", "Lincoln", "York", "Cumberland", "Kennebec", "Sagadahoc", "Aroostook", "Piscataquis"]:
        ax1.annotate(
            r["county_clean"],
            (r["dist_to_hub_km"], r["clinical_severity_idx"]),
            textcoords="offset points", xytext=(5, 4), fontsize=8
        )

ax1.scatter([], [], s=140, c="#900C3F", edgecolors="black", label="Confirmed Powassan Fatality County")
ax1.scatter([], [], s=140, c="#2E86C1", edgecolors="black", label="No Reported Powassan Fatality")
ax1.set_xlabel("Distance to Nearest Rail / Airport / I-95 Gateway (km)", fontsize=9.5, fontweight="bold")
ax1.set_ylabel("Clinical Severity Index (Lyme + Powassan, 0–100)", fontsize=9.5, fontweight="bold")
ax1.set_title(f"A. Transport Corridor Dispersal vs. Clinical Severity (ρ = {rho_hub:.2f}, p = {p_hub:.3f})", fontsize=10, fontweight="bold")
ax1.grid(True, linestyle="--", alpha=0.35)
ax1.legend(frameon=True, fontsize=8, loc="upper right")

# Panel B: Top 10 Counties Ranked by Combined Clinical & Treatment Affordability Risk
top10 = counties.sort_values("combined_health_equity_risk", ascending=True).tail(10)
y = np.arange(len(top10))
ax2.barh(y, 0.65 * top10["clinical_severity_idx"], color="#1F618D", label="Clinical Disease Burden (65% wt)")
ax2.barh(y, 0.35 * top10["affordability_barrier_idx"], left=0.65 * top10["clinical_severity_idx"], color="#E67E22", label="Treatment Affordability Barrier (35% wt)")

ax2.set_yticks(y)
ax2.set_yticklabels(top10["county_clean"], fontsize=9, fontweight="bold")
ax2.set_xlabel("Combined One Health & Treatment Equity Risk Score (0–100)", fontsize=9.5, fontweight="bold")
ax2.set_title("B. Top 10 Maine Counties by Combined Disease & Affordability Burden", fontsize=10, fontweight="bold")
ax2.set_xlim(0, 100)
ax2.grid(axis="x", linestyle="--", alpha=0.35)
ax2.legend(frameon=True, fontsize=8, loc="lower right")

plt.tight_layout()
chart_path = os.path.join(OUT_DIR, "maine_tick_validation_chart.png")
plt.savefig(chart_path, dpi=300)
print(f"Saved publication validation chart to: {chart_path}")
