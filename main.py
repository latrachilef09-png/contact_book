import sys

from pydantic import ValidationError

from config import validate_config
from logger import get_logger
from models import Contact, ContactNotFoundError
from repository import ContactRepository
from storage import StorageError

log = get_logger(__name__)
repo = ContactRepository()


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

        repo.add(contact)

        print("Contact added successfully.")

    except ValidationError as e:
        print(f" Invalid input: {e.errors()[0]['msg']}")
    except ValueError as e:
        print(e)

    except StorageError as e:
        print(f" Storage problem: {e}")

    except Exception as e:
        log.error(f"Unexpected error: {e}")
        print(" Unexpected error occurred.")


def list_contacts():
    contacts = repo.all()

    if not contacts:
        print("No contacts found.")
        return
    print(f"Total contacts: {len(contacts)}\n")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c.name} | {c.email} | {c.phone}")


def search_contacts(term):
    if not term.strip():
        print("❌ Empty search term")
        return
    results = repo.find_by_name(term)

    if not results:
        raise ContactNotFoundError(term)

    for c in results:
        print(f"Found: {c.name} | {c.email} | {c.phone}")


def delete_contact():
    email = input("Email to delete: ")

    repo.delete(email)

    print("Contact deleted successfully.")


def main():
    validate_config()
    if len(sys.argv) < 2:
        print("Usage:")
        print("python main.py add")
        print("python main.py list")
        print("python main.py search <name>")
        print("python main.py delete")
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
        elif command == "delete":
            delete_contact()
        else:
            print("Unknown command.")

    except ContactNotFoundError as e:
        print(e)


if __name__ == "__main__":
    main()
