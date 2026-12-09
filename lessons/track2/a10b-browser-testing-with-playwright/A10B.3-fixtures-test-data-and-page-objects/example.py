# Uses guestbook.py and conftest.py from lesson A10B.1.
# --- guestbook_page.py ---
# guestbook_page.py: a page object. Tests call sign(); only this file knows the HTML.
from playwright.sync_api import Page


class GuestbookPage:
    def __init__(self, page: Page):
        self.page = page
        self.entries = page.get_by_role("list", name="Entries").get_by_role("listitem")

    def open(self):
        self.page.goto("/")
        return self

    def sign(self, name: str, message: str):
        self.page.get_by_label("Name").fill(name)
        self.page.get_by_label("Message").fill(message)
        self.page.get_by_role("button", name="Sign").click()

# --- test_page_object.py ---
# test_page_object.py: read the test, not the HTML.
import pytest
from playwright.sync_api import Page, expect

from guestbook_page import GuestbookPage


@pytest.fixture
def guestbook_page(page: Page):
    return GuestbookPage(page).open()


def test_two_people_sign(guestbook_page):
    guestbook_page.sign("Ada", "First")
    guestbook_page.sign("Grace", "Second")
    expect(guestbook_page.entries).to_have_text(["Ada: First", "Grace: Second"])


def test_each_test_starts_empty(guestbook_page):
    # The autouse fixture in conftest.py cleared the entries from the test above.
    expect(guestbook_page.entries).to_have_count(0)
