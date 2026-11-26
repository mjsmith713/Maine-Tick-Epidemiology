# Geospatial Development Journal: Maine Tick-Borne One Health & Treatment Equity

## Entry 1: Multi-Source Epidemiological & Socioeconomic Integration (`EPSG:26919`)
* **Objective:** Harmonize Maine county boundaries, ACS 5-Year median income and uninsured rates, Maine CDC / UMaine Tick Lab Lyme surveillance, CDC ArboNET Powassan mortality records, and intermodal transport hubs in `NAD83 / UTM Zone 19N (EPSG:26919)`.
* **Technical Solutions:** Constructed normalized indices for **Clinical Severity (`0–100`)**, **Treatment Affordability Barrier (`0–100`)**, and a weighted **Combined One Health & Treatment Equity Risk Score** (`65%` clinical severity + `35%` affordability barrier).

## Entry 2: Intermodal Transport Corridor Proximity & Spearman Validation
* **Objective:** Test environmental thermal suitability (`GDD`) and human transport corridor proximity (`km` to Amtrak Downeaster rail, airports, and I-95 gateways) against county disease burden.
* **Technical Solutions:** Verified statistically significant correlations for both thermal suitability (`ρ = +0.665, p = 0.0050`) and transport corridor proximity (`ρ = -0.736, p = 0.0012`) alongside rural treatment affordability squeeze (`ρ = -0.988, p < 0.0001`).

## Entry 3: Cartographic Production (`ANSI B` `17" × 11"`)
* **Objective:** Produce a 300-DPI statewide One Health poster in QGIS 3.44 pairing choropleth county risk, categorized transport gateway symbols, and statistical validation plots.
