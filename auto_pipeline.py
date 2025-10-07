import os
from datetime import datetime
from auto_fetch import fetch_research_data
from clean_data import clean_data
from consolidate_data import consolidate_reports
from convert_pdf import convert_to_pdf
from summarize_report import summarize_report
from memory_manager import load_memory, remember, recall_recent

LOG_FILE = "automation_log.txt"

def log_event(message):
    """Save events with timestamp"""
    with open(LOG_FILE, "a") as log:
        log.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")
    print(message)

def main():
    print("\n[🚀] Starting Full Autonomous Research Pipeline\n")

    # 🧠 Step 1: Load Memory
    memory = load_memory()
    past_topics = [item["topic"].lower() for item in memory["history"]]

    # 🔹 Step 2: User Input
    topics = [t.strip() for t in input("Enter research topics separated by commas: ").split(",")]

    # 🧠 Step 3: Skip already researched topics
    new_topics = [t for t in topics if t.lower() not in past_topics]
    if not new_topics:
        print("\n✅ All topics already researched previously!")
        print("📚 Recent memory recalls:")
        for item in recall_recent():
            print(f" - {item['topic']}: {item['summary'][:120]}...")
        log_event("Skipped duplicate topics. No new research initiated.")
        return
    else:
        print(f"\n🧠 Found {len(new_topics)} new topics to research. Skipping duplicates if any.\n")

    # 🔹 Step 4: Fetch Research Data
    all_reports = []
    for topic in new_topics:
        log_event(f"Fetching research data for topic: {topic}")
        try:
            result = fetch_research_data(topic)
            all_reports.append(result)
            log_event(f"✅ Data fetched successfully for {topic}")
        except Exception as e:
            log_event(f"❌ Error fetching data for {topic}: {e}")

    # 🔹 Step 5: Clean Data
    log_event("Cleaning fetched data...")
    cleaned_data = clean_data(all_reports)
    log_event("✅ Data cleaning completed.")

    # 🔹 Step 6: Consolidate Data
    log_event("Consolidating research summaries...")
    consolidated_report_path = consolidate_reports(cleaned_data)
    log_event(f"✅ Consolidation done. Report saved at {consolidated_report_path}")

    # 🔹 Step 7: Convert to PDF
    log_event("Converting consolidated report to PDF...")
    pdf_path = convert_to_pdf(consolidated_report_path)
    log_event(f"✅ PDF generated: {pdf_path}")

    # 🔹 Step 8: Generate AI Summary
    log_event("Generating AI summary using OpenAI API...")
    ai_summary = summarize_report(consolidated_report_path)
    log_event("✅ AI summary generated successfully.")

    # 🔹 Step 9: Save to Memory
    for topic in new_topics:
        remember(topic, f"Research completed successfully for {topic}. Summary: {ai_summary[:200]}...")
    log_event("🧠 Updated memory with new research results.")

    # 🔹 Step 10: Final Output
    print("\n🎯 Research Pipeline Completed Successfully!")
    print(f"📄 Consolidated Report: {consolidated_report_path}")
    print(f"📘 PDF Report: {pdf_path}")
    print("\n🧠 Summary:\n")
    print(ai_summary)
    log_event("🚀 Full automation pipeline execution completed.\n")

if __name__ == "__main__":
    main()

