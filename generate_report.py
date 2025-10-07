import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to ask AI for analysis
def ask_ai(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Folder containing research files
research_folder = "."

# Gather all .txt files from previous research
research_files = [f for f in os.listdir(research_folder) if f.endswith(".txt")]

# Read contents
all_data = ""
for file in research_files:
    with open(file, "r") as f:
        content = f.read()
        all_data += f"\n\n--- {file} ---\n\n{content}"

print(f"Found {len(research_files)} research files. Generating consolidated report...")

# Ask AI to generate a research report
report_prompt = f"Using the following research data, create a structured research report with insights, patterns, and key takeaways:\n{all_data}"

final_report = ask_ai(report_prompt)

# Save the report
with open("Research_Report.txt", "w") as f:
    f.write(final_report)

print("Research report generated and saved as Research_Report.txt")

