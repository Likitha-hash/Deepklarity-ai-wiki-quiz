from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from quizgen import get_quiz_data

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/generate")
def generate_quiz_api(payload: dict):
    url = payload.get("url")
    data = get_quiz_data(url)
    return data
