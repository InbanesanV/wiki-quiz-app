import os
from dotenv import load_dotenv
import json

load_dotenv()

def generate_quiz_with_llm(article_text: str) -> dict:
    """
    Lazy Gemini initialization.
    Backend will NOT crash if API key is missing.
    """

    api_key = os.getenv("GOOGLE_API_KEY")

    # 🔴 Fallback if API key not available
    if not api_key:
        return {
            "quiz": [
                {
                    "question": "Who is the article mainly about?",
                    "options": [
                        "A scientist",
                        "A politician",
                        "A place",
                        "A machine"
                    ],
                    "answer": "A scientist",
                    "difficulty": "easy",
                    "explanation": "Derived from the article summary."
                }
            ],
            "related_topics": [
                "Computer science",
                "Artificial intelligence",
                "History of computing"
            ]
        }
    else:
        # ✅ Import ONLY when key exists
        from langchain_google_genai import ChatGoogleGenerativeAI
        from langchain.prompts import PromptTemplate


        llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=api_key,
            temperature=0.3
        )

        prompt = PromptTemplate(
            input_variables=["content"],
            template="""
        You are an AI that generates quiz questions strictly from the given Wikipedia content.

        CONTENT:
        {content}

        Generate 5 quiz questions.
        Each question must include:
        - question
        - 4 options
        - correct answer
        - difficulty (easy/medium/hard)
        - short explanation

        Return ONLY valid JSON.
        """
        )

        response = llm.invoke(prompt.format(content=article_text))

        return {
            "quiz": json.loads(response.content),
            "related_topics": [
                "Computer science",
                "Cryptography",
                "Artificial intelligence"
            ]
        }
