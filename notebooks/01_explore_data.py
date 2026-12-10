import pandas as pd

df = pd.read_csv("data/SMSSpamCollection", sep="\t", names=["label", "text"])

print("Rows and columns:", df.shape)
print()
print(df["label"].value_counts())
print()
print("3 example spam messages:")
for msg in df[df["label"] == "spam"]["text"].head(3):
    print("-", msg)