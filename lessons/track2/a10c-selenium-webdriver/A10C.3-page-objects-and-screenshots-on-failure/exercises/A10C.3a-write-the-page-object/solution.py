# Uses guestbook.py and conftest.py from lesson A10C.1.
# --- guestbook_page.py ---
# guestbook_page.py: everything the tests know about the guestbook's HTML, and its waits.
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class GuestbookPage:
    NAME = (By.NAME, "name")
    MESSAGE = (By.NAME, "message")
    SIGN = (By.XPATH, "//button[normalize-space()='Sign']")
    COUNT = (By.CSS_SELECTOR, "[data-testid=count]")
    ENTRIES = (By.CSS_SELECTOR, "ul[aria-label=Entries] li")
    ALERT = (By.CSS_SELECTOR, "[role=alert]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/")
        return self

    def sign(self, name, message):
        self.driver.find_element(*self.NAME).send_keys(name)
        self.driver.find_element(*self.MESSAGE).send_keys(message)
        old_page = self.driver.find_element(By.TAG_NAME, "html")
        self.driver.find_element(*self.SIGN).click()
        WebDriverWait(self.driver, 5).until(EC.staleness_of(old_page))   # the new page has arrived

    def count(self):
        return self.driver.find_element(*self.COUNT).text

    def entries(self):
        return [e.text for e in self.driver.find_elements(*self.ENTRIES)]

    def error(self):
        alerts = self.driver.find_elements(*self.ALERT)
        return alerts[0].text if alerts else None

# --- test_guestbook.py ---
import pytest

from guestbook_page import GuestbookPage


@pytest.fixture
def guestbook(driver, base_url):
    return GuestbookPage(driver, base_url).open()


def test_two_entries_in_order(guestbook):
    guestbook.sign("Ada", "First")
    guestbook.sign("Bo", "Second")
    assert guestbook.count() == "2 entries"
    assert guestbook.entries() == ["Ada: First", "Bo: Second"]


def test_empty_name_is_refused(guestbook):
    guestbook.sign("", "Hello")
    assert guestbook.error() == "Name and message are both required."


def test_message_of_200_characters_is_accepted(guestbook):
    guestbook.sign("Ada", "x" * 200)
    assert guestbook.error() is None and guestbook.count() == "1 entries"


def test_message_of_201_characters_is_refused(guestbook):
    guestbook.sign("Ada", "x" * 201)
    assert guestbook.error() == "Messages are limited to 200 characters."


def test_html_is_shown_as_text(guestbook):
    guestbook.sign("Ada", "<b>bold</b>")
    assert guestbook.entries() == ["Ada: <b>bold</b>"]
