from pydantic import BaseModel, EmailStr


class Contact(BaseModel):
    name: str
    email: EmailStr
    phone: str


class ContactNotFoundError(Exception):
    """Raised when a contact cannot be found."""

    def __init__(self, query: str):
        self.query = query
        super().__init__(f"No contact found matching: '{query}'")


class StorageError(Exception):
    """Raised when contacts cannot be saved or loaded."""

    pass
