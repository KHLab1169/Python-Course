# Uses guestbook.py from lesson A10C.1.
# --- conftest.py ---
import json
import os
import re
import threading
from pathlib import Path

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

import guestbook

ARTIFACTS = Path("artifacts")


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    setattr(item, "rep_" + report.when, report)
    return report


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, guestbook.app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


def save_artifacts(browser, test_name):
    ARTIFACTS.mkdir(exist_ok=True)
    name = re.sub(r"[^\w.-]", "_", test_name)
    browser.save_screenshot(str(ARTIFACTS / f"{name}.png"))
    (ARTIFACTS / f"{name}.html").write_text(browser.page_source)
    (ARTIFACTS / f"{name}.console.json").write_text(json.dumps(browser.get_log("browser"), indent=2))


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if not os.environ.get("HEADED"):
        options.add_argument("--headless=new")
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    browser = webdriver.Chrome(options=options)
    yield browser
    report = getattr(request.node, "rep_call", None)
    if report is not None and (report.failed or hasattr(report, "wasxfail")):
        save_artifacts(browser, request.node.name)
    browser.quit()


@pytest.fixture(autouse=True)
def empty_guestbook():
    guestbook.ENTRIES.clear()

# --- test_artifacts.py ---
import pytest
from selenium.webdriver.common.by import By


@pytest.mark.parametrize("heading", ["Visitors' book"], ids=["wrong heading/on purpose"])
@pytest.mark.xfail(strict=True, reason="fails on purpose to prove artifacts are saved")
def test_fails_on_purpose(driver, base_url, heading):
    driver.get(base_url + "/")
    driver.execute_script("console.log('from the page')")
    assert driver.find_element(By.TAG_NAME, "h1").text == heading

