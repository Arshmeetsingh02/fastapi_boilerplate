from pydantic import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()  # <- this ensures .env is read

class Settings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    DATABASE_URL: str = os.getenv("DATABASE_URL")  # <- read from env

settings = Settings()
