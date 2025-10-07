import os
import re
import pandas as pd

RESEARCH_FOLDER = "research_data"
OUTPUT_FILE = "structured_data.csv"

def clean_text(text):
    if not isinstance(text, str):
        text = ""
    text = re.sub(r'\s+', ' ', text)  # remove multiple spaces/newlines
    return text.strip()

data = []

for file in os.listdir(RESEARCH_FOLDER):
    if file.endswith(".txt"):
        topic = file.replace(".txt", "").replace("_", " ")
        with open(os.path.join(RESEARCH_FOLDER, file), "r", encoding="utf-8") as f:
            content = f.read()
        cleaned = clean_text(content)
        data.append({"topic": topic, "abstract": cleaned})

df = pd.DataFrame(data)
df.to_csv(OUTPUT_FILE, index=False)
print(f"✅ Cleaned data saved to {OUTPUT_FILE}")

