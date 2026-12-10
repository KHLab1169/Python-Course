from playwright.sync_api import sync_playwright

OLD = """<form id="checkout-form"><div class="actions"><button class="btn-primary">Pay now</button></div></form>"""
NEW = """<form id="checkout-form"><section><p>Total 12.50</p></section>
<footer><button class="btn btn-lg">Pay now</button></footer></form>"""

class StructuralCheckout:
    def __init__(self, page):
        self.pay = page.locator("#checkout-form > div.actions > button.btn-primary")

class CheckoutPage:
    def __init__(self, page):
        self.pay = page.get_by_role("button", name="Pay now")

with sync_playwright() as p:
    page = p.chromium.launch().new_page()
    for label, html in [("old layout", OLD), ("new layout", NEW)]:
        page.set_content(html)
        print(f"{label}: structural finds {StructuralCheckout(page).pay.count()}, role-based finds {CheckoutPage(page).pay.count()}")