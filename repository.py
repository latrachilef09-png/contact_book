from logger import get_logger
from models import Contact, ContactNotFoundError, StorageError
from pathlib import Path
from storage import load_contacts, save_contacts

log = get_logger(__name__)


class ContactRepository:
    """Handles all contact operations."""

    def __init__(self, file:
        Path | str = "contacts.json"):
        self.file = Path(file)
        self._contacts = self._load()

    def _load(self):
        try:
            contacts = load_contacts(self.file)
            log.debug(f"Loaded {len(contacts)} contacts.")
            return contacts

        except Exception as e:
            log.error(f"Failed to load contacts: {e}")
            raise StorageError(str(e))

    def _save(self) -> None:
        try:
            save_contacts(self._contacts, self.file)
        except Exception as e:
            log.error(f"Failed to save contacts: {e}")
            raise StorageError(str(e))

    def add(self, contact: Contact) -> None:
        if self.find_by_email(contact.email):
            raise ValueError(f"Contact with email {contact.email} already exists.")

        self._contacts.append(contact)
        self._save()

    def find_by_email(self, email: str):
        for contact in self._contacts:
            if contact.email == email:
                return contact
        return None

    def all(self) -> list[Contact]:
        return list(self._contacts)

    def find_by_name(self, query: str) -> list[Contact]:
        query = query.lower()

        return [c for c in self._contacts if query in c.name.lower()]

    def delete(self, email: str) -> None:
        contact = self.find_by_email(email)

        if not contact:
            raise ContactNotFoundError(email)

        self._contacts.remove(contact)
        self._save()

    def count(self) -> int:
        return len(self._contacts)

    def __repr__(self) -> str:
        return f"ContactRepository(count={self.count()})"
