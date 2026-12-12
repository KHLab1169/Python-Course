# Uses shiftboard.py from lesson A10B.P (the app is unchanged).
# pip install flask pytest selenium, have Chrome installed, then run: pytest -q
# --- conftest.py ---
# conftest.py: the shift board on a free port, a fresh board and a browser for every test,
# and artifacts when a test fails.
import logging
import os
import re
import threading
from pathlib import Path

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

import shiftboard

logging.getLogger("werkzeug").setLevel(logging.WARNING)


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    setattr(item, "rep_" + report.when, report)
    return report


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, shiftboard.app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(autouse=True)
def empty_board():
    shiftboard.SHIFTS.clear()


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    if not os.environ.get("HEADED"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    yield browser
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        Path("artifacts").mkdir(exist_ok=True)
        name = re.sub(r"[^\w.-]", "_", request.node.name)
        browser.save_screenshot(f"artifacts/{name}.png")
        Path(f"artifacts/{name}.html").write_text(browser.page_source)
    browser.quit()

# --- shiftboard_page.py ---
# shiftboard_page.py: locators, actions and their waits for the shift board.
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class ShiftBoardPage:
    SCHEDULE_ROWS = (By.CSS_SELECTOR, "table[aria-label=Schedule] tr")
    TIP_ROWS = (By.CSS_SELECTOR, "table[aria-label='Tip split'] tr")
    ALERT = (By.CSS_SELECTOR, "[role=alert]")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url + "/")
        return self

    def _submit(self, button_text):
        old_page = self.driver.find_element(By.TAG_NAME, "html")
        self.driver.find_element(By.XPATH, f"//button[normalize-space()='{button_text}']").click()
        WebDriverWait(self.driver, 5).until(EC.staleness_of(old_page))

    def add_shift(self, employee, day, start, end):
        self.driver.find_element(By.NAME, "employee").send_keys(employee)
        Select(self.driver.find_element(By.NAME, "day")).select_by_visible_text(day)
        for name, value in (("start", start), ("end", end)):
            field = self.driver.find_element(By.NAME, name)   # time inputs: typing depends on locale
            self.driver.execute_script("arguments[0].value = arguments[1]", field, value)
        self._submit("Add shift")

    def split_tips(self, total):
        self.driver.find_element(By.NAME, "total").send_keys(total)
        self._submit("Split tips")

    def schedule(self):
        rows = self.driver.find_elements(*self.SCHEDULE_ROWS)[1:]      # skip the header row
        return [tuple(td.text for td in r.find_elements(By.TAG_NAME, "td")) for r in rows]

    def tip_shares(self):
        rows = self.driver.find_elements(*self.TIP_ROWS)[1:]
        return {r.find_elements(By.TAG_NAME, "td")[0].text: r.find_elements(By.TAG_NAME, "td")[1].text for r in rows}

    def error(self):
        alerts = self.driver.find_elements(*self.ALERT)
        return alerts[0].text if alerts else None

# --- test_board.py ---
import json
from urllib.request import Request, urlopen

import pytest

from shiftboard_page import ShiftBoardPage


@pytest.fixture
def board(driver, base_url):
    return ShiftBoardPage(driver, base_url).open()


def post_shift(base_url, **shift):
    request = Request(base_url + "/api/shifts", data=json.dumps(shift).encode(),
                      headers={"Content-Type": "application/json"})
    with urlopen(request) as reply:
        assert reply.status == 201


def test_added_shift_appears_in_the_schedule(board):
    board.add_shift("Ada", "Tue", "09:00", "17:00")
    assert board.error() is None
    assert board.schedule() == [("Ada", "Tue", "09:00", "17:00")]


def test_tips_are_split_by_hours(board, base_url):
    post_shift(base_url, employee="Ada", day="Mon", start="09:00", end="17:00")
    post_shift(base_url, employee="Bo", day="Mon", start="13:00", end="17:00")
    board.split_tips("120.00")
    assert board.tip_shares() == {"Ada": "80.00", "Bo": "40.00"}
