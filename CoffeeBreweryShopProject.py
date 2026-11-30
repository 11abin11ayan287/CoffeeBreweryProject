"""CoffeeBreweryShop - Group Project (code skeleton)
Run from the folder that contains data/:   python3 coffeebrewery_project.py
Packages: pandas, matplotlib, scikit-learn   (csv and sqlite3 come with Python)

Business goal : clean the coffee shop's data, answer the owner's 5 questions and give 3 decisions.
Method        : DETECT in SQL -> FIX in pandas -> VERIFY in SQL.
Final check   : Python total = SQL total = pandas total = Rs 419,240   (the owner's sheet shows Rs 423,860)

Write your code under each TODO. Everything else in this file is a comment.
"""

# TODO 1: Imports
#   standard library : csv, os, sqlite3
#   data             : pandas (as pd)
#   charts           : matplotlib with the "Agg" backend, matplotlib.pyplot (as plt)
#   machine learning : KMeans, LinearRegression, DecisionTreeClassifier, StandardScaler, train_test_split,
#                      accuracy_score, confusion_matrix, mean_absolute_error, r2_score

import csv, os

total_as_is = 0.0
total_unique_by_sale = 0.0
seen_sale_ids = set()
first_total = None

with open("Data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        raw_amount = (row.get("total_amount") or "").strip()
        if not raw_amount:
            continue

        amount = float(raw_amount)

        if first_total is None:
            first_total = amount

        total_as_is += amount

        sale_id = (row.get("sale_id") or "").strip()
        if sale_id and sale_id not in seen_sale_ids:
            seen_sale_ids.add(sale_id)
            total_unique_by_sale += amount

if first_total is not None:
    print("First total_amount:", first_total)
else:
    print("sales.csv is empty.")

print("Total (with duplicates as-is):", round(total_as_is, 2))
print("Total (unique sale_id):", round(total_unique_by_sale, 2))

# TODO 2: Setup - make the program run from the folder of this file, create the folders clean, charts and output,
#         and delete old coffeebrewery_raw.db / coffeebrewery.db files so every run starts fresh.

# ======================================================================
# DAY 1 - IT Foundation + Python
# ======================================================================

# %%
# ---- d1_files (IT Foundation) ----
# Owner's 5 questions: 1) How much did we earn? 2) What is running low?
#                      3) When are we busiest? 4) Who are our best customers?
#                      5) What do customers complain about?

# TODO 3: Print the sorted list of files in the data folder.
# In class (by hand): copy data/ to a backup folder and make it read-only; open sales.csv in Excel:
# sort, filter, SUM(total_amount), pivot payment_mode. Look for the 4 problems by eye.


# %%
# ---- d1_basics (Python) ----

# TODO 4: Declare shop (str), price (int), quantity (int), is_member (bool), name (str) and subtotal = price x quantity.
#         Values: CoffeeBreweryShop, 280, 2, True, Meera. Print one sentence with an f-string.


# %%
# ---- d1_decisions (if / for / while) ----

# TODO 5: For the bill totals 220, 580 and 1250 print Small bill (< 300), Medium bill (< 1000)
#         or Large bill (if / elif / else).


# TODO 6: Declare stock = 40 and days = 0. With a while loop (3 sold per day) count the days until stock reaches 5.
# Expected: Reorder after 12 days


# %%
# ---- d1_collections (list, tuple, dict, set) ----

# TODO 7: Declare cart (list of (item, price, quantity) tuples), prices (dict) and categories (set) for
#         Cold Brew 500ml: 280 x 2 and Chocolate Muffin: 140 x 1
#         (categories: Beverages, Snacks, Beverages).
#         Declare expensive (list comprehension: items priced above 200). Print the results.


# %%
# ---- d1_function ----

# TODO 8: Write the function calculate_bill(cart, is_member=False).
#         It returns the bill total of a cart. Members get 10% off, rounded to a whole rupee.
# Expected: member bill 630 | guest bill 700


# %%
# ---- d1_csv (files, try/except) : the FIRST of the three totals ----

# TODO 9: Open data/sales_2025.csv (it does not exist) inside try / except so the program does not crash.


# TODO 10: Read data/sales.csv with csv.DictReader. Declare raw_total (all rows) and python_total
#          (each sale_id counted once).
# Expected: Raw total 423860 | PYTHON TOTAL 419240

