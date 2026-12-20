import json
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