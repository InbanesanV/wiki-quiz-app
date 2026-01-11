from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.scraper import scrape_wikipedia
from app.services.quiz_builder import generate_quiz_response
from app.db.database import save_quiz, fetch_all_quizzes, fetch_quiz_by_id
from app.utils.validators import is_valid_wikipedia_url

router = APIRouter()


# ---------- REQUEST MODELS ----------

class QuizRequest(BaseModel):
    url: str


# ---------- TAB 1 : GENERATE QUIZ ----------

@router.post("/generate-quiz")
def generate_quiz(payload: QuizRequest):
    try:
        url = payload.url

        # Validate URL
        if not is_valid_wikipedia_url(url):
            raise HTTPException(status_code=400, detail="Invalid Wikipedia URL")

        # Scrape article
        article_data = scrape_wikipedia(url)

        if not article_data:
            raise HTTPException(status_code=500, detail="Failed to scrape article")

        # Generate quiz using LLM
        quiz_data = generate_quiz_response(article_data)

        if not quiz_data:
            raise HTTPException(status_code=500, detail="Quiz generation failed")

        # Save to database
        quiz_id = save_quiz(url, quiz_data)

        # Attach ID to response
        quiz_data["id"] = quiz_id

        return quiz_data

    except HTTPException:
        # Let FastAPI handle known HTTP errors
        raise

    except Exception as e:
        # Catch unexpected errors (prevents CORS masking)
        raise HTTPException(status_code=500, detail=str(e))


# ---------- TAB 2 : QUIZ HISTORY ----------

@router.get("/quizzes")
def get_quiz_history():
    try:
        return fetch_all_quizzes()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/quizzes/{quiz_id}")
def get_quiz_details(quiz_id: int):
    try:
        quiz = fetch_quiz_by_id(quiz_id)

        if not quiz:
            raise HTTPException(status_code=404, detail="Quiz not found")

        return quiz

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
