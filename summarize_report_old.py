import os
from openai import OpenAI

# Create a client using your existing API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

input_file = "Research_Report.html"
summary_file = "Research_Summary.txt"

def generate_summary():
    # Read report content
    with open(input_file, "r", encoding="utf-8") as f:
        report_content = f.read()

    print("🤖 Generating AI summary...")

    # Call the new Chat API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": f"Summarize the following research report into concise bullet points, focusing on main findings:\n{report_content[:12000]}"
            }
        ],
        temperature=0.5,
        max_tokens=600
    )

    summary = response.choices[0].message.content.strip()

    # Save the summary
    with open(summary_file, "w", encoding="utf-8") as f:
        f.write(summary)

    print(f"✅ Summary saved as {summary_file}")

if __name__ == "__main__":
    generate_summary()

