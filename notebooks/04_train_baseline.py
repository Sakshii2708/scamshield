import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

# 1. Load the combined dataset
df = pd.read_csv("data/dataset.csv", encoding="utf-8")

# 2. Split into train (80%) and test (20%)
# Stratify on source + label so each group is split in the same proportion
strata = df["source"] + "_" + df["label"]
train_df, test_df = train_test_split(
    df, test_size=0.2, random_state=42, stratify=strata
)

# 3. Convert text to numbers with TF-IDF
# Character n-grams (2 to 5) work better for Hindi and Marathi,
# because the default word splitting breaks Devanagari words
vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), min_df=2)
X_train = vectorizer.fit_transform(train_df["text"])
X_test = vectorizer.transform(test_df["text"])

# 4. Train the model
# class_weight="balanced" gives more importance to the rarer spam class
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train, train_df["label"])

# 5. Predict on the test set
pred = model.predict(X_test)

print("Train rows:", len(train_df), "| Test rows:", len(test_df))
print()
print("Overall accuracy:", round(accuracy_score(test_df["label"], pred), 3))
print()
print("=== OVERALL REPORT ===")
print(classification_report(test_df["label"], pred))

# 6. Evaluate only on my own examples (Hindi, Marathi, Hinglish and English)
mask = (test_df["source"] == "own").values
print("=== OWN EXAMPLES ONLY ===")
print("Own examples in test set:", mask.sum())
print(classification_report(test_df["label"][mask], pred[mask], zero_division=0))

# 7. Show the wrong predictions on my own examples
own_test = test_df[mask].copy()
own_test["predicted"] = pred[mask]
wrong = own_test[own_test["label"] != own_test["predicted"]]

print("=== WRONG PREDICTIONS ON OWN EXAMPLES ===")
for _, row in wrong.iterrows():
    print("Actual:", row["label"], "| Predicted:", row["predicted"], "| Language:", row["language"])
    print("Text:", row["text"])
    print()