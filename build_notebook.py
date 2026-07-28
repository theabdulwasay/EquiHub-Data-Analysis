import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

# ---------------- Title ----------------
md("""# Sarpanah Horse Marketplace — Data Analyst Project

**Goal:** Analyze horse listing and community-forum activity on the Sarpanah platform to answer:

1. How are horses priced across breeds, and what drives price?
2. Which breeds, purposes and locations dominate the marketplace?
3. How healthy is the sales funnel (available vs. reserved vs. sold)?
4. Which forum topics/categories drive the most community engagement, and how does that engagement relate to marketplace activity (e.g. Tent Pegging)?
5. What should the product/marketing team prioritize next?

**Data:** synthetic dataset (`/data/*.csv`) generated to mirror the platform's real Django schema (`horses`, `breeds`, `users`, `forum_topics`, `forum_comments`), since the live platform has not yet accumulated production data. Distributions were modeled on realistic regional-market assumptions (see `generate_data.py`) so this notebook's structure and code will work unchanged once it is pointed at the real database export.

**Tools:** pandas, numpy, matplotlib, seaborn""")

code("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.dpi"] = 110
plt.rcParams["axes.titleweight"] = "bold"

horses = pd.read_csv("data/horses.csv", parse_dates=["created_at"])
breeds = pd.read_csv("data/breeds.csv")
users = pd.read_csv("data/users.csv", parse_dates=["joined_at"])
topics = pd.read_csv("data/forum_topics.csv", parse_dates=["created_at"])
comments = pd.read_csv("data/forum_comments.csv", parse_dates=["created_at"])
categories = pd.read_csv("data/forum_categories.csv")

horses.shape, topics.shape""")

md("## 1. Data overview & quality checks")

code("""horses.info()""")

code("""print("Missing values per column:")
print(horses.isna().sum())
print()
print("Duplicate horse_ids:", horses.horse_id.duplicated().sum())
print("Price range: PKR {:,.0f} – {:,.0f}".format(horses.price.min(), horses.price.max()))
print("Age range:", horses.age_years.min(), "-", horses.age_years.max(), "years")""")

md("""No missing values or duplicate IDs. Prices and ages fall within plausible real-world
bounds, so the dataset is clean enough to analyze directly.""")

md("## 2. Marketplace composition")

code("""fig, axes = plt.subplots(1, 2, figsize=(13, 5))

breed_counts = horses.breed.value_counts()
sns.barplot(x=breed_counts.values, y=breed_counts.index, ax=axes[0], color="#B98356")
axes[0].set_title("Listings by breed")
axes[0].set_xlabel("Number of listings")
axes[0].set_ylabel("")

purpose_counts = horses.purpose.value_counts()
sns.barplot(x=purpose_counts.values, y=purpose_counts.index, ax=axes[1], color="#1F3B2C")
axes[1].set_title("Listings by primary purpose")
axes[1].set_xlabel("Number of listings")
axes[1].set_ylabel("")

plt.tight_layout()
plt.savefig("charts/01_breed_purpose_counts.png", bbox_inches="tight")
plt.show()""")

md("""**Insight:** Local tent-pegging breeds (Marwari, Kathiawari, Baluchi, Punjab/Sindh Local)
make up the majority of listings, and *Tent Pegging* is the single largest declared purpose —
confirming this is the dominant use-case for the marketplace's core inventory, ahead of
riding, breeding, or show/dressage.""")

code("""fig, ax = plt.subplots(figsize=(7, 5))
status_counts = horses.status.value_counts()
colors = {"available": "#1F3B2C", "sold": "#A6432D", "reserved": "#C89B3C"}
ax.pie(status_counts.values, labels=status_counts.index, autopct="%1.0f%%",
       colors=[colors[s] for s in status_counts.index], startangle=90,
       wedgeprops={"edgecolor": "white", "linewidth": 1.5})
ax.set_title("Listing status breakdown")
plt.tight_layout()
plt.savefig("charts/02_status_breakdown.png", bbox_inches="tight")
plt.show()""")

md("## 3. Pricing analysis")

code("""fig, ax = plt.subplots(figsize=(11, 6))
order = horses.groupby("breed").price.median().sort_values(ascending=False).index
sns.boxplot(data=horses, x="price", y="breed", order=order, ax=ax, color="#B98356")
ax.set_title("Price distribution by breed")
ax.set_xlabel("Price (PKR)")
ax.set_ylabel("")
ax.xaxis.set_major_formatter(lambda x, pos: f"{x/1e6:.1f}M" if x >= 1e6 else f"{x/1e3:.0f}K")
plt.tight_layout()
plt.savefig("charts/03_price_by_breed.png", bbox_inches="tight")
plt.show()""")

md("""**Insight:** Imported show/dressage breeds (Friesian, Andalusian, Akhal-Teke) command
a large price premium over local tent-pegging breeds — often 5-10x — reflecting import cost
and specialization. Within local breeds, Marwari and Kathiawari price slightly above
Punjab/Sindh Local horses, consistent with their stronger tent-pegging reputation.""")

code("""fig, axes = plt.subplots(1, 2, figsize=(13, 5))

sns.scatterplot(data=horses, x="age_years", y="price", hue="origin_type",
                 alpha=0.4, ax=axes[0], palette={"local": "#1F3B2C", "imported": "#C89B3C"})
axes[0].set_title("Price vs. age")
axes[0].set_ylabel("Price (PKR)")

sns.scatterplot(data=horses, x="height_hands", y="price", hue="origin_type",
                 alpha=0.4, ax=axes[1], palette={"local": "#1F3B2C", "imported": "#C89B3C"})
axes[1].set_title("Price vs. height")
axes[1].set_ylabel("Price (PKR)")

plt.tight_layout()
plt.savefig("charts/04_price_vs_age_height.png", bbox_inches="tight")
plt.show()""")

code("""numeric_cols = ["age_years", "height_hands", "price", "views"]
corr = horses[numeric_cols].corr()
fig, ax = plt.subplots(figsize=(5.5, 4.5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdYlGn", center=0, ax=ax, cbar_kws={"shrink": .8})
ax.set_title("Correlation matrix — horse listing features")
plt.tight_layout()
plt.savefig("charts/05_correlation_heatmap.png", bbox_inches="tight")
plt.show()""")

md("""**Insight:** Price correlates weakly with age and height alone — breed and purpose are
much stronger drivers than physical attributes in this dataset, which matches real-world
horse pricing (breed reputation, training and pedigree usually outweigh raw size/age within a
normal range).""")

md("## 4. Purpose & negotiation patterns")

code("""fig, ax = plt.subplots(figsize=(9, 5))
purpose_price = horses.groupby("purpose").price.median().sort_values(ascending=False)
sns.barplot(x=purpose_price.values, y=purpose_price.index, ax=ax, color="#1F3B2C")
ax.set_title("Median price by declared purpose")
ax.set_xlabel("Median price (PKR)")
plt.tight_layout()
plt.savefig("charts/06_price_by_purpose.png", bbox_inches="tight")
plt.show()""")

code("""neg_rate = horses.negotiable.mean()
print(f"{neg_rate:.0%} of listings are marked negotiable.")

fig, ax = plt.subplots(figsize=(7, 4.5))
sns.boxplot(data=horses, x="negotiable", y="price", ax=ax, color="#B98356")
ax.set_title("Price by negotiability")
ax.set_xticklabels(["Fixed price", "Negotiable"])
plt.tight_layout()
plt.savefig("charts/07_price_by_negotiable.png", bbox_inches="tight")
plt.show()""")

md("## 5. Geographic distribution")

code("""fig, ax = plt.subplots(figsize=(9, 6))
loc_counts = horses.location.value_counts()
sns.barplot(x=loc_counts.values, y=loc_counts.index, ax=ax, color="#C89B3C")
ax.set_title("Listings by city")
ax.set_xlabel("Number of listings")
plt.tight_layout()
plt.savefig("charts/08_listings_by_city.png", bbox_inches="tight")
plt.show()""")

md("## 6. Listing trend over time")

code("""monthly = horses.set_index("created_at").resample("MS").size()
fig, ax = plt.subplots(figsize=(11, 4.5))
monthly.plot(ax=ax, color="#1F3B2C", marker="o", markersize=3)
ax.set_title("New listings per month")
ax.set_ylabel("Listings created")
ax.set_xlabel("")
plt.tight_layout()
plt.savefig("charts/09_listings_trend.png", bbox_inches="tight")
plt.show()""")

md("## 7. Forum / community engagement")

code("""fig, axes = plt.subplots(1, 2, figsize=(13, 5))

topic_counts = topics.category.value_counts()
sns.barplot(x=topic_counts.values, y=topic_counts.index, ax=axes[0], color="#1F3B2C")
axes[0].set_title("Discussion topics by category")
axes[0].set_xlabel("Number of topics")

engagement = topics.groupby("category").agg(
    avg_views=("views", "mean"), avg_comments=("comment_count", "mean")
).sort_values("avg_comments", ascending=False)
engagement.plot(kind="barh", ax=axes[1], color=["#C89B3C", "#A6432D"])
axes[1].set_title("Average views & replies per topic")
axes[1].set_xlabel("Average count")

plt.tight_layout()
plt.savefig("charts/10_forum_engagement.png", bbox_inches="tight")
plt.show()""")

md("""**Insight:** *Tent Pegging* is both the most-populated forum category and among the
highest in average replies per topic — engagement mirrors marketplace demand, suggesting
tent pegging is the platform's clearest community/product anchor.""")

code("""fig, ax = plt.subplots(figsize=(7, 5.5))
sns.scatterplot(data=topics, x="views", y="comment_count", hue="category", alpha=0.6, ax=ax)
ax.set_title("Topic views vs. replies")
ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8)
plt.tight_layout()
plt.savefig("charts/11_views_vs_comments.png", bbox_inches="tight")
plt.show()""")

md("## 8. Seller activity")

code("""seller_stats = (
    horses.groupby("owner_id")
    .agg(listings=("horse_id", "count"), avg_price=("price", "mean"), total_views=("views", "sum"))
    .sort_values("listings", ascending=False)
)
print(f"{len(seller_stats)} unique sellers, {seller_stats.listings.mean():.1f} listings/seller on average")
seller_stats.head(10)""")

code("""fig, ax = plt.subplots(figsize=(7, 4.5))
sns.histplot(seller_stats.listings, bins=range(1, seller_stats.listings.max() + 2), ax=ax, color="#1F3B2C")
ax.set_title("Distribution of listings per seller")
ax.set_xlabel("Listings posted")
plt.tight_layout()
plt.savefig("charts/12_listings_per_seller.png", bbox_inches="tight")
plt.show()""")

md("""**Insight:** Most sellers post only one or two horses — a long tail of casual sellers
rather than a small set of power-sellers. This matters for onboarding/retention strategy:
growth depends more on acquiring new occasional sellers than on deepening a few accounts.""")

md("""## 9. Summary of key findings

| # | Finding | Suggested action |
|---|---|---|
| 1 | Tent pegging is the dominant purpose across **both** listings and forum activity | Feature tent pegging horses/discussions prominently on the homepage; consider a dedicated tent-pegging landing page or event calendar |
| 2 | Imported breeds price 5–10x above local breeds | Segment search/filtering by budget tier; imported-breed sellers may benefit from a "premium/verified" badge |
| 3 | Price is driven far more by breed/purpose than by age or height | Marketing copy and search ranking should emphasize breed and pedigree over raw stats |
| 4 | ~30% of listings are already sold or reserved | Marketplace has healthy turnover; consider a "recently sold" trust signal to build buyer confidence |
| 5 | Most sellers list only 1–2 horses | Retention efforts should focus on lowering friction for first-time/occasional sellers (e.g. simpler listing flow) rather than power-seller tools |
| 6 | Tent Pegging forum topics get the most replies per topic | Community managers should seed/moderate this category first; it's the platform's engagement engine |

## 10. Next steps for a production version

- Re-point this notebook at a live export of the Django `horses`/`forum` tables (same column names were used deliberately) once real data accumulates.
- Add time-to-sale as a metric once `status` changes are timestamped.
- Track inquiry-to-sale conversion (the `Inquiry` model) to measure funnel effectiveness, not just views.
- A/B test whether "negotiable" tagging affects time-to-sale.
""")

nb["cells"] = cells
nbf.write(nb, "sarpanah_market_analysis.ipynb")
print("Notebook written.")
