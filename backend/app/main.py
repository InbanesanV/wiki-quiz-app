from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.quiz_routes import router as quiz_router

app = FastAPI(title="AI Wiki Quiz Generator")

# 🔥 CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173/"],   # allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(quiz_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Backend running"}
