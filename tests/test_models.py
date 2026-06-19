import pytest
from pydantic import ValidationError
from models import Contact



@pytest.mark.parametrize(
    "bad_email",
    [
        "notanemail",
        "missing@domain",
        "@nodomain.com",
        "",
    ]
)
def test_various_invalid_emails_are_rejected(bad_email):
    with pytest.raises(ValidationError):
        Contact(
            name="Test",
            email=bad_email
        )
