import pandas as pd

df = pd.read_csv("data/my_examples.csv", encoding="utf-8")

print("Rows and columns:", df.shape)
print()
print(df["label"].value_counts())
print()
print(df["language"].value_counts())