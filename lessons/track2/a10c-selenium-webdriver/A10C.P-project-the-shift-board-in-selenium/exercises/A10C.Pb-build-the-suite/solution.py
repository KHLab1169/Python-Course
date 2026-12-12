# Uses shiftboard.py from lesson A10B.P.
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

# --- api.py ---
import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def call(base_url, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    request = Request(base_url + path, data=data, method=method, headers={"Content-Type": "application/json"})
    try:
        with urlopen(request) as reply:
            text = reply.read().decode()
            return reply.status, json.loads(text) if text else None
    except HTTPError as error:
        return error.code, json.loads(error.read().decode())


def add_shift(base_url, employee, day, start, end):
    return call(base_url, "POST", "/api/shifts", {"employee": employee, "day": day, "start": start, "end": end})

# --- test_browser.py ---
import pytest
from selenium.webdriver.common.by import By

from api import add_shift
from shiftboard_page import ShiftBoardPage


@pytest.fixture
def board(driver, base_url):
    return ShiftBoardPage(driver, base_url).open()


def test_added_shift_appears_in_the_schedule(board):
    board.add_shift("Ada", "Tue", "09:00", "17:00")
    assert board.error() is None
    assert board.schedule() == [("Ada", "Tue", "09:00", "17:00")]


def test_overlap_error_is_shown_and_nothing_is_added(board, base_url):
    add_shift(base_url, "Ada", "Tue", "09:00", "17:00")
    board.add_shift("Ada", "Tue", "16:00", "20:00")
    assert board.error() == "Ada already works then."
    assert board.schedule() == [("Ada", "Tue", "09:00", "17:00")]


def test_end_before_start_error_is_shown(board):
    board.add_shift("Ada", "Wed", "17:00", "09:00")
    assert board.error() == "A shift must end after it starts."
    assert board.schedule() == []


def test_back_to_back_shifts_are_both_listed(board):
    board.add_shift("Ada", "Thu", "09:00", "13:00")
    board.add_shift("Ada", "Thu", "13:00", "17:00")
    assert board.error() is None
    assert len(board.schedule()) == 2


def test_tips_are_split_by_hours(board, base_url):
    add_shift(base_url, "Ada", "Mon", "09:00", "17:00")
    add_shift(base_url, "Bo", "Mon", "13:00", "17:00")
    board.split_tips("120.00")
    assert board.tip_shares() == {"Ada": "80.00", "Bo": "40.00"}


def test_bad_tip_amount_shows_an_error(board):
    board.split_tips("lots")
    assert board.error() == "Tips must be an amount like 120.50."


def test_employee_name_is_shown_as_text(board, driver, base_url):
    name = "<script>alert(1)</script>"
    add_shift(base_url, name, "Fri", "09:00", "10:00")
    board.open()
    assert board.schedule()[0][0] == name
    assert driver.find_elements(By.XPATH, "//table//script") == []

# --- test_api.py ---
import pytest

from api import add_shift, call


@pytest.mark.parametrize(
    "start, end, status",
    [
        ("09:00", "17:00", 409),
        ("16:59", "20:00", 409),
        ("17:00", "20:00", 201),
        ("06:00", "09:00", 201),
        ("10:00", "11:00", 409),
    ],
    ids=["same times", "one minute overlap", "back to back after", "back to back before", "inside"],
)
def test_overlap_rule(base_url, start, end, status):
    add_shift(base_url, "Ada", "Tue", "09:00", "17:00")
    assert add_shift(base_url, "Ada", "Tue", start, end)[0] == status


@pytest.mark.parametrize(
    "shift, message",
    [
        (("", "Mon", "09:00", "10:00"), "Employee is required."),
        (("Ada", "Someday", "09:00", "10:00"), "Day must be one of"),
        (("Ada", "Mon", "nine", "10:00"), "Times must look like 09:00."),
        (("Ada", "Mon", "10:00", "10:00"), "A shift must end after it starts."),
    ],
    ids=["no employee", "bad day", "bad time", "zero length"],
)
def test_bad_shifts_are_refused(base_url, shift, message):
    status, body = add_shift(base_url, *shift)
    assert status == 400 and body["error"].startswith(message)


@pytest.mark.parametrize("total", ["abc", "-1", "1.234"], ids=["text", "negative", "fractions of a cent"])
def test_bad_tip_amounts(base_url, total):
    assert call(base_url, "GET", "/api/tips?total=" + total)[0] == 400


def test_a_cent_among_three_sums_exactly(base_url):
    for person in ("Ada", "Bo", "Cy"):
        add_shift(base_url, person, "Sat", "09:00", "17:00")
    status, body = call(base_url, "GET", "/api/tips?total=0.01")
    assert status == 200 and sorted(body["shares"].values()) == ["0.00", "0.00", "0.01"]
