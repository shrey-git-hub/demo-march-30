from fastapi import FastAPI
from app.config import Settings

settings = Settings()

app = FastAPI(title=settings.TITLE)

@app.get("/")
def read_root():
    return {"greeting": "Welcome to the Notes API!"}

#adding random comments.