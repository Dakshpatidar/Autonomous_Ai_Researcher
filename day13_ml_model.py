# day13_ml_model.py

import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score

# 1. Load data
df = pd.read_csv("structured_data.csv")

# 2. Clean text
def clean_text(text):
    if not isinstance(text, str):  # handle NaN
        text = ""
    text = re.sub(r'\s+', ' ', text)  # remove extra spaces/newlines
    text = text.strip()
    return text

df['abstract_clean'] = df['abstract'].apply(clean_text)

# 3. Prepare features and labels
X = df['abstract_clean']
y = df['topic']

# 4. Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Vectorize text
vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 6. Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# 7. Predict and evaluate
y_pred = model.predict(X_test_vec)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 8. Test single example (optional)
sample_text = "Deep learning techniques for natural language understanding."
sample_vec = vectorizer.transform([sample_text])
predicted_topic = model.predict(sample_vec)[0]
print("\nSample prediction:", predicted_topic)

