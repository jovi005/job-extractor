import json
import csv
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

with open("job.txt", encoding="utf-8") as f:
    job_text = f.read()

prompt = f"""
Extract these fields from the job ad below. Reply with JSON only.
Fields: company, role, location, work_type, skills (list), paid (true/false),
pay, deadline (YYYY-MM-DD or null).

Job ad:
{job_text}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={"response_mime_type": "application/json"},
)

job = json.loads(response.text)
print(json.dumps(job, indent=2))
print("Company:", job["company"])

CSV_FILE = "jobs.csv"
fields = ["company", "role", "location", "work_type", "paid", "pay", "deadline", "skills"]

file_exists = os.path.exists(CSV_FILE)

with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    if not file_exists:
        writer.writeheader()             # column titles, only the first time
    row = {field: job.get(field) for field in fields}
    row["skills"] = ", ".join(job.get("skills") or [])   # list → one text cell
    writer.writerow(row)

print(f"✅ Saved to {CSV_FILE}")