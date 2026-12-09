# --- test_recorded.py ---
# Step 1, in one terminal:  python guestbook.py
# Step 2, in another:       playwright codegen http://127.0.0.1:5000
# Click through: type a name and a message, press Sign. Codegen writes roughly this:
#
#     page.goto("http://127.0.0.1:5000/")
#     page.get_by_label("Name").click()
#     page.get_by_label("Name").fill("Ada")
#     page.get_by_label("Message").click()
#     page.get_by_label("Message").fill("Hello!")
#     page.get_by_role("button", name="Sign").click()
#
# Step 3: clean it up into a real test.
from playwright.sync_api import Page, expect


def test_sign_once(page: Page):
    page.goto("/")                                   # base_url replaces the hard-coded address
    page.get_by_label("Name").fill("Ada")            # fill() focuses the field, so the click() lines go
    page.get_by_label("Message").fill("Hello!")
    page.get_by_role("button", name="Sign").click()
    expect(page.get_by_role("listitem")).to_have_text("Ada: Hello!")   # codegen never adds the check
