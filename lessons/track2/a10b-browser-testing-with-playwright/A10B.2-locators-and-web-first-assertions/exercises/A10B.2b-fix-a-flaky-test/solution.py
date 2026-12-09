# --- test_flaky_fixed.py ---
# The flaky version:
#
#     def test_sign(page):
#         page.goto("/")
#         page.fill("form > label:nth-child(1) > input", "Ada")
#         page.fill("textarea", "Hi")
#         page.click("button")
#         time.sleep(1)                                  # hope the page has reloaded
#         assert page.inner_text("ul li:first-child") == "Ada: Hi"
#
# Problems: the CSS path breaks when the form layout changes, sleep(1) is too short
# on a slow CI machine and wasted time on a fast one, and a plain assert reads the
# page once instead of waiting for it.
from playwright.sync_api import Page, expect


def test_sign(page: Page):
    page.goto("/")
    page.get_by_label("Name").fill("Ada")            # what a user sees, not where it sits in the HTML
    page.get_by_label("Message").fill("Hi")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_role("listitem").first).to_have_text("Ada: Hi")   # retries until true or timeout
