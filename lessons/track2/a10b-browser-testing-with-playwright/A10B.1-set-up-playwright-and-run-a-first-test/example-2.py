from playwright.sync_api import sync_playwright

HTML = """<title>Signup</title><h1>Join the club</h1>
<label>Email <input id="email" type="email"></label>
<button onclick="document.querySelector('#out').textContent =
  document.querySelector('#email').value.includes('@') ? 'Welcome!' : 'Please enter a valid email.'">Join</button>
<p id="out" role="status"></p>"""

with sync_playwright() as p:
    browser = p.chromium.launch()               # headless by default
    page = browser.new_page()
    page.set_content(HTML)
    print("title:", page.title())
    for email in ["not-an-email", "ada@example.com"]:
        page.get_by_label("Email").fill(email)
        page.get_by_role("button", name="Join").click()
        print(f"{email!r:20} -> {page.get_by_role('status').text_content()}")
    page.screenshot(path="signup.png")
    browser.close()
print("screenshot saved:", __import__("pathlib").Path("signup.png").stat().st_size > 1000)