import os
from dotenv import load_dotenv


load_dotenv()


class Config:
    APP_NAME: str = os.getenv("APP_NAME", "ContactBook")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    DATA_FILE: str = os.getenv("DATA_FILE", "contacts.json")
    LOG_FILE: str = os.getenv("LOG_FILE", "app.log")
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY") or None


config = Config()


def validate_config() -> None:
    if config.OPENAI_API_KEY is None:
        print("WARNING: OPENAI_API_KEY is not set. AI features will be disabled.")
