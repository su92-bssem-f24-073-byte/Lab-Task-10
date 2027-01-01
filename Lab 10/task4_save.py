import pandas as pd

df = pd.read_csv("data.csv")

clean_df = df.drop_duplicates().copy()

for col in clean_df.select_dtypes(include="number").columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].median())

clean_df.to_csv("data_cleaned.csv", index=False)
print("Saved data_cleaned.csv with shape:", clean_df.shape)