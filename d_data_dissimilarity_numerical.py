# ==========================================
# (d) Numeric Attribute Dissimilarity
# Example:
# Age and Fare
# ==========================================

# Remove Missing Values

import pandas as pd
import numpy as np

# Read Dataset
df = pd.read_csv("Titanic-Dataset.csv")

# Select numeric attributes
temp = df[['Age', 'Fare']].dropna()

# Display two records used
print("First Passenger:")
print(temp.iloc[0])

print("\nSecond Passenger:")
print(temp.iloc[1])

# Take two records
age1 = temp.iloc[0]['Age']
fare1 = temp.iloc[0]['Fare']

age2 = temp.iloc[1]['Age']
fare2 = temp.iloc[1]['Fare']

# Euclidean Distance
distance = np.sqrt((age1 - age2)**2 + (fare1 - fare2)**2)

print("\nEuclidean Distance between Age and Fare:")
print(distance)