# --- test_validation.py ---
# test_validation.py: every way to get the form wrong, as one table.
import pytest
from playwright.sync_api import expect

REQUIRED = "Name and message are both required."
TOO_LONG = "Messages are limited to 200 characters."


@pytest.mark.parametrize(
    ("name", "message", "error"),
    [
        pytest.param("", "Hi", REQUIRED, id="no-name"),
        pytest.param("Ada", "", REQUIRED, id="no-message"),
        pytest.param("   ", "   ", REQUIRED, id="only-spaces"),
        pytest.param("Ada", "x" * 201, TOO_LONG, id="201-characters"),
    ],
)
def test_bad_entry_is_refused(guestbook_page, name, message, error):
    guestbook_page.sign(name, message)
    expect(guestbook_page.error).to_have_text(error)
    expect(guestbook_page.entries).to_have_count(0)        # nothing was saved


def test_200_characters_is_still_allowed(guestbook_page):
    guestbook_page.sign("Ada", "x" * 200)                  # the edge on the allowed side
    expect(guestbook_page.error).to_have_count(0)
    expect(guestbook_page.entries).to_have_count(1)


def test_html_is_shown_as_text(guestbook_page):
    attack = '<img src=x onerror="document.title=\'hacked\'">'
    guestbook_page.sign("Mallory", attack)
    expect(guestbook_page.entries).to_have_text([f"Mallory: {attack}"])   # shown, not run
    expect(guestbook_page.page.get_by_role("img")).to_have_count(0)      # no real <img> was made
    expect(guestbook_page.page).to_have_title("Guestbook")
