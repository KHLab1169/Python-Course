# Three Playwright tests from A10B's guestbook suite, to port in exercise A10C.4a.
# (They need pytest-playwright to run; this lesson ports them to Selenium.)
from playwright.sync_api import expect


def test_sign(page):
    page.goto("/")
    page.get_by_label("Name").fill("Ada")
    page.get_by_label("Message").fill("Hi there")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_test_id("count")).to_have_text("1 entries")
    expect(page.get_by_role("listitem")).to_have_text("Ada: Hi there")


def test_error_disappears_after_a_good_entry(page):
    page.goto("/")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_role("alert")).to_be_visible()
    page.get_by_label("Name").fill("Bo")
    page.get_by_label("Message").fill("Second try")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_role("alert")).to_have_count(0)


def test_api_entry_shows_in_the_page(page, base_url):
    page.request.post(base_url + "/api/entries", data={"name": "Cy", "message": "Via the API"})
    page.goto("/")
    expect(page.get_by_test_id("count")).to_have_text("1 entries")
