import os
import pandas as pd
from datetime import datetime

PROCESSED_FOLDER = "processed_data"
REPORT_FILE = "Research_Report.txt"
LOG_FILE = "automation_log.txt"

os.makedirs(PROCESSED_FOLDER, exist_ok=True)


def log_event(message):
    """Write log messages with timestamp."""
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_FILE, "a") as log:
        log.write(f"{timestamp} {message}\n")
    print(message)


def consolidate_reports(cleaned_csv_path="processed_data/structured_data.csv"):
    """Combine all cleaned summaries into one Research_Report.txt"""
    if not os.path.exists(cleaned_csv_path):
        log_event("⚠️ Cleaned CSV file not found, cannot consolidate.")
        return None

    try:
        df = pd.read_csv(cleaned_csv_path)
    except Exception as e:
        log_event(f"❌ Error reading cleaned CSV: {e}")
        return None

    if df.empty:
        log_event("⚠️ No data available to consolidate.")
        return None

    # Create report content
    report_lines = []
    for _, row in df.iterrows():
        topic = row["topic"]
        summary = row["cleaned_summary"]
        report_lines.append(f"### {topic} ###\n{summary}\n\n")

    report_content = "\n".join(report_lines)
    report_path = os.path.join(PROCESSED_FOLDER, REPORT_FILE)

    # Save the text report
    with open(report_path, "w") as f:
        f.write(report_content)

    log_event(f"✅ Consolidated report saved as {report_path}")

    return report_path

