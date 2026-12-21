import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC

# 1. Load the combined dataset as plain numpy arrays
df = pd.read_csv("data/dataset.csv", encoding="utf-8")



# Add the template-generated rows to the training data only

import os
if os.path.exists("data/synthetic.csv"):
    synthetic = pd.read_csv("data/synthetic.csv", encoding="utf-8")
    df = pd.concat([df, synthetic], ignore_index=True)
    print("Training rows:", len(df), "(including synthetic rows)")
texts = df["text"].to_numpy(dtype=object)
y = df["label"].to_numpy(dtype=object)

# 2. Build the final pipeline: TF-IDF features + calibrated Linear SVM
# Calibration lets the SVM output probabilities, which we need for a 0-100 risk score
vectorizer = TfidfVectorizer(
    analyzer="char_wb", ngram_range=(2, 5), min_df=2, max_features=50000
)
svm = LinearSVC(class_weight="balanced")
classifier = CalibratedClassifierCV(svm, cv=5)
model = make_pipeline(vectorizer, classifier)

# 3. Train on all available data
# (the cross-validation in step 05 already gave us the performance estimate)
model.fit(texts, y)

# 4. Save the trained model to disk
joblib.dump(model, "models/scam_model.joblib")
print("Model saved to models/scam_model.joblib")
print()

# 5. Quick sanity check on a few new messages
samples = [
    "Sir, aapka SBI account block ho jayega. Abhi apna OTP bhejiye warna jurmana lagega.",
    "आपका पार्सल कस्टम में रुका है। 300 रुपये तुरंत जमा करें।",
    "तुमचे बँक खाते आज बंद होणार आहे. आत्ताच OTP सांगा.",
    "Your order has been delivered. Thank you for shopping with us.",
    "Bank kabhi bhi aapse OTP nahi maangta. Ise kisi ke saath share na karein.",
    "उद्या दुपारी ३ वाजता कॉलेजमध्ये प्रोजेक्ट मीटिंग आहे.",
]

spam_index = list(model.classes_).index("spam")
probabilities = model.predict_proba(samples)[:, spam_index]

for text, p in zip(samples, probabilities):
    print(f"Scam risk: {round(p * 100):3d}%  |  {text}")