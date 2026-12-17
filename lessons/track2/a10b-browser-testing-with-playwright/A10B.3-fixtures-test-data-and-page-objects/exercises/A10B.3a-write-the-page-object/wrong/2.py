# --- guestbook_page.py ---
# guestbook_page.py: everything the tests know about the page's HTML lives here.
from playwright.sync_api import Page


class GuestbookPage:
    def __init__(self, page: Page):
        self.page = page
        self.name = page.get_by_label("Name")
        self.message = page.get_by_label("Message")
        self.sign_button = page.get_by_role("button", name="Sign")
        self.entries = page.get_by_role("list", name="Entries").get_by_role("listitem")
        self.count = page.get_by_test_id("count")
        self.error = page.get_by_role("alert")

    def open(self):
        self.page.goto("/")
        return self

    def sign(self, name: str, message: str):
        self.name.fill(name)
        self.message.fill(message)
        self.sign_button.click()
        assert self.error

# --- conftest.py ---
# conftest.py: start the guestbook on a free port once per test session.
import threading

import pytest
from werkzeug.serving import make_server

import guestbook


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, guestbook.app)    # port 0 = any free port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(autouse=True)
def empty_guestbook():
    guestbook.ENTRIES.clear()     # every test starts from an empty guestbook


from guestbook_page import GuestbookPage


@pytest.fixture
def guestbook_page(page):
    return GuestbookPage(page).open()      # each test gets an opened page object

# --- test_with_page_object.py ---
# test_with_page_object.py: the same checks, written against the page object.
from playwright.sync_api import expect


def test_signing_adds_an_entry(guestbook_page):
    guestbook_page.sign("Ada", "Lovely site")
    expect(guestbook_page.entries).to_have_text(["Ada: Lovely site"])
    expect(guestbook_page.count).to_have_text("1 entries")


def test_entries_keep_their_order(guestbook_page):
    guestbook_page.sign("Ada", "First")
    guestbook_page.sign("Grace", "Second")
    expect(guestbook_page.entries).to_have_text(["Ada: First", "Grace: Second"])


def test_missing_message_shows_error(guestbook_page):
    guestbook_page.sign("Ada", "")
    expect(guestbook_page.error).to_have_text("Name and message are both required.")
