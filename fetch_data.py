import requests
import urllib.parse
import os

def fetch_wikipedia_summary(topic):
    """
    Fetches a clean summary of a research topic from Wikipedia API
    and saves it to research_data/<topic>.txt
    """
    encoded_topic = urllib.parse.quote(topic.strip())
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_topic}"

    headers = {
        "User-Agent": "AutonomousAIResearchAssistant/1.0 (https://github.com/dakshpatidar; contact@example.com)"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            summary = data.get("extract", "⚠️ No summary found.")
            print(f"\n🧠 Summary for: {topic}\n")
            print(summary)

            # Save summary
            save_summary(topic, summary)
            return summary

        elif response.status_code == 404:
            print(f"❌ Topic '{topic}' not found on Wikipedia.")
        else:
            print(f"❌ Failed to fetch summary. Status code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Network error: {e}")

    return None


def save_summary(topic, summary):
    """Saves the fetched summary into research_data folder"""
    os.makedirs("research_data", exist_ok=True)
    safe_name = "_".join(topic.lower().split())
    filepath = os.path.join("research_data", f"{safe_name}.txt")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"Topic: {topic}\n\n{summary}")

    print(f"\n✅ Summary saved to: {filepath}\n")


if __name__ == "__main__":
    print("=== 🌐 Research Data Fetcher ===")
    topic = input("🔍 Enter a research topic: ").strip()

    if topic:
        fetch_wikipedia_summary(topic)
    else:
        print("⚠️ Please enter a valid topic.")

