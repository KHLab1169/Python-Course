# --- tests/conftest.py ---
# tests/conftest.py: one server per session, a clean board per test.
import threading

import pytest
from werkzeug.serving import make_server

import shiftboard
from pages import ShiftBoardPage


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
def api(playwright, base_url):
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


@pytest.fixture
def seed_shift(api):
    """Seed a shift through the API; fails the test straight away if the seed is refused."""
    def _add(employee, day="Mon", start="09:00", end="17:00"):
        r = api.post("/api/shifts", data={"employee": employee, "day": day, "start": start, "end": end})
        assert r.status == 201, r.text()
        return r.json()
    return _add


@pytest.fixture
def board(page):
    return ShiftBoardPage(page).open()

# --- tests/pages.py ---
# tests/pages.py: the page object for the shift board.
from playwright.sync_api import Page


class ShiftBoardPage:
    def __init__(self, page: Page):
        self.page = page
        form = page.get_by_role("form", name="Add a shift")
        self.employee = form.get_by_label("Employee")
        self.day = form.get_by_label("Day")
        self.start = form.get_by_label("Start")
        self.end = form.get_by_label("End")
        self.add_button = form.get_by_role("button", name="Add shift")
        self.schedule_rows = page.get_by_role("table", name="Schedule").get_by_role("row")
        self.tips = page.get_by_label("Tips to share")
        self.split_button = page.get_by_role("button", name="Split tips")
        self.tip_rows = page.get_by_role("table", name="Tip split").get_by_role("row")
        self.error = page.get_by_role("alert")

    def open(self):
        self.page.goto("/")
        return self

    def add(self, employee, day, start, end):
        self.employee.fill(employee)
        self.day.select_option(day)
        self.start.fill(start)
        self.end.fill(end)
        self.add_button.click()

    def split(self, total):
        self.tips.fill(total)
        self.split_button.click()

# --- tests/test_shifts.py ---
# tests/test_shifts.py: adding shifts, in the browser and through the API.
import pytest
from playwright.sync_api import expect


def test_add_a_shift_in_the_browser(board):
    board.add("Ada", "Fri", "17:00", "23:00")
    expect(board.schedule_rows).to_have_count(2)                       # header + one shift
    expect(board.schedule_rows.nth(1).get_by_role("cell")).to_have_text(["Ada", "Fri", "17:00", "23:00"])
    expect(board.error).to_have_count(0)


def test_browser_error_keeps_the_schedule_unchanged(board, seed_shift):
    seed_shift("Ada", day="Fri", start="17:00", end="23:00")
    board.open()
    board.add("Ada", "Fri", "20:00", "23:30")             # overlaps her first shift
    expect(board.error).to_have_text("Ada already works then.")
    expect(board.schedule_rows).to_have_count(2)          # header + the original shift


@pytest.mark.parametrize(
    ("shift", "status"),
    [
        pytest.param({"employee": "", "day": "Mon", "start": "09:00", "end": "17:00"}, 400, id="no-employee"),
        pytest.param({"employee": "Ada", "day": "Funday", "start": "09:00", "end": "17:00"}, 400, id="bad-day"),
        pytest.param({"employee": "Ada", "day": "Mon", "start": "9am", "end": "17:00"}, 400, id="bad-time"),
        pytest.param({"employee": "Ada", "day": "Mon", "start": "17:00", "end": "09:00"}, 400, id="ends-before-start"),
        pytest.param({"employee": "Ada", "day": "Mon", "start": "09:00", "end": "09:00"}, 400, id="zero-length"),
    ],
)
def test_bad_shifts_are_refused(api, shift, status):
    assert api.post("/api/shifts", data=shift).status == status
    assert api.get("/api/shifts").json() == []


@pytest.mark.parametrize(
    ("start", "end", "status"),
    [
        pytest.param("12:00", "18:00", 409, id="overlaps-the-end"),
        pytest.param("10:00", "12:00", 409, id="inside"),
        pytest.param("17:00", "21:00", 201, id="starts-when-first-ends"),
        pytest.param("06:00", "09:00", 201, id="ends-when-first-starts"),
    ],
)
def test_overlap_rules(api, seed_shift, start, end, status):
    seed_shift("Ada", start="09:00", end="17:00")
    r = api.post("/api/shifts", data={"employee": "Ada", "day": "Mon", "start": start, "end": end})
    assert r.status == status


def test_same_hours_for_someone_else_are_fine(api, seed_shift):
    seed_shift("Ada")
    seed_shift("Grace")                                    # the fixture asserts the 201

# --- tests/test_tips.py ---
# tests/test_tips.py: the money. Highest risk, so the most cases.
from decimal import Decimal

import pytest
from playwright.sync_api import expect


def shares(api, total):
    r = api.get("/api/tips", params={"total": total})
    assert r.ok, r.text()
    return r.json()["shares"]


def test_split_follows_hours(api, seed_shift):
    seed_shift("Ada", start="09:00", end="17:00")      # 8 h
    seed_shift("Grace", start="13:00", end="17:00")    # 4 h
    assert shares(api, "120.00") == {"Ada": "80.00", "Grace": "40.00"}


def test_hours_add_up_across_days(api, seed_shift):
    seed_shift("Ada", day="Mon", start="09:00", end="13:00")
    seed_shift("Ada", day="Tue", start="09:00", end="13:00")
    seed_shift("Grace", day="Mon", start="09:00", end="17:00")
    assert shares(api, "100.00") == {"Ada": "50.00", "Grace": "50.00"}


@pytest.mark.parametrize(
    ("total", "people"),
    [
        pytest.param("100.00", 3, id="thirds"),
        pytest.param("0.01", 3, id="one-cent"),
        pytest.param("50.05", 7, id="odd-total"),
        pytest.param("0.00", 2, id="nothing-to-share"),
        pytest.param("1234.57", 6, id="big-night"),
    ],
)
def test_no_cent_is_lost_or_invented(api, seed_shift, total, people):
    for n in range(people):
        seed_shift(f"Server {n}")
    result = shares(api, total)
    assert sum(Decimal(v) for v in result.values()) == Decimal(total)
    amounts = sorted(Decimal(v) for v in result.values())
    assert amounts[-1] - amounts[0] <= Decimal("0.01")   # equal hours: shares within a cent


def test_no_shifts_means_no_shares(api):
    assert shares(api, "100.00") == {}


@pytest.mark.parametrize("total", ["abc", "-5", "10.001", ""])
def test_bad_totals_are_refused(api, total):
    assert api.get("/api/tips", params={"total": total}).status == 400


def test_split_shows_in_the_browser(board, seed_shift):
    seed_shift("Ada", start="09:00", end="17:00")
    seed_shift("Grace", start="13:00", end="17:00")
    board.split("120.00")
    expect(board.tip_rows.nth(1).get_by_role("cell")).to_have_text(["Ada", "80.00"])
    expect(board.tip_rows.nth(2).get_by_role("cell")).to_have_text(["Grace", "40.00"])

# 25 passed. Planted bugs and what caught them:
#   remove the leftover-cents loop  -> test_no_cent_is_lost_or_invented fails 3 times
#   overlap check with <= instead of < -> test_overlap_rules[starts-when-first-ends] fails
