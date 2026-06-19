import json
from pathlib import Path

from config import config
from logger import get_logger
from models import Contact, StorageError

log = get_logger(__name__)
DEFAULT= Path(config.DATA_FILE)


def load_contacts(file: Path = DEFAULT) -> list[Contact]:
    try:
        if not file.exists():
            log.info("No contacts file found, starting fresh.")
            return []
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
        contacts = [Contact.model_validate(item) for item in data]
        log.debug(f"Loaded {len(contacts)} contacts from disk.")
        return contacts
    except json.JSONDecodeError as e:
        log.error(f"contacts.json is corrupted: {e}")
        raise StorageError(f"contacts.json is corrupted: {e}") from e


def save_contacts(
    contacts: list[Contact],
    file: Path = DEFAULT
) -> None:
    try:
        data = [c.model_dump() for c in contacts]
        tmp = file.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2))
        tmp.replace(file)
        log.info(f"Saved {len(contacts)} contacts to disk.")
    except OSError as e:
        log.error(f"Failed to save contacts: {e}")
        raise StorageError(f"Cannot write contacts file: {e}") from e
