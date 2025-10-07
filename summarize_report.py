import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

with open("Research_Report.txt") as f:
    report = f.read()

response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": f"Summarize this report:\n{report}"}]
)

summary = response['choices'][0]['message']['content']

with open("Research_Summary.txt","w") as f:
    f.write(summary)

print("✅ Summary saved as Research_Summary.txt")

