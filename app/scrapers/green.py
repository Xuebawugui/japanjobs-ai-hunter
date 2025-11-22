from typing import List, Dict

def fetch_jobs() -> List[Dict]:
    return [
        {
            "title": "Backend Engineer Python",
            "company": "GreenTech",
            "location": "Tokyo",
            "salary_min": 7000000,
            "salary_max": 10000000,
            "currency": "JPY",
            "url": "https://green.jp/job/1",
            "description": "Build APIs with FastAPI and SQLAlchemy",
        },
        {
            "title": "ML Engineer",
            "company": "DataWave",
            "location": "Remote in Japan",
            "salary_min": 9000000,
            "salary_max": 13000000,
            "currency": "JPY",
            "url": "https://green.jp/job/2",
            "description": "Train models and deploy on GPUs",
        },
    ]