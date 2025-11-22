import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from app.db import SessionLocal, init_db, Job, Resume
from app.scrapers.green import fetch_jobs as fetch_green
from app.scrapers.wantedly import fetch_jobs as fetch_wantedly
from app.scrapers.bizreach import fetch_jobs as fetch_bizreach
from app.matcher import score_jobs
from apscheduler.schedulers.background import BackgroundScheduler
import uvicorn

load_dotenv()

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ResumeIn(BaseModel):
    text: str

def scrape_and_store():
    db = SessionLocal()
    try:
        sources = [
            ("green", fetch_green()),
            ("wantedly", fetch_wantedly()),
            ("bizreach", fetch_bizreach()),
        ]
        for source, jobs in sources:
            for j in jobs:
                exists = (
                    db.query(Job)
                    .filter(Job.url == j.get("url"))
                    .first()
                )
                if exists:
                    continue
                job = Job(
                    source=source,
                    title=j.get("title"),
                    company=j.get("company"),
                    location=j.get("location"),
                    salary_min=j.get("salary_min"),
                    salary_max=j.get("salary_max"),
                    currency=j.get("currency"),
                    url=j.get("url"),
                    description=j.get("description"),
                )
                db.add(job)
        db.commit()
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    init_db()
    scrape_and_store()
    scheduler = BackgroundScheduler()
    scheduler.add_job(scrape_and_store, "cron", hour=7, minute=0)
    scheduler.start()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/")
def home():
    return {
        "name": "JapanJobs AI Hunter",
        "docs": "/docs",
        "jobs": "/jobs",
        "resume_post": "/resume",
        "matches": "/matches",
    }

@app.get("/jobs")
def list_jobs():
    db = SessionLocal()
    try:
        rows = db.query(Job).order_by(Job.created_at.desc()).limit(200).all()
        return [
            {
                "id": r.id,
                "source": r.source,
                "title": r.title,
                "company": r.company,
                "location": r.location,
                "salary_min": r.salary_min,
                "salary_max": r.salary_max,
                "currency": r.currency,
                "url": r.url,
            }
            for r in rows
        ]
    finally:
        db.close()

@app.post("/resume")
def upsert_resume(payload: ResumeIn):
    if not payload.text or len(payload.text) < 20:
        raise HTTPException(status_code=400, detail="resume too short")
    db = SessionLocal()
    try:
        row = db.query(Resume).first()
        if row:
            row.text = payload.text
        else:
            row = Resume(text=payload.text)
            db.add(row)
        db.commit()
        return {"ok": True}
    finally:
        db.close()

@app.get("/matches")
def top_matches():
    db = SessionLocal()
    try:
        resume = db.query(Resume).first()
        if not resume:
            raise HTTPException(status_code=400, detail="no resume")
        jobs = db.query(Job).order_by(Job.created_at.desc()).limit(100).all()
        scored = score_jobs(resume.text, jobs)
        top = sorted(scored, key=lambda x: x["score"], reverse=True)[:5]
        return top
    finally:
        db.close()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0", port=port)