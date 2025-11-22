from typing import List, Dict

def fetch_jobs() -> List[Dict]:
    return [
        {
            "title": "Fullstack Engineer",
            "company": "Wantedly Inc.",
            "location": "Tokyo",
            "salary_min": 6000000,
            "salary_max": 9000000,
            "currency": "JPY",
            "url": "https://www.wantedly.com/projects/1",
            "description": "React, TypeScript, FastAPI",
        },
        {
            "title": "Site Reliability Engineer",
            "company": "CloudOps",
            "location": "Osaka",
            "salary_min": 8000000,
            "salary_max": 12000000,
            "currency": "JPY",
            "url": "https://www.wantedly.com/projects/2",
            "description": "Kubernetes, Terraform, monitoring",
        },
    ]