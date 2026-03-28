from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"greeting": "Welcome to the Notes API!"}

#adding random comments.