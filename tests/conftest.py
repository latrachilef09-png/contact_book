import pytest
from pathlib import Path

from repository import ContactRepository
from models import Contact


@pytest.fixture
def repo(tmp_path: Path):
    return ContactRepository(tmp_path / "contacts.json")


@pytest.fixture
def sample_contact():
    return Contact(
        name="Ahmed Ben Ali",
        email="ahmed@gmail.com"
    )
