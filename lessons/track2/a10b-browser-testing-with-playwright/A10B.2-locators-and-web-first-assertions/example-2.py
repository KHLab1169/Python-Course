import time
from playwright.sync_api import sync_playwright, expect

HTML = """<button onclick="
  document.querySelector('#status').textContent = 'Saving...';
  setTimeout(() => document.querySelector('#status').textContent = 'Saved 3 items', 1200);
">Save</button>
<p id="status" role="status">Idle</p>"""

with sync_playwright() as p:
    page = p.chromium.launch().new_page()
    page.set_content(HTML)
    status = page.get_by_role("status")
    page.get_by_role("button", name="Save").click()

    print("read once, immediately:", repr(status.text_content()))
    start = time.perf_counter()
    expect(status).to_have_text("Saved 3 items")            # retries until true (or 5 s)
    print("expect waited about a second:", 0.8 < time.perf_counter() - start < 3)
    try:
        expect(status).to_have_text("Saved 4 items", timeout=800)
    except AssertionError as error:
        print("a real failure still fails:", str(error).splitlines()[0][:60])