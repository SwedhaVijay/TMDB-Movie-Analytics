# Reel Insights: TMDB Movie Analytics

**Live App:** https://tmdb-movie-analytics-lz7jrnztez6nbwjhgsrjva.streamlit.app/  
**Repository:** https://github.com/SwedhaVijay/tmdb-movie-analytics

## Overview
End-to-end movie analytics project combining data cleaning, SQLite querying, Pandas feature engineering, visualizations, and a multipage Streamlit dashboard over **2,503 movies** (`tmdb_movies.db`, ~3.45 MB).

## Project Structure
- `app.py`: Main entry point, database loader, and multipage navigation.
- `pages/`: Multipage views (`1_Filters.py`, `2_Dashboard.py`, `3_Query_Explorer.py`).
- `data/tmdb_movies.db`: SQLite database containing movies, genres, cast, crew, and keyword tables.
- `notebooks/`: Analysis notebooks (`01_data_cleaning.ipynb`, `02_sql_analysis.ipynb`, `03_pandas_analysis.ipynb`, `04_visualizations.ipynb`).
- `requirements.txt`: Python dependencies for local and Streamlit Community Cloud runs.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt


**##Top 5 Insights & Recommendations**
Budget vs. Revenue (r = 0.678 across 2,370 valid films): Budget and revenue show a moderately strong positive correlation across the 2,370 movies (94.7%) with non-zero financials, though wide residual variance still exists—pair big-budget greenlights with concept testing and audience-demand validation.

Missing Financials (90 zero/missing budgets, 102 zero/missing revenues): Keep all 2,503 movies in catalog, rating, and metadata counts, but exclude incomplete records when computing ROI or profit margins so missing zeros don't bias financial averages.

Genre Balance (Drama leads volume at 937; War leads quality at 7.36): Drama anchors catalog breadth with 937 titles, while War achieves the highest average rating among genres with at least 20 movies (7.36 across 85 films)—balance high-volume slate staples with prestige/niche releases.

Outliers & Anomalies (58.5–166.5 min IQR; 60 runtime outliers): Flag the 60 movies outside the 58.5 to 166.5 minute IQR bounds (plus popularity-vs-vote Z-score spikes) separately during QA so shorts, extended cuts, and viral anomalies don't distort typical runtime or engagement benchmarks.

Talent & Metadata (Spielberg 27, Jackson 39, "based on novel or book" 449): Anchor discovery, packaging, and franchise pipelines around proven collaborators and recurring IP hooks—led by Steven Spielberg (27 directing credits), Samuel L. Jackson (39 acting credits), and based on novel or book (449 occurrences).
