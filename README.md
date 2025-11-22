# JapanJobs AI Hunter  
**Your Personal Japan IT Job Assistant – Powered by Groq**

[![Groq](https://img.shields.io/badge/Groq-Llama3__70B-000000)](https://groq.com)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Deploy](https://img.shields.io/badge/Deploy-Railway.one_click-brightgreen)

## What It Does
- Scrapes latest IT jobs from Green.jp, Wantedly, BizReach daily
- Uses Groq (Llama3-70B) to compare with YOUR resume
- Sends you Top 5 best-matched jobs every morning (email/Line)
- Web dashboard with salary trends & application tracker

## Why Japanese Recruiters Will Love This
> "This candidate built a real-world tool that solves the #1 pain point for foreign engineers in Japan — and used cutting-edge AI + scraping. Immediate hire."

## Live Dashboard (after deploy)
https://japanjobs-ai-hunter.up.railway.app

## Tech Stack
- Python + FastAPI
- Groq API (free 1M tokens/day)
- Playwright (headless browser)
- SQLite + APScheduler
- Streamlit dashboard
- Deploy: Railway / Render (free tier)

## One-Click Start
```bash
git clone https://github.com/yourname/japanjobs-ai-hunter.git
cd japanjobs-ai-hunter
pip install -r requirements.txt
set GROQ_API_KEY=your_key
python main.py