from playwright.sync_api import sync_playwright, Error

HTML = """<h1>Your cart</h1>
<ul>
  <li>Sencha <span>6.50</span> <button>Remove</button></li>
  <li>Assam <span>4.00</span> <button>Remove</button></li>
  <li>Rooibos <span>5.25</span> <button>Remove</button></li>
</ul>
<p data-testid="total">Total: 15.75</p>
<label>Promo code <input placeholder="e.g. TEA10"></label>"""

with sync_playwright() as p:
    page = p.chromium.launch().new_page()
    page.set_content(HTML)
    rows = page.get_by_role("listitem")
    print("rows:", rows.count())
    print("Assam row:", rows.filter(has_text="Assam").inner_text())
    rows.filter(has_text="Assam").get_by_role("button", name="Remove").evaluate("b => b.closest('li').remove()")
    print("after removing:", page.get_by_role("listitem").all_inner_texts())
    print("by test id:", page.get_by_test_id("total").text_content())
    print("by label = by placeholder:", page.get_by_label("Promo code").evaluate("e => e === document.querySelector('input')"))
    try:
        page.get_by_role("button", name="Remove").click(timeout=1000)
    except Error as error:
        print("strict mode:", "strict mode violation" in str(error))