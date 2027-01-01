import pandas as pd

df = pd.read_csv("data.csv")

clean_df = df.drop_duplicates().copy()

for col in clean_df.select_dtypes(include="number").columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].median())

for col in clean_df.select_dtypes(include=["object", "string"]).columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].mode()[0])

clean_df = pd.get_dummies(clean_df, drop_first=True)

print("Before cleaning rows:", len(df))
print("After cleaning rows:", len(clean_df))
print(clean_df.dtypes)