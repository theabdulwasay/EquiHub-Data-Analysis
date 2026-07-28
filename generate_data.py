"""
Generates a realistic synthetic dataset that mirrors the Sarpanah
horse-marketplace-and-forum schema, for use in the data analyst project.

Run: python generate_data.py
Outputs CSVs into ./data/
"""
import numpy as np
import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(42)
random.seed(42)
np.random.seed(42)

N_USERS = 220
N_HORSES = 850
N_TOPICS = 420
N_COMMENTS_PER_TOPIC_MAX = 18

# ---------------------------------------------------------------
# Breeds (matches seed_data.py in the Django backend)
# ---------------------------------------------------------------
BREEDS = pd.DataFrame([
    ("Marwari", "India", "Tent pegging, endurance", "local", 350000, 900000),
    ("Kathiawari", "India", "Tent pegging, endurance", "local", 300000, 800000),
    ("Baluchi", "Pakistan", "Tent pegging, working horse", "local", 180000, 500000),
    ("Punjab / Sindh Local", "Pakistan", "Tent pegging, riding", "local", 120000, 400000),
    ("Arabian", "Arabian Peninsula", "Endurance, show, breeding", "imported", 900000, 3500000),
    ("Thoroughbred", "England", "Racing", "imported", 1200000, 6000000),
    ("Akhal-Teke", "Turkmenistan", "Endurance, show", "imported", 1500000, 5500000),
    ("Andalusian (PRE)", "Spain", "Dressage, show", "imported", 1800000, 7000000),
    ("Friesian", "Netherlands", "Dressage, show, driving", "imported", 2000000, 8000000),
    ("Quarter Horse", "United States", "Riding, racing, working", "imported", 700000, 2800000),
], columns=["breed", "origin_country", "known_for", "origin_type", "price_min", "price_max"])
BREEDS["breed_id"] = range(1, len(BREEDS) + 1)

LOCATIONS = [
    "Lahore", "Karachi", "Islamabad", "Multan", "Faisalabad", "Rawalpindi",
    "Peshawar", "Sialkot", "Bahawalpur", "Hyderabad", "Quetta", "Gujranwala",
    "Sargodha", "Sahiwal", "Dera Ghazi Khan",
]

GENDERS = ["stallion", "mare", "gelding", "colt", "filly"]
PURPOSES = ["tent_pegging", "racing", "show", "breeding", "riding", "endurance", "polo", "other"]
STATUSES_WEIGHTED = ["available"] * 6 + ["sold"] * 3 + ["reserved"] * 1

CATEGORIES = pd.DataFrame([
    ("Tent Pegging", "🏇"),
    ("Health & Veterinary Care", "🩺"),
    ("Training & Behaviour", "🐴"),
    ("Breeding & Bloodlines", "🧬"),
    ("Buying & Selling Advice", "💰"),
    ("General Discussion", "💬"),
], columns=["category", "icon"])
CATEGORIES["category_id"] = range(1, len(CATEGORIES) + 1)

START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2026, 7, 28)


def random_date(start=START_DATE, end=END_DATE):
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))


# ---------------------------------------------------------------
# Users
# ---------------------------------------------------------------
users = []
for uid in range(1, N_USERS + 1):
    is_seller = random.random() < 0.55
    users.append({
        "user_id": uid,
        "username": fake.user_name(),
        "location": random.choice(LOCATIONS),
        "is_seller": is_seller,
        "joined_at": random_date(),
    })
users_df = pd.DataFrame(users)

# ---------------------------------------------------------------
# Horses
# Tent-pegging local breeds are cheaper & more numerous (reflecting
# the regional market); imported show/dressage breeds are rarer and
# pricier. Purpose correlates with breed origin.
# ---------------------------------------------------------------
seller_ids = users_df[users_df.is_seller].user_id.tolist()

horses = []
for hid in range(1, N_HORSES + 1):
    breed_row = BREEDS.sample(1, weights=[0.16, 0.13, 0.14, 0.15, 0.09, 0.07, 0.05, 0.06, 0.06, 0.09]).iloc[0]
    is_local = breed_row.origin_type == "local"

    # purpose leans toward tent pegging for local breeds
    if is_local:
        purpose = np.random.choice(
            ["tent_pegging", "riding", "endurance", "other"], p=[0.55, 0.2, 0.15, 0.10]
        )
    else:
        purpose = np.random.choice(
            ["show", "racing", "breeding", "riding", "polo", "other"],
            p=[0.28, 0.22, 0.18, 0.14, 0.1, 0.08]
        )

    age = int(np.clip(np.random.gamma(shape=3, scale=2.2), 1, 22))
    height = round(np.random.normal(14.7 if is_local else 15.6, 0.7), 1)
    height = float(np.clip(height, 11.5, 18.0))

    base_price = np.random.uniform(breed_row.price_min, breed_row.price_max)
    # age depreciation/appreciation curve: horses peak around 6-10 yrs
    age_factor = 1 - abs(age - 8) * 0.018
    # tent pegging & racing purpose commands a small premium for local breeds
    purpose_factor = 1.12 if purpose in ("tent_pegging", "racing") else 1.0
    price = max(60000, base_price * age_factor * purpose_factor * np.random.uniform(0.9, 1.1))

    created = random_date()
    status = random.choice(STATUSES_WEIGHTED)
    views = int(np.random.poisson(45) + (10 if status == "sold" else 0))

    horses.append({
        "horse_id": hid,
        "owner_id": random.choice(seller_ids),
        "breed_id": int(breed_row.breed_id),
        "breed": breed_row.breed,
        "origin_type": breed_row.origin_type,
        "gender": random.choice(GENDERS),
        "age_years": age,
        "height_hands": height,
        "purpose": purpose,
        "price": round(price, -3),
        "negotiable": random.random() < 0.7,
        "location": random.choice(LOCATIONS),
        "status": status,
        "is_vaccinated": random.random() < 0.68,
        "views": views,
        "created_at": created,
    })

horses_df = pd.DataFrame(horses)

# ---------------------------------------------------------------
# Forum topics & comments
# Tent Pegging and Health categories are the most active, mirroring
# a real equestrian community's engagement pattern.
# ---------------------------------------------------------------
cat_weights = [0.30, 0.22, 0.16, 0.12, 0.12, 0.08]  # tent pegging most active

topics = []
comments = []
comment_id = 1
for tid in range(1, N_TOPICS + 1):
    cat = CATEGORIES.sample(1, weights=cat_weights).iloc[0]
    author = random.choice(users_df.user_id.tolist())
    created = random_date()
    is_pinned = random.random() < 0.04
    n_comments = int(np.clip(np.random.poisson(4 if cat.category == "Tent Pegging" else 2.3), 0, N_COMMENTS_PER_TOPIC_MAX))
    views = int(np.random.poisson(70 if is_pinned else 30) + n_comments * np.random.randint(3, 9))

    topics.append({
        "topic_id": tid,
        "category_id": int(cat.category_id),
        "category": cat.category,
        "author_id": author,
        "is_pinned": is_pinned,
        "views": views,
        "comment_count": n_comments,
        "created_at": created,
    })

    for _ in range(n_comments):
        comments.append({
            "comment_id": comment_id,
            "topic_id": tid,
            "author_id": random.choice(users_df.user_id.tolist()),
            "created_at": created + timedelta(hours=random.randint(1, 900)),
        })
        comment_id += 1

topics_df = pd.DataFrame(topics)
comments_df = pd.DataFrame(comments)

# ---------------------------------------------------------------
# Save
# ---------------------------------------------------------------
BREEDS.to_csv("data/breeds.csv", index=False)
CATEGORIES.to_csv("data/forum_categories.csv", index=False)
users_df.to_csv("data/users.csv", index=False)
horses_df.to_csv("data/horses.csv", index=False)
topics_df.to_csv("data/forum_topics.csv", index=False)
comments_df.to_csv("data/forum_comments.csv", index=False)

print("Generated:")
print(f"  users.csv           {len(users_df)} rows")
print(f"  horses.csv          {len(horses_df)} rows")
print(f"  forum_topics.csv    {len(topics_df)} rows")
print(f"  forum_comments.csv  {len(comments_df)} rows")
