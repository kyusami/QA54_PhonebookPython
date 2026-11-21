import pytest
from faker import Faker

from models.contact import Contact
from pages.add_contact import ContactPage


fake = Faker()


@pytest.mark.parametrize("empty_field", [
    "first_name",
    "last_name",
    "phone",
    "email",
    "address"
])
def test_add_contact_with_empty_required_field(authenticated, empty_field):
    contact_page = ContactPage(authenticated)

    contact = Contact(
        fake.first_name(),
        fake.last_name(),
        fake.numerify("05########"),
        fake.email(),
        fake.street_address(),
        fake.sentence()
    )

    setattr(contact, empty_field, "")

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert "/add" in authenticated.current_url