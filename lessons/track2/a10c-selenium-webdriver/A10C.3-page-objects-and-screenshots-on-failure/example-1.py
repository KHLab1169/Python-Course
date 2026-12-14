# Uses guestbook.py from lesson A10C.1; this conftest.py replaces lesson 1's.
# Run: pytest -q -s --tb=line
# --- conftest.py ---
import logging
import os
import re
import threading
from pathlib import Path

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

import guestbook

logging.getLogger("werkzeug").setLevel(logging.WARNING)   # keep request logs out of failure reports


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield                              # pytest builds the report for this phase
    setattr(item, "rep_" + report.when, report)  # item.rep_setup, item.rep_call, item.rep_teardown
    return report


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, guestbook.app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if not os.environ.get("HEADED"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    yield browser
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        folder = Path("artifacts")
        folder.mkdir(exist_ok=True)
        name = re.sub(r"[^\w.-]", "_", request.node.name)
        browser.save_screenshot(str(folder / f"{name}.png"))
        (folder / f"{name}.html").write_text(browser.page_source)
        print(f"\n  saved artifacts/{name}.png and artifacts/{name}.html")
    browser.quit()


@pytest.fixture(autouse=True)
def empty_guestbook():
    guestbook.ENTRIES.clear()

# --- test_screens.py ---
from selenium.webdriver.common.by import By


def test_title(driver, base_url):
    driver.get(base_url + "/")
    assert driver.title == "Guestbook"


def test_wrong_heading(driver, base_url):
    driver.get(base_url + "/")
    assert driver.find_element(By.TAG_NAME, "h1").text == "Visitors' book"
