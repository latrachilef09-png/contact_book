import json
from pathlib import Path
from models import Contact
from models import StorageError

DATA_FILE = Path("contacts.json")


from logger import get_logger

log = get_logger(__name__)  # __name__ = "storage"


def load_contacts() -> list[Contact]:
    try:
        if not DATA_FILE.exists():
            log.info("No contacts file found, starting fresh.")
            return []
        data = json.loads(DATA_FILE.read_text())
        contacts = [Contact.model_validate(item) for item in data]
        log.debug(f"Loaded {len(contacts)} contacts from disk.")
        return contacts
    except json.JSONDecodeError as e:
        log.error(f"contacts.json is corrupted: {e}")
        raise StorageError(f"contacts.json is corrupted: {e}") from e


def save_contacts(contacts: list[Contact]) -> None:
    try:
        data = [c.model_dump() for c in contacts]
        DATA_FILE.write_text(json.dumps(data, indent=2))
        log.info(f"Saved {len(contacts)} contacts to disk.")
    except OSError as e:
        log.error(f"Failed to save contacts: {e}")
        raise StorageError(f"Cannot write contacts file: {e}") from e
