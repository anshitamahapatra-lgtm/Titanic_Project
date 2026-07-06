import pandas as pd

df = pd.read_csv("Titanic-Dataset.csv")

print("\nNumeric Attributes")
numeric = df.select_dtypes(include=['int64','float64']).columns
print(numeric)

print("\nNominal Attributes")
nominal = ['Sex','Embarked']
print(nominal)

print("\nBinary Attributes")
binary = ['Survived']
print(binary)