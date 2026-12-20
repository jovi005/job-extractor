# job-extractor

An AI tool that turns messy job ads into a clean internship tracker.

## Why
Built for people that are searching for internships and wanted a faster way to track ads (and catch eligibility rules like "citizens/PR only").

## What it extracts
company, role, location, work type, pay, deadline, eligibility, required and nice-to-have skills

## Setup
```bash
python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash). On Mac/Linux: source venv/bin activate
pip install -r requirements.txt
cp .env.example .env
```
Then get a free API key from [Google AI Studio](https://aistudio.google.com) and paste it into `.env`.

## Usage
```bash
python extract.py job.txt
```

## Example

```json
{
  "company": "Northwind Analytics",
  "role": "Software Engineering Intern",
  "location": "Melbourne VIC",
  "work_type": "Hybrid",
  "required_skills": [
    "Node.js",
    "TypeScript",
    "PostgreSQL",
    "Git",
    "GitHub",
    "JavaScript",
    "Python",
    "Java"
  ],
  "nice_to_have": [
    "AWS",
    "Docker",
    "AI/LLM tools"
  ],
  "paid": true,
  "pay": "$35 per hour plus superannuation",
  "deadline": "2027-02-28",
  "eligibility": "Australian citizens, permanent residents and international students with valid work rights"
}
Company: Northwind Analytics
✅ Saved to jobs.csv
```
Each job is appended to `jobs.csv`, which you can open in Excel as an internship tracker.

## Features
- Extracts structured data from any job ad text using AI
- Saves jobs to a CSV tracker
- Skips duplicate jobs (same company and role)
- Choose the job file from the command line

## What I learned / evaluated
- Tested on different ad formats (Australian and Indonesian, with and without deadlines)
- Prompt changes fixed mixed-up skills and missing eligibility info
- Handled real-world API issues like model overload (503) and network errors

## Built with
Python, Gemini API, CSV, JSON