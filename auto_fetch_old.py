import os
import requests
import time

# Folder to save fetched research data
RESEARCH_FOLDER = "research_data"
os.makedirs(RESEARCH_FOLDER, exist_ok=True)

# Log file
LOG_FILE = "automation_log.txt"

def log(message):
    timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
    full_message = f"{timestamp} {message}"
    print(full_message)
    with open(LOG_FILE, "a") as f:
        f.write(full_message + "\n")

def fetch_summary(topic):
    """Fetch summary of a topic from Wikipedia REST API."""
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic.replace(' ', '_')}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/100.0.4896.127 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return data.get("extract", "")
        else:
            log(f"❌ Failed to fetch summary for {topic}. Status code: {response.status_code}")
            return None
    except Exception as e:
        log(f"❌ Error fetching {topic}: {e}")
        return None

def save_summary(topic, summary):
    filename = os.path.join(RESEARCH_FOLDER, f"{topic.replace(' ', '_')}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(summary)
    log(f"✅ Saved: {topic}")

def main():
    log("🚀 Starting automatic research data gathering")
    topics_input = input("Enter research topics separated by commas: ")
    topics = [t.strip() for t in topics_input.split(",") if t.strip()]
    
    if not topics:
        log("❌ No topics provided. Exiting.")
        return

    for topic in topics:
        log(f"➡️ Fetching: {topic}")
        summary = fetch_summary(topic)
        if summary:
            save_summary(topic, summary)
        else:
            log(f"❌ No summary fetched for: {topic}")
    
    log("✅ All topics processed! Check the folder 'research_data/' and 'automation_log.txt'.")

if __name__ == "__main__":
    main()

