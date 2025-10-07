# run_all_interactive.py (Updated with Day 14 ML step)

import os
from generate_report import generate_consolidated_report
from convert_pdf import html_to_pdf
from summarize_report import generate_summary
from multi_fetch import fetch_papers  # Assuming this fetches multiple papers
from clean_data import clean_structured_data  # Cleans structured_data.csv
from day14_full_pipeline import run_pipeline as run_ml_pipeline  # Day 14 ML pipeline
import asyncio

def log(message):
    print(message)
    with open("automation_log.txt", "a") as f:
        f.write(message + "\n")

def main():
    log("🚀 Interactive Full Automation Started")

    # ---------- Step 1: Fetch Research Data ----------
    topics_input = input("Enter research topics separated by commas: ")
    topics = [t.strip() for t in topics_input.split(",") if t.strip()]
    for topic in topics:
        log(f"➡️ Starting: Fetching: {topic}")
        fetch_papers([topic])
        log(f"✅ Completed: Fetching: {topic}")

    # ---------- Step 2: Generate Consolidated Report ----------
    log("➡️ Starting: Generating consolidated report")
    generate_consolidated_report()
    log("✅ Completed: Generating consolidated report")

    # ---------- Step 3: Convert Report to PDF ----------
    log("➡️ Starting: Converting report to PDF")
    asyncio.run(html_to_pdf("Research_Report.html", "Research_Report.pdf"))
    log("✅ PDF successfully saved as Research_Report.pdf")
    log("✅ Completed: Converting report to PDF")

    # ---------- Step 4: Generate AI Summary ----------
    log("➡️ Starting: Generating AI summary")
    generate_summary()
    log("✅ Completed: Generating AI summary")

    # ---------- Step 5: Clean Structured Data ----------
    log("➡️ Starting: Cleaning structured data")
    clean_structured_data()
    log("✅ Completed: Cleaning structured data")

    # ---------- Step 6: Day 14 ML Pipeline ----------
    log("➡️ Starting: ML model training and prediction (Day 14)")
    run_ml_pipeline()
    log("✅ Completed: ML model training and prediction")

    log("✅ All steps completed! Check 'automation_log.txt' for details.")

if __name__ == "__main__":
    main()

