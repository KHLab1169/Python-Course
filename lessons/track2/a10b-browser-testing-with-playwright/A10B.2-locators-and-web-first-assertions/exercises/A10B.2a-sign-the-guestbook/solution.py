# --- test_signing.py ---
# test_signing.py: signing adds an entry, in order, and updates the count.
from playwright.sync_api import Page, expect


def sign(page: Page, name: str, message: str):
    page.get_by_label("Name").fill(name)
    page.get_by_label("Message").fill(message)
    page.get_by_role("button", name="Sign").click()


def test_signing_adds_an_entry(page: Page):
    page.goto("/")
    sign(page, "Ada", "Lovely site")
    entries = page.get_by_role("list", name="Entries").get_by_role("listitem")
    expect(entries).to_have_text(["Ada: Lovely site"])
    expect(page.get_by_test_id("count")).to_have_text("1 entries")


def test_entries_keep_their_order(page: Page):
    page.goto("/")
    sign(page, "Ada", "First")
    sign(page, "Grace", "Second")
    entries = page.get_by_role("list", name="Entries").get_by_role("listitem")
    expect(entries).to_have_text(["Ada: First", "Grace: Second"])   # exact list, in this order


def test_form_is_cleared_after_signing(page: Page):
    page.goto("/")
    sign(page, "Ada", "Hi")
    expect(page.get_by_label("Name")).to_have_value("")
    expect(page.get_by_label("Message")).to_have_value("")
