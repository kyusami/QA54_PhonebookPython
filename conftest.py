import os
import pytest
from selenium import webdriver
from pages.login_page import LoginPage


VALID_EMAIL = os.environ["PHONEBOOK_EMAIL"]
VALID_PASSWORD = os.environ["PHONEBOOK_PASSWORD"]


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")

    yield driver

    driver.quit()


@pytest.fixture
def authenticated(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()

    assert login_page.is_sign_out_displayed()

    return driver