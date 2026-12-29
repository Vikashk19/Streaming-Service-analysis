# Streaming Service Analysis

User engagement and platform performance study across **1,000 active subscribers** (`streaming_service_data.csv`), combining Excel analysis, executive slides, and reproducible Python EDA.

## Repository Files
- `Streaming service analysis.xlsx` — Excel workbook with pivot analysis & charts.
- `Streaming service presentation.pptx` — Stakeholder slide deck.
- `streaming_service_data.csv` — Raw dataset (1,000 rows × 23 columns).
- `streaming_analysis.py` — Reproducible Python EDA script.
- `Streaming_Findings_Summary.md` — Verified KPI & segment summary.
- `streaming_genre_engagement.svg` / `streaming_country_engagement.svg` — Summary visualisations.

## Visual Overview
![Average Watch Hours by Genre](streaming_genre_engagement.svg)
![Average Watch Hours by Country](streaming_country_engagement.svg)

## Run Locally
```bash
pip install pandas
python streaming_analysis.py
```
