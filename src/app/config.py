# src/app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # We'll add attributes to this class later
    TITLE: str = "FastAPI Notes API"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"