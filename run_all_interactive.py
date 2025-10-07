import os
import subprocess
from datetime import datetime

LOG_FILE = "automation_log.txt"

def log(message):
    """Write log message with timestamp"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"[{timestamp}] {message}\n")
    print(message)

def run_command(cmd, step_name):
    """Run a terminal command and log output"""
    try:
        log(f"➡️ Starting: {step_name}")
        process = subprocess.Popen(cmd, shell=True)
        process.communicate()
        if process.returncode == 0:
            log(f"✅ Completed: {step_name}")
        else:
            log(f"❌ Failed: {step_name} (Return code {process.returncode})")
    except Exception as e:
        log(f"❌ Exception in {step_name}: {str(e)}")

def main():
    log("🚀 Interactive Full Automation Started")

    # Ask user for topics
    user_input = input("Enter research topics separated by commas: ")
    topics = [t.strip() for t in user_input.split(",") if t.strip()]

    if not topics:
        log("❌ No topics entered. Exiting.")
        return

    # Step 1: Fetch data
    for topic in topics:
        run_command(f'python auto_fetch.py "{topic}"', f"Fetching: {topic}")

    # Step 2: Generate report
    run_command("python generate_report.py", "Generating consolidated report")

    # Step 3: Convert to PDF
    run_command("python convert_pdf.py", "Converting report to PDF")

    # Step 4: Generate summary
    run_command("python summarize_report.py", "Generating AI summary")

    log("✅ All steps completed!")

if __name__ == "__main__":
    main()

