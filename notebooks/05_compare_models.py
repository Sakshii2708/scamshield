import time
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_recall_fscore_support

# 1. Load the combined dataset
df = pd.read_csv("data/dataset.csv", encoding="utf-8")
# Convert to plain numpy arrays so scikit-learn can index them safely
texts = df["text"].to_numpy(dtype=object)
y = df["label"].to_numpy(dtype=object)

# 2. 5-fold cross-validation, stratified by source + label
strata = df["source"] + "_" + df["label"]
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
splits = list(skf.split(texts, strata))

# 3. Models to compare (each one gets its own TF-IDF vectorizer inside a pipeline)
def make_vectorizer():
    return TfidfVectorizer(
        analyzer="char_wb", ngram_range=(2, 5), min_df=2, max_features=50000
    )

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "Naive Bayes": MultinomialNB(),
    "Linear SVM": LinearSVC(class_weight="balanced"),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1
    ),
}

# 4. Masks to score subsets of the data separately
own_mask = (df["source"] == "own").to_numpy()        # all rows I wrote or collected
local_mask = (df["language"] != "English").to_numpy()  # Hindi, Marathi and Hinglish only

def spam_scores(y_true, y_pred):
    # Precision, recall and F1 for the spam class only
    p, r, f, _ = precision_recall_fscore_support(
               y_true, y_pred, labels=["spam"], average=None, zero_division=0
    )
    return round(p[0], 3), round(r[0], 3), round(f[0], 3)


# 5. Run cross-validation for every model
rows = []
for name, clf in models.items():
    start = time.time()
    pipe = make_pipeline(make_vectorizer(), clf)
    pred = cross_val_predict(pipe, texts, y, cv=splits)

    all_f1 = spam_scores(y, pred)[2]
    own_p, own_r, own_f1 = spam_scores(y[own_mask], pred[own_mask])
    local_f1 = spam_scores(y[local_mask], pred[local_mask])[2]

    rows.append({
        "Model": name,
        "All spam F1": all_f1,
        "Own precision": own_p,
        "Own recall": own_r,
        "Own F1": own_f1,
        "Local-language F1": local_f1,
        "Seconds": round(time.time() - start),
    })
    print("Finished:", name)

# 6. Print the comparison table
# 6. Print and save the comparison table
results = pd.DataFrame(rows)
print()
print(results.to_string(index=False))
results.to_csv("results/model_comparison.csv", index=False)