import pytest

from models import Contact, ContactNotFoundError


def test_add_and_retrieve_contact(repo, sample_contact):
    repo.add(sample_contact)

    assert repo.count() == 1
    assert repo.find_by_email("ahmed@gmail.com") is not None


def test_adding_duplicate_email_raises_error(repo, sample_contact):
    repo.add(sample_contact)

    with pytest.raises(ValueError):
        repo.add(
            Contact(
                name="Other",
                email="ahmed@gmail.com"
            )
        )


def test_delete_removes_contact(repo, sample_contact):
    repo.add(sample_contact)

    repo.delete("ahmed@gmail.com")

    assert repo.count() == 0


def test_delete_missing_contact_raises_not_found(repo):
    with pytest.raises(ContactNotFoundError):
        repo.delete("ghost@gmail.com")


def test_search_finds_partial_name_match(repo):
    repo.add(
        Contact(
            name="Ahmed Ben Ali",
            email="a@gmail.com"
        )
    )

    repo.add(
        Contact(
            name="Sara Mansouri",
            email="s@gmail.com"
        )
    )

    results = repo.find_by_name("ahmed")

    assert len(results) == 1
    assert results[0].name == "Ahmed Ben Ali"
