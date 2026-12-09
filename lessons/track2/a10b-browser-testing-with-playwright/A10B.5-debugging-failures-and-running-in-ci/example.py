# --- pytest.ini ---
# [pytest]
# addopts = --tracing=retain-on-failure --screenshot=only-on-failure --output=test-results

# --- test_broken.py ---
from playwright.sync_api import Page, expect


def test_this_one_fails_on_purpose(page: Page):
    page.goto("/")
    page.get_by_label("Name").fill("Ada")
    page.get_by_label("Message").fill("Hi")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_role("listitem")).to_have_text("Ada says: Hi", timeout=2000)   # wrong on purpose

# After the run:
#   test-results/test-broken-py-test-this-one-fails-on-purpose-chromium/trace.zip
#   test-results/test-broken-py-test-this-one-fails-on-purpose-chromium/test-failed-1.png
# Open the trace:  playwright show-trace test-results/<folder>/trace.zip
# Other browsers:  playwright install firefox  then  pytest --browser firefox
