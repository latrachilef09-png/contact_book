# Contact Book CLI

A command-line contact manager built with Python and Pydantic.  
Supports adding, listing, searching, and deleting contacts,  
with full data validation, structured logging, and JSON storage.

---

## Features

- Add contacts with validation (name, email, phone)
- List all contacts
- Search contacts by name or email
- Delete contacts by email
- Persistent JSON storage
- Structured logging to `app.log`
- Clean OOP architecture (Repository pattern)

---

## Tech Stack

- Python 3.11+
- Pydantic v2 (data validation)
- python-dotenv (environment config)
- Ruff (linting)
- Black (formatting)

---

## Project Structure

```text
CONTACT_BOOK/
│
├── main.py              # CLI entry point
├── models.py           # Contact model + exceptions
├── repository.py       # ContactRepository (CRUD logic)
├── storage.py          # JSON file read/write
├── config.py           # App configuration
├── logger.py           # Logging setup
├── contacts.json       # Data storage file
├── app.log             # Logs
└── README.md