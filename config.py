from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    APP_NAME: str = os.getenv("APP_NAME", "ContactBook")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    DATA_FILE: str = os.getenv("DATA_FILE", "contacts.json")
    LOG_FILE: str = os.getenv("LOG_FILE", "app.log")
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY") or None


config = Config()
