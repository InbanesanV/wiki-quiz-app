import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ==============================
# APP CONFIG
# ==============================
APP_NAME = "AI Wiki Quiz Generator"
APP_VERSION = "1.0.0"

# ==============================
# LLM CONFIG (Gemini)
# ==============================
GEMINI_API_KEY = os.getenv("AIzaSyA2JCDsGRJZB6Z18zMApE2WGTyqk71dadI")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set in .env file")

# ==============================
# DATABASE CONFIG
# ==============================
DB_TYPE = os.getenv("DB_TYPE", "postgresql")  # postgresql or mysql
DB_USER = os.getenv("DB_USER", "user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "password")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "wikiquiz")

DATABASE_URL = (
    f"postgresql://postgres:postgres@localhost:5432/wikiquiz"
)

# ==============================
# SCRAPING CONFIG
# ==============================
MAX_ARTICLE_LENGTH = 6000   # limit text sent to LLM
REQUEST_TIMEOUT = 10       # seconds
