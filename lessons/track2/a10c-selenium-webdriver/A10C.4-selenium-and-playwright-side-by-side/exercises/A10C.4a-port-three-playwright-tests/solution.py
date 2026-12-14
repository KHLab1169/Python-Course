# Uses guestbook.py from lesson A10C.1.
# --- conftest.py ---
import logging
import os
import threading

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

import guestbook

logging.getLogger("werkzeug").setLevel(logging.WARNING)


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, guestbook.app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    headless = not os.environ.get("HEADED")
    if request.param == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)
    yield browser
    browser.quit()


@pytest.fixture(autouse=True)
def empty_guestbook():
    guestbook.ENTRIES.clear()

# --- test_ported.py ---
import json
from urllib.request import Request, urlopen

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

COUNT = (By.CSS_SELECTOR, "[data-testid=count]")
ALERT = (By.CSS_SELECTOR, "[role=alert]")
ENTRIES = (By.CSS_SELECTOR, "ul[aria-label=Entries] li")


def submit(driver, name="", message=""):
    driver.find_element(By.NAME, "name").send_keys(name)
    driver.find_element(By.NAME, "message").send_keys(message)
    old_page = driver.find_element(By.TAG_NAME, "html")
    driver.find_element(By.XPATH, "//button[normalize-space()='Sign']").click()
    WebDriverWait(driver, 5).until(EC.staleness_of(old_page))


def test_sign(driver, base_url):
    driver.get(base_url + "/")
    submit(driver, "Ada", "Hi there")
    assert driver.find_element(*COUNT).text == "1 entries"
    assert [e.text for e in driver.find_elements(*ENTRIES)] == ["Ada: Hi there"]


def test_error_disappears_after_a_good_entry(driver, base_url):
    driver.get(base_url + "/")
    submit(driver)
    assert driver.find_element(*ALERT).is_displayed()
    submit(driver, "Bo", "Second try")
    assert driver.find_elements(*ALERT) == []


def test_api_entry_shows_in_the_page(driver, base_url):
    body = json.dumps({"name": "Cy", "message": "Via the API"}).encode()
    request = Request(base_url + "/api/entries", data=body, headers={"Content-Type": "application/json"})
    with urlopen(request) as reply:
        assert reply.status == 201
    driver.get(base_url + "/")
    assert driver.find_element(*COUNT).text == "1 entries"
