import pandas as pd

# 1. Public English dataset
sms = pd.read_csv("data/SMSSpamCollection", sep="\t", names=["label", "text"])
sms["language"] = "English"
sms["source"] = "uci_sms"

# 2. Tumhare apne examples
mine = pd.read_csv("data/my_examples.csv", encoding="utf-8")
mine["source"] = "own"

# 3. Dono ko jodo
df = pd.concat([sms, mine], ignore_index=True)

# 4. Safai
df = df.dropna(subset=["text", "label"])
df["label"] = df["label"].str.strip().str.lower()
df["text"] = df["text"].astype(str).str.strip()
df = df[df["label"].isin(["spam", "ham"])]
df = df[df["text"] != ""]
df = df.drop_duplicates(subset="text")

# 5. Save karo
df = df[["text", "label", "language", "source"]]
df.to_csv("data/dataset.csv", index=False, encoding="utf-8")

# 6. Summary dikhao
print("Total rows:", len(df))
print()
print(df.groupby(["source", "label"]).size())
print()
print(df["language"].value_counts())