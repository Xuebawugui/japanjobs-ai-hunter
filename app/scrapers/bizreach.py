from typing import List, Dict

def fetch_jobs() -> List[Dict]:
    return [
        {
            "title": "Data Engineer",
            "company": "BizReach Partner",
            "location": "Tokyo",
            "salary_min": 10000000,
            "salary_max": 14000000,
            "currency": "JPY",
            "url": "https://www.bizreach.jp/job/1",
            "description": "ETL, data warehouse, Python",
        },
        {
            "title": "Frontend Engineer",
            "company": "UIWorks",
            "location": "Hybrid Tokyo",
            "salary_min": 7000000,
            "salary_max": 11000000,
            "currency": "JPY",
            "url": "https://www.bizreach.jp/job/2",
            "description": "Vue.js, performance optimization",
        },
    ]