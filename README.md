# 📊 Sarpanah — Horse Marketplace Data Analytics Project

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter)
![EDA](https://img.shields.io/badge/EDA-Exploratory%20Data%20Analysis-success?style=for-the-badge)

</p>

---

# 📖 Project Overview

This project performs an **end-to-end Exploratory Data Analysis (EDA)** on the **Sarpanah Horse Marketplace**, a platform built for buying, selling, and discussing horses.

The analysis explores:

- 🐎 Horse marketplace trends
- 💰 Pricing behavior
- 🌍 Geographic distribution
- 👤 Seller activity
- 📈 Listing performance
- 💬 Community engagement
- 📊 Business insights
- 🚀 Product recommendations

The project uses a **synthetic dataset** that mirrors the structure of the actual Django database, making it production-ready once real marketplace data becomes available.

---

# 🎯 Project Objectives

The analysis aims to answer questions such as:

- Which horse breeds have the highest average prices?
- Which breeds are most popular?
- Which locations have the highest number of listings?
- How active are sellers?
- Which horse purposes dominate the marketplace?
- How healthy is the listing funnel?
- Which forum categories receive the most engagement?
- What business improvements can increase marketplace growth?

---

# 📂 Project Structure

```text
horse_data_analyst/

├── generate_data.py
│
├── build_notebook.py
│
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
│   ├── seller_activity.png
│   ├── listings_by_city.png
│   ├── forum_engagement.png
│   └── ...
│
└── README.md
```

---

# 📊 Dataset Overview

The project includes multiple datasets representing the complete marketplace ecosystem.

| Dataset | Description |
|----------|-------------|
| **users.csv** | Marketplace users and sellers |
| **breeds.csv** | Horse breed information |
| **horses.csv** | Horse listings |
| **forum_categories.csv** | Community categories |
| **forum_topics.csv** | Discussion topics |
| **forum_comments.csv** | Replies and comments |

---

# 🧩 Why Synthetic Data?

The live **Sarpanah Marketplace** is still under development and does not yet contain enough real-world marketplace activity.

To simulate realistic business conditions, this project generates synthetic data that:

- Matches the Django database schema
- Uses identical column names
- Preserves foreign key relationships
- Mimics realistic marketplace behavior
- Represents regional horse pricing patterns
- Simulates buyer and seller activity
- Includes forum discussions and engagement

Once production data becomes available, simply replace the CSV files or connect directly to the database without changing the notebook logic.

---

# 📈 Exploratory Data Analysis

The notebook covers a complete business analytics workflow.

## 1️⃣ Data Quality Assessment

- Missing values
- Duplicate records
- Data types
- Summary statistics
- Data consistency checks

---

## 2️⃣ Marketplace Overview

- Total horses
- Total sellers
- Total breeds
- Listing status distribution
- Marketplace composition

---

## 3️⃣ Breed Analysis

- Most popular breeds
- Average price by breed
- Breed distribution
- Imported vs Local breeds

---

## 4️⃣ Pricing Analysis

Visualizations include:

- Price Distribution
- Average Price by Breed
- Price by Horse Purpose
- Price vs Age
- Price vs Height
- Correlation Heatmap

---

## 5️⃣ Horse Purpose Analysis

Marketplace segmentation based on purpose:

- Tent Pegging
- Racing
- Breeding
- Riding
- Farm Work
- Polo
- Show Horses

---

## 6️⃣ Geographic Analysis

Marketplace activity across different cities.

Includes:

- Listings by City
- Average Price by Region
- Seller Distribution
- Geographic Heatmaps

---

## 7️⃣ Marketplace Trends

Business KPIs such as:

- Listings over time
- Active vs Sold horses
- Marketplace growth
- Listing lifecycle

---

## 8️⃣ Seller Analytics

Seller performance metrics including:

- Listings per seller
- Average listing price
- Seller ranking
- Most active sellers

---

## 9️⃣ Community Forum Analytics

Analyze engagement across discussion categories.

Topics include:

- Tent Pegging
- Horse Care
- Training
- Breeding
- General Discussion

Metrics include:

- Number of Topics
- Number of Replies
- Most Viewed Topics
- Engagement Rate

---

## 🔟 Business Insights

The notebook concludes with key findings, including:

- Highest-value horse breeds
- Best-performing marketplace categories
- Underrepresented regions
- Pricing patterns
- User engagement trends
- Marketplace opportunities

---

# 📊 Charts Included

The notebook exports publication-quality visualizations.

Examples include:

- Breed Distribution
- Horse Price Distribution
- Average Price by Breed
- Listings by City
- Marketplace Growth
- Correlation Matrix
- Seller Activity
- Listing Status
- Purpose Distribution
- Forum Engagement
- Top Categories
- Monthly Listing Trend

---

# ⚙️ Technologies Used

## Programming

- Python

---

## Data Analysis

- Pandas
- NumPy

---

## Data Visualization

- Matplotlib

---

## Notebook Environment

- Jupyter Notebook

---

## Data Generation

- Faker

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/sarpanah-data-analysis.git
```

Navigate to the project

```bash
cd horse_data_analyst
```

Install dependencies

```bash
pip install pandas numpy matplotlib faker notebook nbconvert
```

---

# ▶️ Generate Dataset

```bash
python generate_data.py
```

---

# ▶️ Open Notebook

```bash
jupyter notebook sarpanah_market_analysis.ipynb
```

---

# ▶️ Execute Notebook

```bash
jupyter nbconvert --to notebook --execute --inplace sarpanah_market_analysis.ipynb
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
Data Visualization
        │
        ▼
Business Insights
        │
        ▼
Recommendations
```

---

# 💡 Key Business Questions

The project answers questions such as:

- Which horse breeds generate the highest revenue?
- Which locations have the largest marketplace activity?
- Which horse purposes dominate listings?
- Which sellers contribute the most inventory?
- How engaged is the community forum?
- Which forum categories are growing fastest?
- What pricing trends exist across breeds?
- What product improvements could increase user engagement?

---

# 🌟 Future Improvements

Future enhancements may include:

- Interactive Power BI Dashboard
- Tableau Dashboard
- SQL Data Warehouse Integration
- PostgreSQL Support
- Live Django Database Connection
- Machine Learning Price Prediction
- Horse Recommendation System
- Seller Performance Dashboard
- Customer Segmentation
- Demand Forecasting
- Time Series Analysis
- AI-Powered Business Insights

---

# 📌 Production Integration

Once the live marketplace is operational:

- Replace synthetic CSVs with production exports
- Connect directly to PostgreSQL or SQLite
- Schedule automated data refreshes
- Build real-time dashboards
- Track KPIs continuously

---

# 👨‍💻 Author

**Abdul Wasay**

**BS Computer Science**

**Data Science Specialization**

---

# ⭐ Support

If you found this project useful:

⭐ Star this repository

🍴 Fork the project

🐛 Report issues

🚀 Contribute improvements

---

<p align="center">

## 📊 Turning Marketplace Data into Actionable Business Insights

**Built with ❤️ using Python, Pandas, Matplotlib & Jupyter Notebook**

</p>
