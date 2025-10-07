import os
import subprocess

# List of topics to fetch automatically
topics = [
    "Artificial Intelligence",
    "Machine Learning",
    "Natural Language Processing",
    "Computer Vision",
    "Data Science"
]

def run_command(cmd):
    """Run a terminal command and print output"""
    process = subprocess.Popen(cmd, shell=True)
    process.communicate()

def main():
    print("🚀 Starting full automation...")

    # Step 1: Fetch research data
    print("\n📥 Fetching research data...")
    for topic in topics:
        print(f"Fetching: {topic}")
        run_command(f'python auto_fetch.py "{topic}"')

    # Step 2: Generate consolidated report
    print("\n📝 Generating consolidated report...")
    run_command("python generate_report.py")

    # Step 3: Convert report to PDF
    print("\n📄 Converting report to PDF...")
    run_command("python convert_pdf.py")

    # Step 4: Generate AI summary
    print("\n🤖 Generating AI summary...")
    run_command("python summarize_report.py")

    print("\n✅ All steps completed! Check your project folder for output files.")

if __name__ == "__main__":
    main()

