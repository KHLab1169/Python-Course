# --- test_layout.py ---
# test_layout.py: the page shows everything a visitor needs to sign.
from playwright.sync_api import Page, expect


def test_main_heading(page: Page):
    page.goto("/")
    expect(page.get_by_role("heading", name="Guestbook", level=1)).to_be_visible()


def test_form_fields_are_ready(page: Page):
    page.goto("/")
    expect(page.get_by_label("Name")).to_be_editable()
    expect(page.get_by_label("Message")).to_be_editable()
    expect(page.get_by_role("button", name="Sign")).to_be_enabled()


def test_no_error_on_first_visit(page: Page):
    page.goto("/")
    expect(page.get_by_role("alert")).to_have_count(0)   # nothing has gone wrong yet
