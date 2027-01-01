import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

plt.figure(figsize=(6, 4))
plt.hist(df["final_score"], bins=6, edgecolor="black")
plt.title("Final Score Distribution")
plt.xlabel("final_score")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("final_score_hist.png")
plt.close()