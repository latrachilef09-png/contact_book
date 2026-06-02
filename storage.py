import json
from pathlib import Path
from models import Contact
from models import StorageError

DATA_FILE = Path("contacts.json")


def load_contacts() -> list[Contact]:
    try:
        if not DATA_FILE.exists():
            return []
        data = json.loads(DATA_FILE.read_text())
        return [Contact.model_validate(item) for item in data]
    except json.JSONDecodeError as e:
        raise StorageError(f"contacts.json is corrupted: {e}") from e
    except OSError as e:
        raise StorageError(f"Cannot read contacts file: {e}") from e


def save_contacts(contacts: list[Contact]) -> None:
    try:
        DATA_FILE.write_text(json.dumps([c.model_dump() for c in contacts], indent=2))
    except OSError as e:
        raise StorageError("Cannot write to file") from e
