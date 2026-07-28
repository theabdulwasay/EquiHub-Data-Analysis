# Sarpanah — Data Analyst Project

Exploratory data analysis of the Sarpanah horse marketplace and community forum:
pricing by breed, purpose and demographics, listing funnel health, geographic
spread, and forum engagement patterns — with a summary of findings and
suggested product actions.

## Contents

```
horse_data_analyst/
├── generate_data.py               synthetic dataset generator (schema-matched to the Django app)
├── build_notebook.py              script that programmatically builds the notebook
├── sarpanah_market_analysis.ipynb the analysis notebook (already executed, with charts inline)
├── data/                          CSV datasets
│   ├── users.csv
│   ├── breeds.csv
│   ├── horses.csv
│   ├── forum_categories.csv
│   ├── forum_topics.csv
│   └── forum_comments.csv
└── charts/                        exported PNG charts (also embedded in the notebook)
```

## Why synthetic data?

The live Sarpanah platform (the Django + React app) has not yet accumulated
real listings or forum activity. `generate_data.py` produces a dataset with
the **same column names and structure** as the platform's actual database
tables (`horses`, `breeds`, `users`, `forum_topics`, `forum_comments`), with
distributions modeled on realistic regional-market assumptions (e.g. local
tent-pegging breeds are more numerous and cheaper than imported show breeds).

This means the notebook's code will run unchanged once pointed at a real
export — just swap the CSVs in `data/` for a database dump, or adapt the
`pd.read_csv` calls to a SQL query against the production SQLite/Postgres
database.

## How to run

```bash
pip install pandas numpy matplotlib seaborn faker jupyter nbconvert

# regenerate the dataset (optional — a version is already included)
python generate_data.py

# open interactively
jupyter notebook sarpanah_market_analysis.ipynb

# or re-run headlessly and refresh outputs
jupyter nbconvert --to notebook --execute --inplace sarpanah_market_analysis.ipynb
```

## What's inside the notebook

1. Data overview & quality checks
2. Marketplace composition (breed & purpose mix, listing status)
3. Pricing analysis (by breed, age, height, correlation matrix)
4. Purpose & negotiation patterns
5. Geographic distribution
6. Listing trend over time
7. Forum / community engagement (by category, views vs. replies)
8. Seller activity (listings per seller)
9. **Summary of key findings** with suggested product actions
10. Next steps for moving this to production data
