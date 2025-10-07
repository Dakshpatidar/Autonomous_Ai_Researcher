import os
import pandas as pd
import re
from datetime import datetime

PROCESSED_FOLDER = "processed_data"
RAW_FOLDER = "research_data"
LOG_FILE = "automation_log.txt"

os.makedirs(PROCESSED_FOLDER, exist_ok=True)


def log_event(message):
    """Write log messages with timestamp."""
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_FILE, "a") as log:
        log.write(f"{timestamp} {message}\n")
    print(message)


def clean_text(text):
    """Remove unwanted characters and normalize spaces."""
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', str(text))
    text = re.sub(r'[^a-zA-Z0-9,.!? ]', '', text)
    return text.strip()


def clean_data():
    """Clean all fetched text files and save as structured CSV."""
    data = []

    for filename in os.listdir(RAW_FOLDER):
        if filename.endswith(".txt"):
            topic = filename.replace(".txt", "").replace("_", " ")
            with open(os.path.join(RAW_FOLDER, filename), "r") as file:
                content = file.read()
                cleaned = clean_text(content)
                data.append({"topic": topic, "cleaned_summary": cleaned})

    if not data:
        log_event("⚠️ No raw data files found to clean.")
        return None

    df = pd.DataFrame(data)
    output_path = os.path.join(PROCESSED_FOLDER, "structured_data.csv")
    df.to_csv(output_path, index=False)
    log_event("✅ Cleaned data saved to structured_data.csv")

    return output_path

