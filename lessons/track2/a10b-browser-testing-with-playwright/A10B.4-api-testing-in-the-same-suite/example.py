# Uses guestbook.py from lesson A10B.1. Add this fixture to conftest.py:
# --- conftest.py (addition) ---

@pytest.fixture
def api(playwright, base_url):
    context = playwright.request.new_context(base_url=base_url)   # HTTP only, no browser
    yield context
    context.dispose()

# --- test_api_first.py ---
# test_api_first.py: Playwright can test an API as well as a page.
def test_post_then_get(api):
    created = api.post("/api/entries", data={"name": "Ada", "message": "Hi"})  # a dict is sent as JSON
    assert created.status == 201
    listed = api.get("/api/entries")
    assert listed.ok                                    # True for any 2xx status
    assert listed.json() == [{"name": "Ada", "message": "Hi"}]


def test_bad_request_explains_itself(api):
    response = api.post("/api/entries", data={"name": "Ada"})
    assert response.status == 400
    assert response.json() == {"error": "Name and message are both required."}
