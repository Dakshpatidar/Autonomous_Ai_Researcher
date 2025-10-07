import os
from openai import OpenAI
from duckduckgo_search import ddg
from dotenv import load_dotenv
import time
import matplotlib.pyplot as plt
from collections import Counter
from html import escape
from datetime import datetime
import subprocess  # for PDF conversion

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def search_web(query, max_results=3):
    results = ddg(query, max_results=max_results)
    if results:
        return [f"{res['title']}: {res['href']}" for res in results]
    return ["No results found."]

# Update consolidated report with categories, visualizations, HTML export, and timestamped snapshot
def update_consolidated_report(folder="."):
    research_files = [f for f in os.listdir(folder) if f.endswith(".txt") and not f.startswith("Report_Snapshot")]
    categorized_data = {}

    for file in research_files:
        with open(file, "r") as f:
            content = f.read()
        # Categorize topics
        category_prompt = f"Categorize this research topic into a high-level category (Climate, Technology, Health, etc.):\n{content}\nRespond with a single word category."
        category = ask_ai(category_prompt).strip()
        if category not in categorized_data:
            categorized_data[category] = []
        categorized_data[category].append((file, content))

    # Visualizations
    category_counts = {cat: len(items) for cat, items in categorized_data.items()}
    if category_counts:
        plt.figure(figsize=(8, 6))
        plt.bar(category_counts.keys(), category_counts.values(), color='skyblue')
        plt.title("Number of Topics per Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Topics")
        plt.tight_layout()
        plt.savefig("category_bar_chart.png")
        plt.close()

        plt.figure(figsize=(8, 6))
        plt.pie(category_counts.values(), labels=category_counts.keys(), autopct='%1.1f%%', startangle=140)
        plt.title("Topic Distribution by Category")
        plt.tight_layout()
        plt.savefig("category_pie_chart.png")
        plt.close()

    # Build HTML report
    html_content = "<html><head><title>Research Report</title></head><body>"
    html_content += "<h1>Autonomous AI Research Report</h1>"
    html_content += "<h2>Visualizations</h2>"
    html_content += '<img src="category_bar_chart.png" alt="Bar Chart"><br>'
    html_content += '<img src="category_pie_chart.png" alt="Pie Chart"><br>'

    for cat, items in categorized_data.items():
        html_content += f"<h2>{escape(cat)}</h2>"
        for filename, content in items:
            html_content += f"<h3>{escape(filename)}</h3>"
            lines = content.split("\n")
            for line in lines:
                if line.startswith("http"):
                    html_content += f'<a href="{escape(line)}">{escape(line)}</a><br>'
                else:
                    html_content += f"{escape(line)}<br>"
            html_content += "<br>"
    html_content += "</body></html>"

    # Save main HTML report
    with open("Research_Report.html", "w") as f:
        f.write(html_content)

    # Timestamped snapshot folder
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    snapshot_folder = f"Report_Snapshot_{timestamp}"
    os.makedirs(snapshot_folder, exist_ok=True)

    # Save snapshot HTML
    snapshot_html_path = os.path.join(snapshot_folder, "Research_Report.html")
    with open(snapshot_html_path, "w") as f:
        f.write(html_content)

    # Optional PDF conversion
    pdf_path = os.path.join(snapshot_folder, "Research_Report.pdf")
    try:
        subprocess.run(["wkhtmltopdf", snapshot_html_path, pdf_path], check=True)
        print(f"PDF snapshot saved as {pdf_path}")
    except Exception as e:
        print(f"PDF snapshot not created: {e}")

    print(f"HTML snapshot saved in folder: {snapshot_folder}")

# Get priority score
def get_topic_priority(topic):
    prompt = f"On a scale of 1 to 10, how important or impactful is the research topic '{topic}'? Only respond with a number."
    score_text = ask_ai(prompt).strip()
    try:
        score = int(score_text)
        return max(1, min(score, 10))
    except:
        return 5

# Detect research gaps
def detect_research_gaps(existing_topics, all_files_content):
    prompt = (
        "Based on the following research data, identify gaps, under-researched areas, or missing topics. "
        "Propose 1-3 new research topics that should be explored next. "
        "Existing topics: " + ", ".join(existing_topics) + "\n\n" + all_files_content
    )
    gaps_text = ask_ai(prompt)
    new_topics = [t.strip() for t in gaps_text.split('\n') if t.strip()]
    return new_topics

# Autonomous research loop with snapshot
def autonomous_loop(initial_topics):
    print("Autonomous AI started. Press Ctrl+C to stop manually if needed.")
    processed_topics = set()
    report_counter = 0

    while True:
        unprocessed_topics = [t for t in initial_topics if t not in processed_topics]
        if not unprocessed_topics:
            unprocessed_topics = initial_topics

        topic_priorities = {t: get_topic_priority(t) for t in unprocessed_topics}
        topic = max(topic_priorities, key=topic_priorities.get)
        processed_topics.add(topic)

        print(f"\nResearching topic: {topic} (Priority: {topic_priorities[topic]})")

        # AI suggestions
        ai_prompt = f"Suggest 2-3 subtopics or next steps for research on: {topic}"
        suggestions = ask_ai(ai_prompt)
        print("\nAI Suggestions:\n", suggestions)

        # Web search
        print("\n[Searching the web…]")
        search_results = search_web(topic)
        for idx, result in enumerate(search_results, 1):
            print(f"{idx}. {result}")

        # AI summary
        summary_prompt = f"Summarize the following research results for '{topic}':\n{suggestions}\n{chr(10).join(search_results)}"
        summary = ask_ai(summary_prompt)
        print("\nSummary:\n", summary)

        # Save individual topic file
        filename = topic.replace(" ", "_") + ".txt"
        with open(filename, "w") as f:
            f.write("AI Suggestions:\n" + suggestions + "\n\n")
            f.write("Web Search Results:\n" + "\n".join(search_results) + "\n\n")
            f.write("AI Summary:\n" + summary)
        print(f"\nResults saved to {filename}")

        # Update report with snapshot every 5 topics
        report_counter += 1
        if report_counter % 5 == 0:
            update_consolidated_report()

        # Detect research gaps and propose new topics
        research_files = [f for f in os.listdir(".") if f.endswith(".txt") and not f.startswith("Report_Snapshot")]
        all_files_content = ""
        for file in research_files:
            with open(file, "r") as f:
                all_files_content += f.read() + "\n"
        new_topics = detect_research_gaps(initial_topics, all_files_content)
        for t in new_topics:
            if t not in initial_topics:
                initial_topics.append(t)
                print(f"New topic added based on research gaps: {t}")

        time.sleep(2)

# Starting topics
initial_topics = [
    "Climate change",
    "Artificial Intelligence",
    "Renewable energy"
]

if __name__ == "__main__":
    autonomous_loop(initial_topics)

