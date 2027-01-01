import pandas as pd

df = pd.read_csv("data.csv")

print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("\nInfo:")
print(df.info())
print("\nDescribe:")
print(df.describe())
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())