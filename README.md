# 🐎 Sarpanah — Horse Marketplace Data Analytics

<p align="center">

<img src="https://readme-typing-svg.demolab.com?font=Poppins&weight=600&size=30&duration=3000&pause=1000&color=8B4513&center=true&vCenter=true&width=850&lines=Horse+Marketplace+Data+Analytics;Business+Intelligence+%26+EDA;Python+%7C+Pandas+%7C+Matplotlib+%7C+Jupyter" />

</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter)
![EDA](https://img.shields.io/badge/EDA-Business%20Analytics-success?style=for-the-badge)

</p>

---

# 📖 Overview

**Sarpanah** is a Business Intelligence and Exploratory Data Analysis project built around a horse buying, selling, and community marketplace.

The project analyzes marketplace performance, pricing behavior, seller activity, geographic trends, and forum engagement using a synthetic dataset that mirrors the production Django database schema.

The goal is to generate actionable business insights that help improve marketplace growth, user engagement, and decision-making.

---

# ✨ Features

### 📊 Data Analytics

- Data Cleaning
- Data Validation
- Missing Value Detection
- Duplicate Detection
- Summary Statistics

### 🐎 Marketplace Analytics

- Breed Analysis
- Price Distribution
- Horse Purpose Analysis
- Listing Status Analysis
- Geographic Distribution

### 👤 Seller Analytics

- Seller Performance
- Listings per Seller
- Average Listing Price
- Seller Ranking

### 💬 Community Analytics

- Forum Categories
- Topic Analysis
- Comment Analysis
- Engagement Metrics
- Community Growth

### 📈 Business Intelligence

- KPI Analysis
- Trend Analysis
- Correlation Analysis
- Product Recommendations
- Business Insights

---

# 📑 Table of Contents

- Overview
- Features
- Project Structure
- Dataset
- Installation
- Analysis Workflow
- Charts
- Business Questions
- Insights
- Technologies
- Future Improvements
- Author

---

# 📂 Project Structure

```text
horse_data_analyst/

├── generate_data.py
├── build_notebook.py
├── sarpanah_market_analysis.ipynb
│
├── data/
│   ├── users.csv
│   ├── breeds.csv
│   ├── horses.csv
│   ├── forum_categories.csv
│   ├── forum_topics.csv
│   └── forum_comments.csv
│
├── charts/
│   ├── breed_distribution.png
│   ├── price_distribution.png
│   ├── listings_by_city.png
│   ├── seller_activity.png
│   ├── forum_engagement.png
│   └── ...
│
└── README.md
```

---

# 📊 Project Dashboard

> Replace these images with your own screenshots.

<p align="center">

<img src="screenshots/dashboard.png" width="90%">

</p>

---

# 📈 Analysis Workflow

```text
             Synthetic Dataset
                     │
                     ▼
            Data Cleaning & Validation
                     │
                     ▼
      Exploratory Data Analysis (EDA)
                     │
                     ▼
        Charts & Visualizations
                     │
                     ▼
          Business Intelligence
                     │
                     ▼
       Recommendations & Insights
```

---

# 📊 Dataset Overview

| Dataset | Description |
|----------|-------------|
| users.csv | User Information |
| breeds.csv | Horse Breed Details |
| horses.csv | Marketplace Listings |
| forum_categories.csv | Community Categories |
| forum_topics.csv | Discussion Topics |
| forum_comments.csv | User Comments |

---

# 📈 Analysis Modules

## 🐎 Marketplace Analysis

- Breed Distribution
- Listing Status
- Horse Purpose
- Marketplace Composition

---

## 💰 Pricing Analysis

- Average Price by Breed
- Price Distribution
- Price vs Age
- Price vs Height
- Correlation Heatmap

---

## 🌍 Geographic Analysis

- Listings by City
- Regional Distribution
- Marketplace Coverage

---

## 👤 Seller Analytics

- Seller Activity
- Listings per Seller
- Average Price
- Seller Ranking

---

## 💬 Community Analytics

- Discussion Categories
- Forum Topics
- Comment Analysis
- Community Engagement

---

# 📸 Charts Included

✔ Breed Distribution

✔ Price Distribution

✔ Price by Breed

✔ Price vs Age

✔ Correlation Matrix

✔ Listing Status

✔ Seller Analytics

✔ Marketplace Trends

✔ Geographic Analysis

✔ Forum Engagement

✔ Discussion Categories

✔ Monthly Listing Growth

---

# 💡 Business Questions

This project answers questions such as:

- Which horse breeds command the highest prices?
- Which breeds dominate the marketplace?
- Which cities have the most listings?
- What factors influence horse prices?
- Which sellers contribute the most inventory?
- Which forum categories generate the highest engagement?
- How healthy is the marketplace sales funnel?
- What improvements can increase user engagement?

---

# 📊 Key Business Insights

- Imported horse breeds have significantly higher prices than local breeds.
- Tent Pegging dominates both marketplace listings and forum discussions.
- Breed influences pricing more than age or height.
- Most sellers are occasional sellers with only a few listings.
- Community engagement closely reflects marketplace demand.
- Negotiable listings make up the majority of the marketplace.

---

# 📈 Technologies Used

| Technology | Purpose |
|------------|---------|
| 🐍 Python | Programming |
| 🐼 Pandas | Data Analysis |
| 🔢 NumPy | Numerical Computing |
| 📊 Matplotlib | Data Visualization |
| 📓 Jupyter Notebook | Interactive Analysis |
| 🎲 Faker | Synthetic Data Generation |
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
