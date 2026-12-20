import json
import csv
import os
import sys
from dotenv import load_dotenv
from google import genai

CSV_FILE = "jobs.csv"
fields = ["company", "role", "location", "work_type", "paid", "pay",
          "deadline", "eligibility", "required_skills", "nice_to_have"]

def already_saved(job):
    if not os.path.exists(CSV_FILE):
        return False                     # no file yet, so nothing saved

    company = (job.get("company") or "").strip().lower()
    role = (job.get("role") or "").strip().lower()

    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["company"].strip().lower() == company and row["role"].strip().lower() == role:
                return True              # found a match
    return False

load_dotenv()
client = genai.Client()

if len(sys.argv) != 2:
    print("Usage: python extract.py <job_file.txt>")
    sys.exit(1)

job_file = sys.argv[1]

if not os.path.exists(job_file):
    print(f"❌ File not found: {job_file}")
    sys.exit(1)

with open(job_file, encoding="utf-8") as f:
    job_text = f.read()

prompt = f"""
Extract these fields from the job ad below. Reply with JSON only.
Fields:
- company
- role
- location
- work_type (On-site, Hybrid, Remote, or null)
- required_skills (list of technical skills that are required)
- nice_to_have (list of technical skills listed as bonus/preferred)
- paid (true/false)
- pay
- deadline (YYYY-MM-DD or null)
- eligibility (who can apply, e.g. "Australian citizens/PR only",
  "International students OK", "Indonesian citizens only", or null)

Only include technical skills, not spoken languages.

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

if already_saved(job):
    print(f"(Oops!) Already saved: {job.get('company')} – {job.get('role')}. Skipping.")
else:
    file_exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if not file_exists:
            writer.writeheader()
        row = {field: job.get(field) for field in fields}
        row["required_skills"] = ", ".join(job.get("required_skills") or [])
        row["nice_to_have"] = ", ".join(job.get("nice_to_have") or [])
        writer.writerow(row)
    print(f"✅ Saved to {CSV_FILE}")

