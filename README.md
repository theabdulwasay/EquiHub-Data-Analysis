
# 🐎 Sarpanah — Horse Marketplace Data Analytics

> End-to-end Exploratory Data Analysis (EDA) project for the **Sarpanah Horse Marketplace** using a realistic synthetic dataset.

## 🚀 Overview

This project analyzes a horse buying, selling, and community platform to uncover business insights related to:

- 🐎 Marketplace composition
- 💰 Horse pricing
- 🌍 Geographic distribution
- 👤 Seller activity
- 💬 Forum engagement
- 📈 Marketplace trends

The analysis is performed in **Python** using **Pandas**, **NumPy**, **Matplotlib**, and **Jupyter Notebook**.

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Data Analysis |
| Pandas | Data Cleaning & EDA |
| NumPy | Numerical Computing |
| Matplotlib | Visualization |
| Jupyter | Interactive Notebook |
| Faker | Synthetic Data |

---

## 📂 Project Structure

```text
horse_data_analyst/
├── charts/
├── data/
├── generate_data.py
├── build_notebook.py
├── sarpanah_market_analysis.ipynb
└── README.md
```

---

## 📊 Dataset

- users.csv
- breeds.csv
- horses.csv
- forum_categories.csv
- forum_topics.csv
- forum_comments.csv

Synthetic data mirrors the Django production schema so the notebook can later be connected directly to a real database export.

---

## ▶️ Installation

```bash
git clone https://github.com/yourusername/sarpanah-data-analysis.git
cd horse_data_analyst

pip install pandas numpy matplotlib seaborn faker notebook nbconvert

python generate_data.py

jupyter notebook sarpanah_market_analysis.ipynb
```

---

# 📈 Analysis Workflow

```text
Generate Dataset
      │
      ▼
Load CSV Files
      │
      ▼
Data Cleaning
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Visualization
      │
      ▼
Business Insights
      │
      ▼
Recommendations
```

---

# 📸 Charts

## Marketplace Composition

<p align="center">
<img src="charts/01_breed_purpose_counts.png" width="48%">
<img src="charts/02_status_breakdown.png" width="48%">
</p>

## Pricing

<p align="center">
<img src="charts/03_price_by_breed.png" width="48%">
<img src="charts/04_price_vs_age_height.png" width="48%">
</p>

## Correlation

<p align="center">
<img src="charts/05_correlation_heatmap.png" width="75%">
</p>

## Purpose & Negotiation

<p align="center">
<img src="charts/06_price_by_purpose.png" width="48%">
<img src="charts/07_price_by_negotiable.png" width="48%">
</p>

## Geography

<p align="center">
<img src="charts/08_listings_by_city.png" width="48%">
<img src="charts/09_listings_trend.png" width="48%">
</p>

## Community

<p align="center">
<img src="charts/10_forum_engagement.png" width="48%">
<img src="charts/11_views_vs_comments.png" width="48%">
</p>

## Seller Analytics

<p align="center">
<img src="charts/12_listings_per_seller.png" width="70%">
</p>

---

## 💡 Key Questions

- Which breeds are most valuable?
- Which cities have the most listings?
- Which purposes dominate the marketplace?
- How active are sellers?
- Which forum categories receive the most engagement?
- Which pricing patterns exist?

---

## 🌟 Key Insights

- Imported breeds command premium prices.
- Local breeds dominate marketplace inventory.
- Tent Pegging is a leading marketplace category.
- Seller activity is concentrated among a smaller group of users.
- Community engagement reflects marketplace demand.

---

## 🚀 Future Improvements

- Power BI Dashboard
- Tableau Dashboard
- PostgreSQL Integration
- Machine Learning Price Prediction
- Recommendation Engine
- Real-Time Analytics

---

## 👨‍💻 Author

**Abdul Wasay**

BS Computer Science • Data Science Specialization

---

## ⭐ Support

If you enjoyed this project:

- ⭐ Star the repository
- 🍴 Fork it
- 🐛 Open issues
- 🚀 Submit pull requests

---

<p align="center">

**Built with ❤️ using Python, Pandas, Matplotlib & Jupyter Notebook**

</p>
