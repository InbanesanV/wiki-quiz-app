from sqlalchemy import create_engine, Column, Integer, String, JSON, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import logging

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/wikiquiz"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Quiz(Base):
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, nullable=False)
    data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    logging.warning(f"Could not initialize DB schema at startup: {e}")


def save_quiz(url: str, data: dict) -> int:
    db = SessionLocal()
    try:
        quiz = Quiz(url=url, data=data)
        print("=== DB SAVE START ===")
        print("URL:", url)
        print("DATA TYPE:", type(data))
        db.add(quiz)
        db.commit()
        db.refresh(quiz)
        print("=== DB SAVE SUCCESS ===")
        print("QUIZ ID:", quiz.id)
        return quiz.id
    except Exception as e:
        db.rollback()
        raise
    finally:
        db.close()


def fetch_all_quizzes():
    db = SessionLocal()
    quizzes = db.query(Quiz).all()
    db.close()

    return [
        {
            "id": q.id,
            "url": q.url,
            "created_at": q.created_at.isoformat() if q.created_at else None
        }
        for q in quizzes
    ]


def fetch_quiz_by_id(quiz_id: int):
    db = SessionLocal()
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    db.close()

    if not quiz:
        return None

    return {
        "id": quiz.id,
        "url": quiz.url,
        "data": quiz.data,
        "created_at": quiz.created_at.isoformat() if quiz.created_at else None
    }
