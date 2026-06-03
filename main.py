import sys

from pydantic import ValidationError

from models import Contact
from models import ContactNotFoundError
from storage import load_contacts, save_contacts
from storage import StorageError
from config import validate_config
from logger import get_logger

log = get_logger(__name__)


def add_contact():
    try:
        name = input("Name: ")
        email = input("Email: ")
        phone = input("Phone: ")

        contact = Contact(
            name=name,
            email=email,
            phone=phone,
        )

        contacts = load_contacts()
        contacts.append(contact)
        save_contacts(contacts)

        print(" Contact added successfully.")

    except ValidationError as e:
        print(f" Invalid input: {e.errors()[0]['msg']}")

    except StorageError as e:
        print(f" Storage problem: {e}")

    except Exception as e:
        log.error(f"Unexpected error: {e}")
        print(" Unexpected error occurred.")


def list_contacts():
    contacts = load_contacts()

    if not contacts:
        print("No contacts found.")
        return

    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c.name} | {c.email} | {c.phone}")


def search_contacts(term):
    if not term.strip():
        print("❌ Empty search term")
        return
    contacts = load_contacts()

    found = False

    for c in contacts:
        if term.lower() in c.name.lower():
            print(f"Found: {c.name} | {c.email} | {c.phone}")
            found = True

    if not found:
        raise ContactNotFoundError(term)


def main():
    validate_config()
    if len(sys.argv) < 2:
        print("Usage:")
        print("python main.py add")
        print("python main.py list")
        print("python main.py search <name>")
        return

    command = sys.argv[1]

    try:
        if command == "add":
            add_contact()

        elif command == "list":
            list_contacts()

        elif command == "search":
            if len(sys.argv) < 3:
                print("Please provide a name to search.")
                return

            search_contacts(sys.argv[2])

        else:
            print("Unknown command.")

    except ContactNotFoundError as e:
        print(e)


if __name__ == "__main__":
    main()
