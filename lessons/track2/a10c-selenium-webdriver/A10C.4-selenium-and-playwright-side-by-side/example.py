# Uses guestbook.py from lesson A10C.1; this conftest.py replaces lesson 1's.
# Needs Chrome and Firefox installed.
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

# --- test_browsers.py ---
# Run: pytest -v
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_title(driver, base_url):
    driver.get(base_url + "/")
    assert driver.title == "Guestbook"


def test_signing(driver, base_url):
    driver.get(base_url + "/")
    driver.find_element(By.NAME, "name").send_keys("Ada")
    driver.find_element(By.NAME, "message").send_keys("Hello")
    driver.find_element(By.XPATH, "//button[normalize-space()='Sign']").click()
    count = (By.CSS_SELECTOR, "[data-testid=count]")
    WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(count, "1 entries"))
