# --- test_seeded.py ---
# test_seeded.py: build the data through the API, check it through the browser.
from playwright.sync_api import Page, expect

PEOPLE = [("Ada", "First"), ("Grace", "Second"), ("Linus", "Third")]


def test_seeded_entries_show_on_the_page(api, page: Page):
    for name, message in PEOPLE:                       # fast: three HTTP calls, no typing
        assert api.post("/api/entries", data={"name": name, "message": message}).ok
    page.goto("/")
    expect(page.get_by_role("listitem")).to_have_text([f"{n}: {m}" for n, m in PEOPLE])
    expect(page.get_by_test_id("count")).to_have_text("3 entries")


def test_signing_in_the_browser_reaches_the_api(api, page: Page):
    page.goto("/")
    page.get_by_label("Name").fill("Ada")
    page.get_by_label("Message").fill("Hi")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_role("listitem")).to_have_count(1)   # wait for the page first
    assert api.get("/api/entries").json() == [{"name": "Ada", "message": "Hi"}]
