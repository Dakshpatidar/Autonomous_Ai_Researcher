import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import time

LOG_FILE = "automation_log.txt"
DATA_FOLDER = "research_data"
OUTPUT_FILE = "topic_analysis.csv"

# ===== Log Function =====
def log(message):
    timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
    print(f"{timestamp} {message}")
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} {message}\n")

# ===== Load Research Data =====
def load_data():
    log("📂 Loading research data for analysis...")
    data = []
    for file in os.listdir(DATA_FOLDER):
        if file.endswith(".txt"):
            topic = file.replace("_", " ").replace(".txt", "")
            with open(os.path.join(DATA_FOLDER, file), "r", encoding="utf-8") as f:
                content = f.read()
                data.append({"topic": topic, "content": content})
    return pd.DataFrame(data)

# ===== Compute TF-IDF Features =====
def compute_tfidf(df):
    log("🧠 Computing TF-IDF features...")
    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(df["content"])
    similarity_matrix = cosine_similarity(X)
    return X, similarity_matrix

# ===== Score Topics Based on Similarity =====
def score_topics(df, similarity_matrix):
    log("📊 Scoring topics based on research relevance...")
    scores = similarity_matrix.mean(axis=1)
    df["research_score"] = np.round(scores * 100, 2)
    df = df.sort_values(by="research_score", ascending=False)
    df.to_csv(OUTPUT_FILE, index=False)
    log(f"✅ Topic analysis saved as {OUTPUT_FILE}")
    return df

# ===== Main Runner =====
if __name__ == "__main__":
    log("🚀 Starting Research Analyzer (Day 16)")
    df = load_data()
    if df.empty:
        log("❌ No data found in research_data/. Please run Day 15 pipeline first.")
    else:
        X, sim = compute_tfidf(df)
        result_df = score_topics(df, sim)
        log("🎯 Research Analyzer completed successfully!")
        print(result_df)

