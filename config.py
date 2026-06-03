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
from logger import get_logger

log = get_logger("config")


def validate_config() -> None:
    """Check required settings exist before app starts."""

    if config.OPENAI_API_KEY is None:
        log.warning("OPENAI_API_KEY is not set. AI features will be disabled.")

    log.info(f"Config loaded. App: {config.APP_NAME}, Debug: {config.DEBUG}")
