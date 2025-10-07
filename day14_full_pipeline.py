import os
import subprocess

steps = [
    "auto_fetch.py",
    "clean_data.py",
    "consolidate_data.py",
    "convert_pdf.py",
    "summarize_report.py"
]

for step in steps:
    print(f"➡️ Running {step}")
    subprocess.run(["python", step], check=True)
    print(f"✅ Completed {step}")

