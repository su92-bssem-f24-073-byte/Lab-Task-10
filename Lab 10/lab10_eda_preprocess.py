import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

print("Before cleaning shape:", df.shape)
print("Columns:", list(df.columns))
print(df.info())
print(df.describe())
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

plt.figure(figsize=(6, 4))
plt.hist(df["final_score"], bins=6, edgecolor="black")
plt.title("Final Score Distribution")
plt.xlabel("final_score")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("final_score_hist.png")
plt.close()

clean_df = df.drop_duplicates().copy()

for col in clean_df.select_dtypes(include="number").columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].median())

for col in clean_df.select_dtypes(include=["object", "string"]).columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].mode()[0])

clean_df = pd.get_dummies(clean_df, drop_first=True)

print("After cleaning shape:", clean_df.shape)
print("Remaining missing values:\n", clean_df.isnull().sum())

clean_df.to_csv("data_cleaned.csv", index=False)