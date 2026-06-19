from pydantic import BaseModel, EmailStr, field_validator




class ContactNotFoundError(Exception):
    """Raised when a contact cannot be found."""

    def __init__(self, query: str):
        self.query = query
        super().__init__(f"No contact found matching: '{query}'")


class StorageError(Exception):
    """Raised when contacts cannot be saved or loaded."""

    pass

class Contact(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None

    @field_validator("name")
    @classmethod
    def clean_name(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty")

        return value
