# Uses guestbook.py and conftest.py from lesson A10B.1.
# --- test_locators.py ---
# test_locators.py: four ways to find things, all from the user's point of view.
from playwright.sync_api import Page, expect


def test_locators(page: Page):
    page.goto("/")
    heading = page.get_by_role("heading", name="Signed so far")   # role + accessible name
    name_box = page.get_by_label("Name")                          # the <label> text
    count = page.get_by_test_id("count")                          # data-testid="count"
    sign = page.get_by_role("button", name="Sign")

    expect(heading).to_be_visible()
    name_box.fill("Ada")
    page.get_by_label("Message").fill("Hello")
    sign.click()

    # expect() keeps retrying (up to 5 seconds) until the page matches,
    # so there is no need to sleep while the form posts and the page reloads.
    expect(count).to_have_text("1 entries")
    expect(page.get_by_text("Ada: Hello")).to_be_visible()


def test_a_locator_is_a_recipe_not_an_element(page: Page):
    page.goto("/")
    entries = page.get_by_role("listitem")      # nothing is searched yet
    expect(entries).to_have_count(0)
    page.get_by_label("Name").fill("Ada")
    page.get_by_label("Message").fill("Hi")
    page.get_by_role("button", name="Sign").click()
    expect(entries).to_have_count(1)            # the same locator, searched again on the new page
