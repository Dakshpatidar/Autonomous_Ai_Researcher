# day14_full_pipeline.py

import os
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
from datetime import datetime

# ---------- LOGGING FUNCTION ----------
def log(message):
    with open("automation_log.txt", "a") as f:
        f.write(f"[{datetime.now()}] {message}\n")
    print(message)

# ---------- CLEANING FUNCTION ----------
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text

# ---------- MAIN PIPELINE ----------
def run_pipeline():
    log("🚀 Day 14: ML Integration Pipeline Started")

    # 1️⃣ Load structured data
    if not os.path.exists("structured_data.csv"):
        log("❌ structured_data.csv not found. Please run data fetch and clean steps first.")
        return
    df = pd.read_csv("structured_data.csv")
    log(f"✅ Loaded structured data with {len(df)} rows")

    # 2️⃣ Clean abstracts
    df['abstract_clean'] = df['abstract'].apply(clean_text)
    log("✅ Cleaned abstracts")

    # 3️⃣ Prepare data for ML
    X = df['abstract_clean']
    y = df['topic']

    # 4️⃣ Vectorize text
    vectorizer = TfidfVectorizer(max_features=5000)
    X_vect = vectorizer.fit_transform(X)
    log("✅ TF-IDF vectorization completed")

    # 5️⃣ Split data
    X_train, X_test, y_train, y_test = train_test_split(X_vect, y, test_size=0.2, random_state=42)

    # 6️⃣ Train model
    model = MultinomialNB()
    model.fit(X_train, y_train)
    log("✅ ML model trained")

    # 7️⃣ Evaluate model
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    log(f"🎯 Accuracy: {acc:.2f}")
    log("📊 Classification Report:\n" + report)

    # 8️⃣ Save model & vectorizer
    joblib.dump(model, "ml_model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")
    log("💾 Model and vectorizer saved")

    # 9️⃣ Make predictions on full dataset
    full_pred = model.predict(X_vect)
    df['predicted_topic'] = full_pred
    df.to_csv("predicted_data.csv", index=False)
    log("✅ Predictions saved to predicted_data.csv")

    log("🚀 Day 14 pipeline completed successfully")

# ---------- RUN ----------
if __name__ == "__main__":
    run_pipeline()

