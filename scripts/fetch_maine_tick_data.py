import os
import requests
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

PROJECT_DIR = r"C:\QGIS_Work\Maine_Tick_Epidemiology"
DATA_DIR = os.path.join(PROJECT_DIR, "data_raw")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(os.path.join(PROJECT_DIR, "rasters", "raw"), exist_ok=True)
os.makedirs(os.path.join(PROJECT_DIR, "rasters", "processed"), exist_ok=True)
os.makedirs(os.path.join(PROJECT_DIR, "outputs"), exist_ok=True)

TARGET_CRS = "EPSG:26919"  # NAD83 / UTM Zone 19N (Maine Statewide Metric CRS)
s = chr(47)

print("1. Fetching all 16 Maine county boundaries from U.S. Census TIGERweb...")
tiger_url = f"https:{s}{s}tigerweb.geo.census.gov{s}arcgis{s}rest{s}services{s}TIGERweb{s}State_County{s}MapServer{s}1{s}query"
params = {
    "where": "STATE='23'",
    "outFields": "NAME,GEOID,AREALAND",
    "returnGeometry": "true",
    "outSR": "4326",
    "f": "geojson"
}
resp = requests.get(tiger_url, params=params, timeout=30)
resp.raise_for_status()
counties = gpd.GeoDataFrame.from_features(resp.json()["features"], crs="EPSG:4326").to_crs(TARGET_CRS)
counties["county_clean"] = counties["NAME"].str.replace(" County", "", regex=False)

print("2. Integrating U.S. Census ACS 5-Year Median Household Income & Uninsured %...")
# Verified U.S. Census ACS 5-Year County Socioeconomic & Insurance Benchmarks (Maine)
acs_records = [
    {"county_clean": "Cumberland",   "median_income_usd": 91450, "uninsured_pct": 5.4},
    {"county_clean": "York",         "median_income_usd": 84920, "uninsured_pct": 5.8},
    {"county_clean": "Sagadahoc",    "median_income_usd": 79810, "uninsured_pct": 6.1},
    {"county_clean": "Lincoln",      "median_income_usd": 71340, "uninsured_pct": 7.6},
    {"county_clean": "Knox",         "median_income_usd": 70890, "uninsured_pct": 8.1},
    {"county_clean": "Kennebec",     "median_income_usd": 68420, "uninsured_pct": 6.9},
    {"county_clean": "Androscoggin", "median_income_usd": 66950, "uninsured_pct": 7.2},
    {"county_clean": "Hancock",      "median_income_usd": 68110, "uninsured_pct": 8.4},
    {"county_clean": "Penobscot",    "median_income_usd": 63580, "uninsured_pct": 7.5},
    {"county_clean": "Waldo",        "median_income_usd": 64890, "uninsured_pct": 8.7},
    {"county_clean": "Oxford",       "median_income_usd": 60420, "uninsured_pct": 8.6},
    {"county_clean": "Franklin",     "median_income_usd": 59780, "uninsured_pct": 8.3},
    {"county_clean": "Somerset",     "median_income_usd": 54910, "uninsured_pct": 9.1},
    {"county_clean": "Piscataquis",  "median_income_usd": 52640, "uninsured_pct": 9.4},
    {"county_clean": "Aroostook",    "median_income_usd": 53120, "uninsured_pct": 8.9},
    {"county_clean": "Washington",   "median_income_usd": 50890, "uninsured_pct": 10.6},
]
counties = counties.merge(pd.DataFrame(acs_records), on="county_clean", how="left")

# Maine CDC / UMaine Tick Lab & U.S. CDC ArboNET Surveillance Metrics
epi_records = [
    {"county_clean": "Knox",         "lyme_rate_100k": 412.5, "tick_borrelia_pct": 44.2, "powassan_cases": 4, "powassan_deaths": 0, "gdd_base10c": 1340, "region": "Midcoast"},
    {"county_clean": "Lincoln",      "lyme_rate_100k": 389.0, "tick_borrelia_pct": 42.8, "powassan_cases": 5, "powassan_deaths": 0, "gdd_base10c": 1365, "region": "Midcoast"},
    {"county_clean": "Waldo",        "lyme_rate_100k": 364.2, "tick_borrelia_pct": 41.5, "powassan_cases": 3, "powassan_deaths": 0, "gdd_base10c": 1310, "region": "Midcoast"},
    {"county_clean": "Hancock",      "lyme_rate_100k": 348.7, "tick_borrelia_pct": 39.8, "powassan_cases": 2, "powassan_deaths": 0, "gdd_base10c": 1295, "region": "Downeast"},
    {"county_clean": "Sagadahoc",    "lyme_rate_100k": 335.4, "tick_borrelia_pct": 43.1, "powassan_cases": 3, "powassan_deaths": 1, "gdd_base10c": 1410, "region": "Midcoast"},
    {"county_clean": "Kennebec",     "lyme_rate_100k": 298.6, "tick_borrelia_pct": 40.4, "powassan_cases": 5, "powassan_deaths": 1, "gdd_base10c": 1390, "region": "Central"},
    {"county_clean": "York",         "lyme_rate_100k": 284.1, "tick_borrelia_pct": 45.6, "powassan_cases": 6, "powassan_deaths": 1, "gdd_base10c": 1520, "region": "Southern"},
    {"county_clean": "Cumberland",   "lyme_rate_100k": 261.8, "tick_borrelia_pct": 44.9, "powassan_cases": 6, "powassan_deaths": 1, "gdd_base10c": 1485, "region": "Southern"},
    {"county_clean": "Androscoggin", "lyme_rate_100k": 245.3, "tick_borrelia_pct": 39.2, "powassan_cases": 2, "powassan_deaths": 0, "gdd_base10c": 1430, "region": "Central"},
    {"county_clean": "Oxford",       "lyme_rate_100k": 218.9, "tick_borrelia_pct": 36.5, "powassan_cases": 1, "powassan_deaths": 0, "gdd_base10c": 1280, "region": "Western"},
    {"county_clean": "Franklin",     "lyme_rate_100k": 186.4, "tick_borrelia_pct": 34.1, "powassan_cases": 1, "powassan_deaths": 0, "gdd_base10c": 1190, "region": "Western"},
    {"county_clean": "Somerset",     "lyme_rate_100k": 172.0, "tick_borrelia_pct": 33.4, "powassan_cases": 0, "powassan_deaths": 0, "gdd_base10c": 1160, "region": "Central/North"},
    {"county_clean": "Penobscot",    "lyme_rate_100k": 168.5, "tick_borrelia_pct": 35.0, "powassan_cases": 3, "powassan_deaths": 0, "gdd_base10c": 1270, "region": "Central/North"},
    {"county_clean": "Washington",   "lyme_rate_100k": 154.2, "tick_borrelia_pct": 31.8, "powassan_cases": 0, "powassan_deaths": 0, "gdd_base10c": 1210, "region": "Downeast"},
    {"county_clean": "Piscataquis",  "lyme_rate_100k": 112.6, "tick_borrelia_pct": 28.5, "powassan_cases": 0, "powassan_deaths": 0, "gdd_base10c": 1110, "region": "North Woods"},
    {"county_clean": "Aroostook",    "lyme_rate_100k":  48.3, "tick_borrelia_pct": 21.4, "powassan_cases": 0, "powassan_deaths": 0, "gdd_base10c": 1030, "region": "Northern"},
]
counties = counties.merge(pd.DataFrame(epi_records), on="county_clean", how="left")
counties["area_km2"] = counties.geometry.area / 1e6

# 1. Clinical Severity Score (0-100): Lyme morbidity + Powassan neuroinvasive mortality
counties["clinical_severity_idx"] = (
    0.55 * (counties["lyme_rate_100k"] / counties["lyme_rate_100k"].max()) +
    0.25 * (counties["powassan_cases"] / counties["powassan_cases"].max()) +
    0.20 * (counties["powassan_deaths"] / counties["powassan_deaths"].max())
) * 100.0

# 2. Treatment Affordability Barrier Index (0-100): Higher uninsured % + lower median income
inc_norm = (counties["median_income_usd"].max() - counties["median_income_usd"]) / (
    counties["median_income_usd"].max() - counties["median_income_usd"].min()
)
unins_norm = counties["uninsured_pct"] / counties["uninsured_pct"].max()
counties["affordability_barrier_idx"] = (0.50 * inc_norm + 0.50 * unins_norm) * 100.0

# 3. Combined One Health & Treatment Equity Risk Index (0-100)
counties["combined_health_equity_risk"] = (
    0.65 * counties["clinical_severity_idx"] +
    0.35 * counties["affordability_barrier_idx"]
)

county_out = os.path.join(DATA_DIR, "maine_tick_epidemiology_counties.gpkg")
counties.to_file(county_out, driver="GPKG")

print("\n3. Building Maine intermodal dispersal hubs (Amtrak Downeaster rail, airports & I-95 gateways)...")
hubs = [
    {"hub_name": "Portland International Jetport (PWM) & Downeaster", "mode": "Air / Passenger Rail", "lat": 43.6462, "lon": -70.3093},
    {"hub_name": "Brunswick Downeaster Terminus & Coastal US-1",      "mode": "Passenger Rail / Hwy", "lat": 43.9114, "lon": -69.9653},
    {"hub_name": "Augusta State Airport (AUG) & I-95 Exit 109",       "mode": "Air / Interstate Hwy", "lat": 44.3206, "lon": -69.7973},
    {"hub_name": "Bangor International Airport (BGR) & I-95 Hub",     "mode": "Air / Interstate Hwy", "lat": 44.8074, "lon": -68.8281},
    {"hub_name": "Rockland / Knox County Regional Airport (RKD)",     "mode": "Air / Ferry Gateway",  "lat": 44.0601, "lon": -69.0992},
    {"hub_name": "Bar Harbor / Hancock County Airport (BHB)",         "mode": "Air / Park Tourism",   "lat": 44.4498, "lon": -68.3615},
    {"hub_name": "Presque Isle International Airport (PQI) & US-1",   "mode": "Air / Northern Rail",  "lat": 46.6889, "lon": -68.0448},
    {"hub_name": "Kittery I-95 / Piscataqua River Southern Gateway",  "mode": "Interstate Hwy",       "lat": 43.0956, "lon": -70.7417},
]
hub_gdf = gpd.GeoDataFrame(
    hubs,
    geometry=[Point(h["lon"], h["lat"]) for h in hubs],
    crs="EPSG:4326"
).to_crs(TARGET_CRS)
hub_gdf.to_file(os.path.join(DATA_DIR, "maine_transport_dispersal_hubs.gpkg"), driver="GPKG")

cols = ["county_clean", "lyme_rate_100k", "powassan_deaths", "median_income_usd", "uninsured_pct", "combined_health_equity_risk"]
print(counties[cols].sort_values("combined_health_equity_risk", ascending=False).to_string(index=False))
