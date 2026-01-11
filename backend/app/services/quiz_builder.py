from app.services.llm import generate_quiz_with_llm

def generate_quiz_response(article: dict) -> dict:
    llm_data = generate_quiz_with_llm(article["content"])

    return {
        "url": article["url"],
        "title": article["title"],
        "summary": article["content"][:300],
        "key_entities": {
            "people": [],
            "organizations": [],
            "locations": []
        },
        "sections": article["sections"],
        "quiz": llm_data["quiz"],
        "related_topics": llm_data["related_topics"]
    }
