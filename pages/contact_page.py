from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactPage(BasePage):

    ADD_CONTACT_BUTTON = (By.CSS_SELECTOR, "a[href='/add']")

    NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='lastName']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[name='phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[name='address']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "textarea[name='description']")

    SAVE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def open_contact_form(self):
        self.click(self.ADD_CONTACT_BUTTON)

    def fill_name(self, name):
        self.fill(self.NAME_INPUT, name)

    def fill_last_name(self, last_name):
        self.fill(self.LAST_NAME_INPUT, last_name)

    def fill_phone(self, phone):
        self.fill(self.PHONE_INPUT, phone)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_address(self, address):
        self.fill(self.ADDRESS_INPUT, address)

    def fill_description(self, description):
        self.fill(self.DESCRIPTION_INPUT, description)

    def fill_contact_form(self, contact):
        self.fill_name(contact.name)
        self.fill_last_name(contact.last_name)
        self.fill_phone(contact.phone)
        self.fill_email(contact.email)
        self.fill_address(contact.address)
        self.fill_description(contact.description)

    def submit_contact(self):
        self.click(self.SAVE_BUTTON)

    def contact_card_visible(self, phone):
        locator = (By.XPATH, f"//h3[contains(text(),'{phone}')]")
        return self.is_visible(locator)

    def open_contact_details_card(self, phone):
        locator = (By.XPATH, f"//h3[contains(text(),'{phone}')]")
        self.click(locator)

