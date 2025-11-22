import os
from typing import List, Dict
from groq import Groq

def _simple_score(resume: str, job: Dict) -> float:
    rt = resume.lower()
    jt = (job.get("title", "") + " " + job.get("description", "")).lower()
    keys = ["python", "fastapi", "sql", "aws", "ml", "react", "kubernetes", "terraform", "docker"]
    score = 0
    for k in keys:
        if k in rt and k in jt:
            score += 10
        elif k in jt:
            score += 3
    return float(score)

def _groq_score(client: Groq, resume: str, job: Dict) -> float:
    prompt = (
        "You are a matching engine. Score how well the resume matches the job description on a 0-100 scale. Return only a number.\n\n"
        + "Resume:\n" + resume + "\n\n"
        + "Job:\n" + job.get("title", "") + "\n" + job.get("description", "")
    )
    try:
        resp = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile"),
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,
            max_tokens=10,
        )
        text = resp.choices[0].message.content.strip()
        val = "".join(ch for ch in text if ch.isdigit() or ch == ".")
        return float(val) if val else _simple_score(resume, job)
    except Exception:
        return _simple_score(resume, job)

def score_jobs(resume: str, jobs: List[Dict]) -> List[Dict]:
    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key) if api_key else None
    result = []
    for j in jobs:
        s = _groq_score(client, resume, {
            "title": j.title,
            "description": j.description,
        }) if client else _simple_score(resume, {
            "title": j.title,
            "description": j.description,
        })
        result.append({
            "id": j.id,
            "title": j.title,
            "company": j.company,
            "location": j.location,
            "url": j.url,
            "score": float(s),
        })
    return result