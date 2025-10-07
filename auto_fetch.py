import os
import time
import requests
import re
from datetime import datetime

RAW_FOLDER = "research_data"
os.makedirs(RAW_FOLDER, exist_ok=True)

LOG_FILE = "automation_log.txt"

def log_event(message):
    """Write log messages with timestamp."""
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_FILE, "a") as log:
        log.write(f"{timestamp} {message}\n")
    print(message)

def clean_text(text):
    """Clean fetched text content."""
    if not text:
        return ""
    text = re.sub(r'\s+', ' ', str(text))
    text = re.sub(r'[^a-zA-Z0-9,.!? ]', '', text)
    return text.strip()

def fetch_research_data(topic, retries=3):
    """
    Fetch summary for a topic using DuckDuckGo API.
    Saves raw data in 'research_data' folder.
    """
    url = f"https://api.duckduckgo.com/?q={topic}&format=json"
    filename = os.path.join(RAW_FOLDER, f"{topic.replace(' ', '_')}.txt")

    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                summary = data.get("Abstract", "")
                if summary:
                    cleaned = clean_text(summary)
                    with open(filename, "w") as f:
                        f.write(cleaned)
                    log_event(f"✅ Saved summary for {topic}")
                    return {"topic": topic, "summary": cleaned}
                else:
                    log_event(f"⚠️ No summary found for {topic}")
                    return {"topic": topic, "summary": ""}
            else:
                log_event(f"❌ Attempt {attempt} failed for {topic} ({response.status_code})")
        except Exception as e:
            log_event(f"❌ Attempt {attempt} exception for {topic}: {e}")
        time.sleep(2)

    log_event(f"❌ Failed to fetch data for {topic} after {retries} attempts.")
    return {"topic": topic, "summary": ""}

