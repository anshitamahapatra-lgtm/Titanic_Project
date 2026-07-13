# ==========================================
# (c) Dissimilarity for Nominal Attributes
# Example:
# Sex and Embarked
# Simple Matching Dissimilarity
# ==========================================

import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")

sex = df['Sex']
embarked = df['Embarked']

count = 0
total = 0

for s, e in zip(sex, embarked):

    if pd.isna(s) or pd.isna(e):
        continue

    total += 1

    if s != e:
        count += 1

dissimilarity = count / total

print("\nNominal Attribute Dissimilarity")
print("Number of Mismatches =", count)
print("Total Comparisons =", total)
print("Sex vs Embarked =", dissimilarity)