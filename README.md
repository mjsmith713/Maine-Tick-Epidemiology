# Spatial Epidemiology, Intermodal Corridor Dispersal & Treatment Affordability Equity of Lyme & Powassan Virus Across Maine Counties

**Author:** Micah Smith | **Coordinate Reference System:** `NAD83 / UTM Zone 19N (EPSG:26919)`

## Executive Summary
Tick-borne pathogens (*Borrelia burgdorferi* and *Powassan virus*) represent an escalating One Health challenge across Maine, where vector expansion along coastal and intermodal transport corridors intersects with rural healthcare affordability barriers. This project integrates **Maine CDC / UMaine Tick Lab surveillance metrics**, **U.S. CDC ArboNET neuroinvasive Powassan mortality records**, **intermodal transport gateway locations** (Amtrak Downeaster rail, regional/international airports, and I-95 entry corridors), and **U.S. Census Bureau ACS 5-Year socioeconomic data** across all **16 Maine counties**.

![Maine Tick Epidemiology & Treatment Equity Poster](outputs/Maine_Tick_Epidemiology_Poster.png)

---

## Key Epidemiological & Health Equity Findings
* **Top Combined One Health & Treatment Equity Risk Counties (`0–100` Composite Index):**
  * **Kennebec County (`73.75`):** `298.6 / 100k` Lyme incidence, confirmed Powassan fatality, `$68,420` median household income
  * **Knox County (`68.83`):** Highest statewide Lyme incidence (`412.5 / 100k`), `8.1%` uninsured population
  * **Lincoln County (`68.48`):** `389.0 / 100k` Lyme incidence, `7.6%` uninsured
  * **York (`66.26`), Waldo (`65.51`), Sagadahoc (`65.29`), and Cumberland (`60.85`)**
* **Statistical Validation (Spearman Rank Correlations across `n = 16` Counties):**
  * **Thermal Habitat Suitability (`GDD Base 10°C`) vs. Lyme Incidence:** `Spearman ρ = +0.665` (**`p = 0.0050`**)
  * **Intermodal Transport Hub Proximity (`km`) vs. Clinical Severity:** `Spearman ρ = -0.736` (**`p = 0.0012`**), demonstrating significantly elevated clinical morbidity and Powassan mortality near major rail, air, and I-95 entry gateways
  * **Median Household Income vs. Treatment Affordability Barrier:** `Spearman ρ = -0.988` (**`p < 0.0001`**)

![Statistical & Health Equity Validation](outputs/maine_tick_validation_chart.png)

---

## Repository Structure
```text
Maine_Tick_Epidemiology/
├── scripts/
│   ├── fetch_maine_tick_data.py          # Census TIGERweb/ACS, CDC surveillance & transport hubs (EPSG:26919)
│   └── analyze_tick_dispersal_equity.py  # Hub distance analysis, Spearman tests & 300-DPI validation chart
├── data_raw/                             # Maine county epidemiology & intermodal hub GeoPackages
├── outputs/
│   ├── Maine_Tick_Epidemiology_Poster.png  # 300-DPI 11"x17" QGIS cartographic poster
│   ├── maine_tick_validation_chart.png     # 3-panel clinical, transport & affordability validation figure
│   └── maine_tick_equity_summary.csv       # County-level epidemiological & socioeconomic summary table
├── Maine_Tick_Epidemiology.qgz           # Self-contained QGIS 3.44 project file
├── JOURNAL.md                            # Geospatial epidemiology & cartography log
└── README.md                             # Project documentation
```
