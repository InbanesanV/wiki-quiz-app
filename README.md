# AI Wiki Quiz Generator

## Project Overview
This project is an AI-powered Wiki Quiz Generator built using FastAPI and React.
It accepts a Wikipedia article URL, scrapes its content, generates quiz questions
using an LLM (Gemini via LangChain), and stores the results in a database.

## Features
- Generate quizzes from Wikipedia articles
- Difficulty-based questions (easy, medium, hard)
- Related Wikipedia topic suggestions
- Quiz history with detailed view
- Clean and minimal UI

## Tech Stack
- Backend: FastAPI (Python)
- Frontend: React
- Database: PostgreSQL / MySQL
- Scraping: BeautifulSoup
- LLM: Gemini (Free Tier) via LangChain

## Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
